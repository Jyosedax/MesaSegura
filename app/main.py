from contextlib import asynccontextmanager
from dataclasses import dataclass
from datetime import datetime, timezone
import hashlib
import hmac
import json
import logging
import os
from pathlib import Path
import re
import secrets
import time
from urllib.parse import parse_qs

from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError
from fastapi import Depends, FastAPI, HTTPException, Path as RoutePath, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from starlette.exceptions import HTTPException as StarletteHTTPException

from app.store import connect, initialize, reserve_attempt

BASE = Path(__file__).resolve().parent
ACCOUNTS = (("alba", "solicitante"), ("bruno", "solicitante"), ("tecnico", "tecnico"))
STATES = ("Abierto", "En curso", "Resuelto")
LOGIN_WINDOW = 60
FORM_LIMIT = 32768
TOKEN_FORMAT = re.compile(r"[a-zA-Z0-9_-]{43}")
SECURITY = logging.getLogger("uvicorn.error")
CSP = (
    "default-src 'none'; style-src 'self'; img-src 'self'; "
    "form-action 'self'; frame-ancestors 'none'; base-uri 'none'"
)


@dataclass(frozen=True)
class Settings:
    database: Path
    local_http: bool = False
    session_seconds: int = 1800
    version: str = "local"

    @classmethod
    def environment(cls):
        return cls(
            database=Path(os.environ.get("MESA_DB", "var/mesa.sqlite3")),
            local_http=os.environ.get("MESA_LOCAL_HTTP") == "1" and "RENDER" not in os.environ,
            version=os.environ.get("APP_VERSION", "local"),
        )


def audit(event, **values):
    SECURITY.info(json.dumps({
        "utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "event": event,
        **values,
    }))


def token_digest(value):
    return hashlib.sha256(value.encode("ascii")).hexdigest()


def same_token(expected, provided):
    return bool(expected and provided and TOKEN_FORMAT.fullmatch(provided)
                and TOKEN_FORMAT.fullmatch(expected) and secrets.compare_digest(expected, provided))


async def form_fields(request: Request):
    content_type = request.headers.get("content-type", "").split(";", 1)[0].strip().lower()
    if content_type != "application/x-www-form-urlencoded":
        raise HTTPException(415)
    body = bytearray()
    async for chunk in request.stream():
        if len(body) + len(chunk) > FORM_LIMIT:
            raise HTTPException(413)
        body.extend(chunk)
    try:
        fields = parse_qs(body.decode("ascii"), keep_blank_values=True, max_num_fields=5, errors="strict")
    except ValueError:
        raise HTTPException(400) from None
    if any(len(values) != 1 for values in fields.values()):
        raise HTTPException(400)
    return {name: values[0] for name, values in fields.items()}


def create_app(settings=None, clock=time.time):
    settings = settings or Settings.environment()
    cookie_prefix = "" if settings.local_http else "__Host-"
    session_cookie = cookie_prefix + "mesa_session"
    login_cookie = cookie_prefix + "mesa_login"
    hasher = PasswordHasher()
    templates = Jinja2Templates(directory=BASE / "templates")

    @asynccontextmanager
    async def lifespan(app):
        accounts = []
        passwords = []
        for username, role in ACCOUNTS:
            password = os.environ.get(f"MESA_PASSWORD_{username.upper()}", "")
            if not 16 <= len(password) <= 128 or password in passwords:
                raise RuntimeError("Configura tres contraseñas sintéticas distintas de 16 a 128 caracteres.")
            passwords.append(password)
            accounts.append((username, role, hasher.hash(password)))
        app.state.unknown_hash = hasher.hash(secrets.token_urlsafe(32))
        app.state.rate_key = secrets.token_bytes(32)
        settings.database.parent.mkdir(parents=True, exist_ok=True)
        initialize(settings.database, accounts)
        yield

    app = FastAPI(debug=False, docs_url=None, redoc_url=None, openapi_url=None, lifespan=lifespan)
    app.mount("/static", StaticFiles(directory=BASE / "static"), name="static")

    def page(request, template, status=200, **context):
        return templates.TemplateResponse(request=request, name=template, context=context, status_code=status)

    @app.middleware("http")
    async def security_headers(request, call_next):
        response = await call_next(request)
        response.headers.update({
            "Content-Security-Policy": CSP,
            "X-Content-Type-Options": "nosniff",
            "X-Frame-Options": "DENY",
            "Referrer-Policy": "no-referrer",
            "Cache-Control": "no-store",
        })
        if not settings.local_http:
            response.headers["Strict-Transport-Security"] = "max-age=31536000"
        return response

    @app.exception_handler(StarletteHTTPException)
    async def show_error(request, exc):
        messages = {
            401: "Inicia sesión para continuar.",
            403: "Esta operación no está permitida.",
            404: "El recurso solicitado no está disponible.",
            405: "El método solicitado no está permitido.",
            413: "El formulario supera el tamaño permitido.",
            415: "El formato del formulario no está permitido.",
        }
        return page(request, "error.html", exc.status_code,
                    notice=messages.get(exc.status_code, "No se pudo procesar la solicitud."))

    @app.exception_handler(500)
    async def internal_error(request, exc):
        audit("internal_error")
        return page(request, "error.html", 500, notice="El servicio no pudo completar la operación.")

    @app.exception_handler(RequestValidationError)
    async def invalid_request(request, exc):
        return page(request, "error.html", 400, notice="La solicitud contiene valores no válidos.")

    def set_cookie(response, key, value, age):
        response.set_cookie(key, value, max_age=age, secure=not settings.local_http,
                            httponly=True, samesite="lax", path="/")

    def current_session(request: Request):
        token = request.cookies.get(session_cookie, "")
        if not TOKEN_FORMAT.fullmatch(token):
            return None
        with connect(settings.database) as db:
            return db.execute(
                """SELECT s.digest, s.csrf, u.id, u.username, u.role
                   FROM sessions s JOIN users u ON u.id = s.user_id
                   WHERE s.digest = ? AND s.expires > ?""",
                (token_digest(token), int(clock())),
            ).fetchone()

    def signed_in(session=Depends(current_session)):
        if session is None:
            raise HTTPException(401)
        return session

    def csrf_or_deny(session, fields):
        if not same_token(session["csrf"], fields.get("csrf")):
            audit("csrf_denied", role=session["role"])
            raise HTTPException(403)

    def ticket_denied(session, reason, status=404):
        audit("access_denied", role=session["role"], reason=reason)
        raise HTTPException(status)

    def get_ticket(db, session, ticket_id):
        ticket = db.execute(
            """SELECT id, title, description, status FROM tickets WHERE id = ?
               AND ((? = 'solicitante' AND requester_id = ?) OR
                    (? = 'tecnico' AND technician_id = ?))""",
            (ticket_id, session["role"], session["id"], session["role"], session["id"]),
        ).fetchone()
        if ticket is None:
            ticket_denied(session, "ticket_scope")
        return ticket

    @app.get("/health")
    def health():
        with connect(settings.database) as db:
            db.execute("SELECT id FROM users LIMIT 1").fetchone()
        return JSONResponse({"status": "ok"})

    @app.get("/version")
    def version():
        return JSONResponse({"commit": settings.version})

    @app.get("/")
    def home(request: Request, session=Depends(current_session)):
        if session:
            return RedirectResponse("/tickets", 303)
        token = secrets.token_urlsafe(32)
        response = page(request, "login.html", csrf=token)
        set_cookie(response, login_cookie, token, 600)
        return response

    @app.post("/login")
    def login(request: Request, fields=Depends(form_fields), existing=Depends(current_session)):
        if not same_token(request.cookies.get(login_cookie), fields.get("csrf")):
            audit("csrf_denied", role="visitante")
            raise HTTPException(403)
        username = fields.get("username", "").strip().lower()
        password = fields.get("password", "")
        if not re.fullmatch(r"[a-z]{1,32}", username) or not 1 <= len(password) <= 128:
            return page(request, "login.html", 400, csrf=fields["csrf"], notice="Credenciales no válidas.")
        now = int(clock())
        client = request.client.host if request.client else "unknown"
        client_bucket = hmac.digest(request.app.state.rate_key, client.encode("utf-8"), "sha256").hex()
        with connect(settings.database) as db:
            user = db.execute("SELECT * FROM users WHERE username = ?", (username,)).fetchone()
            buckets = [(f"client:{client_bucket}", 20), (f"account:{username if user else '*'}", 5)]
            allowed = reserve_attempt(db, buckets, now, LOGIN_WINDOW)
        if not allowed:
            audit("login_limited")
            response = page(request, "login.html", 429,
                            csrf=fields["csrf"], notice="Intenta de nuevo en un minuto.")
            response.headers["Retry-After"] = str(LOGIN_WINDOW)
            return response

        try:
            hasher.verify(user["password_hash"] if user else request.app.state.unknown_hash, password)
        except VerifyMismatchError:
            user = None
        if user is None:
            audit("login_denied")
            return page(request, "login.html", 401, csrf=fields["csrf"], notice="Credenciales no válidas.")

        token = secrets.token_urlsafe(32)
        with connect(settings.database) as db:
            db.execute("DELETE FROM sessions WHERE expires <= ?", (now,))
            if existing:
                db.execute("DELETE FROM sessions WHERE digest = ?", (existing["digest"],))
            db.execute("INSERT INTO sessions VALUES (?, ?, ?, ?)",
                       (token_digest(token), user["id"], secrets.token_urlsafe(32), now + settings.session_seconds))
        audit("login_success", role=user["role"])
        response = RedirectResponse("/tickets", 303)
        set_cookie(response, session_cookie, token, settings.session_seconds)
        set_cookie(response, login_cookie, "", 0)
        return response

    @app.post("/logout")
    def logout(fields=Depends(form_fields), session=Depends(signed_in)):
        csrf_or_deny(session, fields)
        with connect(settings.database) as db:
            db.execute("DELETE FROM sessions WHERE digest = ?", (session["digest"],))
        audit("logout", role=session["role"])
        response = RedirectResponse("/", 303)
        set_cookie(response, session_cookie, "", 0)
        return response

    @app.get("/tickets")
    def tickets(request: Request, session=Depends(signed_in)):
        with connect(settings.database) as db:
            rows = db.execute(
                """SELECT id, title, status FROM tickets
                   WHERE (? = 'solicitante' AND requester_id = ?) OR
                         (? = 'tecnico' AND technician_id = ?)
                   ORDER BY id DESC LIMIT 100""",
                (session["role"], session["id"], session["role"], session["id"]),
            ).fetchall()
        return page(request, "tickets.html", session=session, tickets=rows)

    @app.post("/tickets")
    def create_ticket(request: Request, fields=Depends(form_fields), session=Depends(signed_in)):
        csrf_or_deny(session, fields)
        if session["role"] != "solicitante":
            ticket_denied(session, "create_role", 403)
        title = fields.get("title", "").strip()
        description = fields.get("description", "").strip()
        if not (3 <= len(title) <= 100 and 5 <= len(description) <= 2000
                and title.isprintable()
                and all(char.isprintable() or char in "\n\r\t" for char in description)):
            return page(request, "error.html", 400, session=session,
                        notice="Escribe un asunto de 3 a 100 caracteres y un detalle de 5 a 2000 caracteres.")
        with connect(settings.database) as db:
            cursor = db.execute(
                """INSERT INTO tickets (requester_id, technician_id, title, description)
                   VALUES (?, (SELECT id FROM users WHERE username = 'tecnico'), ?, ?)""",
                (session["id"], title, description),
            )
        return RedirectResponse(f"/tickets/{cursor.lastrowid}", 303)

    @app.get("/tickets/{ticket_id}")
    def detail(request: Request, ticket_id: int = RoutePath(ge=1, le=2**63 - 1), session=Depends(signed_in)):
        with connect(settings.database) as db:
            ticket = get_ticket(db, session, ticket_id)
        return page(request, "detail.html", session=session, ticket=ticket, states=STATES)

    @app.post("/tickets/{ticket_id}/estado")
    def change_status(ticket_id: int = RoutePath(ge=1, le=2**63 - 1),
                      fields=Depends(form_fields), session=Depends(signed_in)):
        csrf_or_deny(session, fields)
        if session["role"] != "tecnico":
            ticket_denied(session, "status_role", 403)
        status = fields.get("status")
        if status not in STATES:
            raise HTTPException(400)
        with connect(settings.database) as db:
            result = db.execute("UPDATE tickets SET status = ? WHERE id = ? AND technician_id = ?",
                                (status, ticket_id, session["id"]))
            if not result.rowcount:
                ticket_denied(session, "ticket_scope")
        audit("status_changed", role=session["role"], ticket=ticket_id, status=status)
        return RedirectResponse(f"/tickets/{ticket_id}", 303)

    return app


app = create_app()
