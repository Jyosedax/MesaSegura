# Despliegue seguro en Render

**Estado: Bloqueado.** Faltan un paquete público en GHCR, el servicio del equipo, el hook y la ejecución aprobada. La URL pública y el enlace de la ejecución se anotarán tras comprobar el estado Live.

1. Crear Web Service de tipo **Existing Image**, apuntado a la imagen GHCR pública de MesaSegura. Usar el digest `sha256` del job `publicar` y plataforma linux/amd64. Elegir un plan sin compras si está disponible.
2. En Render configurar las tres variables `MESA_PASSWORD_ALBA`, `MESA_PASSWORD_BRUNO` y `MESA_PASSWORD_TECNICO` con valores ficticios distintos. Configurar Health Check Path `/health`. Uvicorn escucha en `0.0.0.0` y lee `PORT`. FastAPI arranca con debug apagado. Revisar la configuración de proxies confiables antes de usar `MESA_TRUSTED_PROXIES`. Con el valor conservador por defecto, el límite por cliente puede agrupar tráfico del proxy.
3. Configurar `APP_URL` como variable del repositorio. Guardar el hook como secreto `RENDER_DEPLOY_HOOK` del entorno ya protegido `production`. La petición de despliegue usa el parámetro `imgURL` con un digest. El pipeline comprueba salud en `/health` y commit en `/version`, y luego publica el marcador `produccion`.
4. Verificar estado **Live**, digest y URL pública. Revisar que HTTP redirige a HTTPS y comprobar el acceso con una sesión nueva, sin mostrar contraseñas ni cookies. Mantener el servicio disponible hasta la nota.

| Área | Render | Equipo |
|---|---|---|
| Sistema operativo | Host y plataforma administrados. | Imagen base y sus paquetes, usuario no root, actualizaciones. |
| Red | Proxy de entrada y aislamiento de la plataforma. | Superficie HTTP, puerto y política de proxies de confianza. |
| TLS | Certificado público y terminación HTTPS. | Verificar redirección, cookies Secure y HSTS. |
| Imagen | Descarga y ejecuta el digest configurado. | Construcción única, Trivy, SBOM, publicación y correspondencia por digest. |
| Código | Ejecuta el servicio y registra su estado. | Autorización, validación, configuración, mantenimiento y pruebas. |
| Datos | Provee filesystem del servicio según plan. | Solo datos ficticios, política de persistencia, retención y recuperación. |
| Identidades | Gestión de acceso a cuenta y dashboard del proveedor. | Acceso del equipo, roles de aplicación y revisión de privilegios. |
| Secretos | Permite proteger variables de entorno y genera el hook. | Crear, almacenar por entorno, compartir en canal propio, revocar y rotar. |

[Imágenes preconstruidas y hooks de Render](https://render.com/docs/deploying-an-image), [Servicios web en Render](https://render.com/docs/web-services), [Servicios gratuitos en Render](https://render.com/docs/free)
