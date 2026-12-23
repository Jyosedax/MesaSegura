# Incidente controlado de acceso denegado

Ejecutado en MesaSegura local con dos cuentas ficticias y un ticket de prueba. El resultado se reprodujo en pytest y en Microsoft Edge con una instancia Uvicorn separada.

| Momento | Hecho comprobado |
|---|---|
| Antes del evento | Alba inició sesión y creó un ticket ficticio. Bruno abrió una sesión distinta y su bandeja no lo incluyó. |
| 23 de diciembre, 02:07:48 UTC | La prueba local consultó el ticket con la cuenta de Bruno. El servidor respondió HTTP 404 y registró `access_denied` con `ticket_scope`. |
| Después del evento | En pytest se verificó el título original y el estado Abierto en SQLite. En Edge el técnico asignado conservó acceso y pudo pasar el ticket a En curso. |

**Detección.** Evento con hora UTC, tipo, rol y motivo controlado. El log recortado conserva la línea JSON original. [Registro local](evidencias/incidente-local.json)

![Captura de la salida real del servicio local](evidencias/incidente-local.png)

**Contención e impacto.** La consulta por rol y objeto devolvió cero filas para Bruno. La respuesta no incluyó el ticket. La prueba confirmó que el intento no modificó la fila original.

**Mejora.** Definir retención de logs y umbral de denegaciones repetidas. Ensayar la recepción del correo con un aviso de prueba controlado por los destinatarios del equipo.

## Monitoreo

[Workflow Monitoreo](../.github/workflows/monitoreo.yml) ejecuta cada seis horas y manualmente. Verifica /health con reintentos, CSP, nosniff, anti-framing y HSTS. Resuelve la versión pública a un run verde de `main`, coteja la etiqueta `produccion` y vuelve a escanear con Trivy el digest de ese run. Los artifacts de despliegue se retienen hasta 90 días según los límites del repositorio. Renovar la evidencia mediante un despliegue aprobado antes de que expire.

| Evidencia | Estado |
|---|---|
| Log local y prueba del control | Verificado |
| URL de Monitoreo verde con digest real | Pendiente |
| Correo configurado para el integrante correspondiente | Pendiente |
| Recepción del correo comprobada | Pendiente |

Para el correo, activar notificaciones de Actions por email en la cuenta que dispara el workflow. Ejecutar primero Monitoreo normal y después ejecutar manualmente con `probar_alerta` para generar un fallo identificado de ensayo al final. El parámetro deja intactos los controles de la aplicación y del monitor. GitHub envía los avisos programados al actor asociado al cron. Registrar quién hizo el ensayo manual, hora y recepción efectiva, cuidando la dirección. [Notificaciones de workflows](https://docs.github.com/en/actions/concepts/workflows-and-actions/notifications-for-workflow-runs)
