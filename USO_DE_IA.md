# Uso de IA

Codex ayudó a interpretar la consigna, crear el diseño y el DFD, implementar FastAPI, escribir y ejecutar pruebas, preparar los workflows y redactar las evidencias y la defensa. El equipo debe revisar el código desde sus propias cuentas y explicar sus decisiones.

## Fragmentos de prompts reales

1. «Si el equipo aún no eligió una aplicación, desarrolla MesaSegura, una mesa de ayuda en Python y FastAPI con interfaz web en español.»
2. «Implementa inicio de sesión y cierre de sesión real, hash Argon2id o bcrypt, sesiones con expiración e invalidación, cookies HttpOnly, Secure y SameSite, protección CSRF, límite de intentos de inicio de sesión y errores genéricos.»
3. «Conserva la misma imagen, etiquétala con el SHA del commit y genera `sbom.spdx.json`. No reconstruyas durante la publicación.»

## Correcciones realizadas durante la revisión

- Se acotó el ID a enteros compatibles con SQLite y se sustituyó la respuesta de validación por un mensaje genérico.
- Se corrigió la versión transitiva de `pydantic-core` al cotejar el manifiesto con lo que resolvió pip.
- Se sustituyó el escaneo doble de Gitleaks por una descarga oficial con SHA verificado y un escaneo explícito de todo el historial disponible.
- Se corrigieron los hallazgos del primer análisis de SonarQube con locks de dependencias, instalación exclusiva de wheels, descarga de Gitleaks por HTTPS y eliminación del foco automático. El [triage](docs/04-sast.md) conserva las incidencias y su verificación.

## Origen y verificación de dependencias

| Uso | Fuentes oficiales |
|---|---|
| API y servidor | [FastAPI](https://pypi.org/project/fastapi/), [Uvicorn](https://pypi.org/project/uvicorn/) |
| Hash y plantillas | [argon2-cffi](https://pypi.org/project/argon2-cffi/), [Jinja2](https://pypi.org/project/Jinja2/) |
| Compatibilidad FastAPI | [Starlette](https://pypi.org/project/starlette/) |
| Pruebas y auditoría | [pytest](https://pypi.org/project/pytest/), [pytest-cov](https://pypi.org/project/pytest-cov/), [HTTPX](https://pypi.org/project/httpx/), [pip-audit](https://github.com/pypa/pip-audit) |
| Verificación visual local | [Playwright](https://pypi.org/project/playwright/) |

Se contrastaron los nombres, publicaciones y metadatos de paquetes en PyPI y se ejecutó `pip-audit --strict -r requirements-dev.txt`.
