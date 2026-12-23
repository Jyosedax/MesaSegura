import os

import uvicorn


if __name__ == "__main__":
    local = os.environ.get("MESA_LOCAL_HTTP") == "1" and "RENDER" not in os.environ
    uvicorn.run(
        "app.main:app",
        host="127.0.0.1" if local else "0.0.0.0",
        port=int(os.environ.get("PORT", "8000")),
        access_log=False,
        proxy_headers=True,
        forwarded_allow_ips=os.environ.get("MESA_TRUSTED_PROXIES", "127.0.0.1"),
    )
