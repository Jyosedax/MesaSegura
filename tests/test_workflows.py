from datetime import datetime, timezone
import json
import logging
import re
import secrets

from fastapi.testclient import TestClient
import pytest

from app.main import Settings, create_app
from app.store import connect


@pytest.fixture
def demo(tmp_path, monkeypatch):
    data = tmp_path / "mesa.sqlite3"
    passwords = {user: secrets.token_urlsafe(24) for user in ("alba", "bruno", "tecnico")}
    for user, password in passwords.items():
        monkeypatch.setenv(f"MESA_PASSWORD_{user.upper()}", password)
    clock = [int(datetime.now(timezone.utc).timestamp())]
    app = create_app(Settings(data, session_seconds=120), clock=lambda: clock[0])
    with TestClient(app, base_url="https://mesa.test", follow_redirects=False) as client:
        yield client, passwords, clock, data


def form_token(response):
    assert response.status_code == 200
    return re.search(r'name="csrf" value="([^"]+)"', response.text)[1]


def login(client, user, password):
    return client.post("/login", data={
        "csrf": form_token(client.get("/")),
        "username": user,
        "password": password,
    })


def ticket(client, title="Impresora de prueba"):
    response = client.post("/tickets", data={
        "csrf": form_token(client.get("/tickets")),
        "title": title,
        "description": "Solo datos ficticios.",
    })
    assert response.status_code == 303
    return response.headers["location"]


def logout(client):
    return client.post("/logout", data={"csrf": form_token(client.get("/tickets"))})


def test_flujo_por_rol_y_hash(demo):
    client, passwords, _, data = demo
    assert login(client, "alba", passwords["alba"]).status_code == 303
    path = ticket(client, "Revisión de l'impresora")
    assert "Revisión de l&#39;impresora" in client.get(path).text
    assert logout(client).status_code == 303
    assert login(client, "tecnico", passwords["tecnico"]).status_code == 303
    assert path in client.get("/tickets").text
    csrf = form_token(client.get(path))
    assert client.post(path + "/estado", data={"csrf": csrf, "status": "En curso"}).status_code == 303
    assert client.post("/tickets", data={"csrf": csrf}).status_code == 403
    assert "En curso" in client.get(path).text
    with connect(data) as db:
        assert all(row[0].startswith("$argon2id$") for row in db.execute("SELECT password_hash FROM users"))


def test_incidente_aislamiento_y_datos_intactos(demo, caplog):
    client, passwords, _, data = demo
    assert login(client, "alba", passwords["alba"]).status_code == 303
    path = ticket(client)
    assert logout(client).status_code == 303
    assert login(client, "bruno", passwords["bruno"]).status_code == 303
    assert path not in client.get("/tickets").text
    with caplog.at_level(logging.INFO, logger="uvicorn.error"):
        rejected = client.get(path)
    assert rejected.status_code == 404
    assert "Impresora de prueba" not in rejected.text
    events = [json.loads(record.message) for record in caplog.records]
    assert len(events) == 1
    event = events[0]
    assert set(event) == {"utc", "event", "role", "reason"}
    assert event["event"] == "access_denied"
    assert event["role"] == "solicitante"
    assert event["reason"] == "ticket_scope"
    csrf = form_token(client.get("/tickets"))
    assert client.post(ticket(client) + "/estado", data={"csrf": csrf, "status": "Resuelto"}).status_code == 403
    with connect(data) as db:
        row = db.execute("SELECT title, status FROM tickets WHERE id = 1").fetchone()
        assert tuple(row) == ("Impresora de prueba", "Abierto")
    print(json.dumps(event, ensure_ascii=False))


def test_tecnico_sin_asignacion(demo):
    client, passwords, _, data = demo
    assert login(client, "alba", passwords["alba"]).status_code == 303
    path = ticket(client)
    assert logout(client).status_code == 303
    with connect(data) as db:
        other = db.execute(
            """INSERT INTO users(username, role, password_hash)
               SELECT 'auxiliar', role, password_hash FROM users WHERE username = 'tecnico'"""
        ).lastrowid
        db.execute("UPDATE tickets SET technician_id = ?", (other,))
    assert login(client, "tecnico", passwords["tecnico"]).status_code == 303
    assert path not in client.get("/tickets").text
    assert client.get(path).status_code == 404
    csrf = form_token(client.get("/tickets"))
    assert client.post(path + "/estado", data={"csrf": csrf, "status": "Resuelto"}).status_code == 404
    with connect(data) as db:
        assert db.execute("SELECT status FROM tickets").fetchone()[0] == "Abierto"


def test_logout_invalida_cookie_y_expira_en_servidor(demo):
    client, passwords, clock, _ = demo
    response = login(client, "alba", passwords["alba"])
    cookie = "__Host-mesa_session"
    assert response.status_code == 303
    assert all(flag in response.headers["set-cookie"] for flag in ("HttpOnly", "Secure", "SameSite=lax"))
    saved = client.cookies[cookie]
    assert logout(client).status_code == 303
    client.cookies.set(cookie, saved)
    assert client.get("/tickets").status_code == 401
    client.cookies.clear()
    assert login(client, "alba", passwords["alba"]).status_code == 303
    clock[0] += 120
    assert client.get("/tickets").status_code == 401


def test_csrf_validacion_errores_y_cabeceras(demo):
    client, passwords, _, _ = demo
    assert client.post("/login", data={"username": "alba", "password": passwords["alba"]}).status_code == 403
    assert login(client, "alba", passwords["alba"]).status_code == 303
    assert client.post("/tickets", data={"title": "Título ficticio"}).status_code == 403
    assert client.post("/logout", data={"csrf": "incorrecto"}).status_code == 403
    csrf = form_token(client.get("/tickets"))
    assert client.post("/tickets", data={"csrf": csrf, "title": "a", "description": "b"}).status_code == 400
    assert client.post("/tickets", data={"csrf": csrf, "title": "a" * 33000}).status_code == 413
    assert client.get("/tickets/valor-invalido").status_code == 400
    assert "valor-invalido" not in client.get("/tickets/valor-invalido").text
    health = client.get("/health")
    assert health.json() == {"status": "ok"}
    assert client.get("/version").json() == {"commit": "local"}
    for name in ("Content-Security-Policy", "X-Content-Type-Options", "X-Frame-Options", "Strict-Transport-Security"):
        assert name in health.headers


def test_limite_y_error_generico(demo):
    client, passwords, clock, _ = demo
    wrong = secrets.token_urlsafe(24)
    unknown = login(client, "inexistente", wrong)
    known = login(client, "alba", wrong)
    assert unknown.status_code == known.status_code == 401
    assert "Credenciales no válidas." in unknown.text and "Credenciales no válidas." in known.text
    for _ in range(4):
        assert login(client, "alba", wrong).status_code == 401
    blocked = login(client, "alba", passwords["alba"])
    assert blocked.status_code == 429 and blocked.headers["retry-after"] == "60"
    clock[0] += 60
    assert login(client, "alba", passwords["alba"]).status_code == 303
