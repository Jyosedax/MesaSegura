# MesaSegura

Mesa de ayuda en FastAPI. El solicitante registra y consulta sus tickets. El técnico consulta los que tiene asignados y actualiza su estado. Usa exclusivamente datos ficticios.

## Ejecutar en Windows

Desde esta carpeta y con Python 3.12 instalado:

```powershell
py -3.12 -m venv .venv
$mesaPython = ".\.venv\Scripts\python.exe"
& $mesaPython -m pip install --only-binary=:all: --require-hashes -r requirements-dev.txt
& $mesaPython -m pytest -q --cov=app --cov-report=term-missing --cov-report=xml
```

Para abrir una instancia local, asigna tres contraseñas ficticias distintas mediante entradas ocultas. Mantén abierta esa terminal durante la demostración.

```powershell
foreach ($mesaUser in @("ALBA", "BRUNO", "TECNICO")) {
    Set-Item -Path "Env:MESA_PASSWORD_$mesaUser" -Value (Read-Host "Contraseña ficticia de $mesaUser" -MaskInput)
}
$env:MESA_LOCAL_HTTP = "1"
& $mesaPython -m app
```

Abre [MesaSegura local](http://127.0.0.1:8000/). Usa los usuarios `alba` y `bruno` (solicitantes), y `tecnico` (técnico). Las tres contraseñas deben tener de 16 a 128 caracteres. Al terminar, cierra el proceso y la terminal. En modo local HTTP el servidor escucha solo en loopback. En Render se usa HTTPS en el proxy y las cookies llevan `Secure` y prefijo `__Host-`.

## Datos y ciclo de vida

SQLite usa `var/mesa.sqlite3` en local y `/data/mesa.sqlite3` dentro de la imagen. Un reinicio invalida todas las sesiones y carga las contraseñas del entorno. Los tickets sobreviven mientras exista ese archivo. En un contenedor efímero sin disco persistente, un reemplazo elimina los tickets. El diseño de demostración admite una sola instancia.

## Dependencias reproducibles

Los archivos `requirements*.in` declaran dependencias directas. Para regenerar los locks, usar [uv 0.14.0](https://pypi.org/project/uv/0.14.0/) y ejecutar, para cada par `.in` y `.txt`, `uv pip compile requirements.in --output-file requirements.txt --python-version 3.12 --universal --generate-hashes --only-binary=:all: --no-header`. Los jobs y la imagen solo aceptan wheels con los hashes del lock.

## Evidencias y defensa

- [Matriz de avance](docs/MATRIZ.md)
- [Ocho bloques de entrega](docs/ENTREGAS.md)
- [Pipeline y preparación del repositorio](docs/05-pipeline.md)
- [Guion y preguntas de defensa](docs/DEFENSA.md)
