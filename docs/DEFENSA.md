# Defensa · 10 minutos y 5 de preguntas

Preparar una rama de demostración partiendo de `main` aprobado. El cambio propuesto es reemplazar el título de bienvenida **Soporte interno** por **Soporte técnico** en `app/templates/login.html`. Mantener el cambio por hacer hasta el ensayo o la presentación. Preparar previamente sesiones separadas y asignar a otra persona la revisión.

| Minuto de exposición | Acción |
|---|---|
| 0:00–1:00 | Hacer el cambio, commit, push y abrir PR. Iniciar el cronómetro al hacer commit. |
| 1:00–2:30 | Describir actores, fronteras del DFD y autorización por objeto. El revisor examina el PR desde su cuenta. |
| 2:30–5:30 | Mostrar creación por Alba, denegación a Bruno, log sin secretos y cambio por el técnico. |
| 5:30–7:30 | Mostrar pruebas, compuertas y revisión. Fusionar solo si todos los checks exigidos y la aprobación real están presentes. |
| 7:30–9:15 | Mostrar el run de main. El revisor autorizado aprueba `production` cuando aparezca. Abrir Render y verificar el digest y el commit si llega a Live. |
| 9:15–10:00 | Verificar en sesión nueva la página con el cambio o indicar con precisión en qué job está el recorrido. Mencionar el riesgo de datos efímeros. |
| 10:00–15:00 | Responder preguntas durante cinco minutos. |

## Cronómetro del ensayo

Aún no hay medición de la ruta externa. Registrar tiempos absolutos o relativos reales.

| Hito | Hora UTC | Tiempo desde commit | Evidencia |
|---|---|---|---|
| Commit y push | Pendiente | Pendiente | SHA |
| PR abierto y aprobado | Pendiente | Pendiente | URL del PR |
| Checks PR verdes y fusión | Pendiente | Pendiente | URL del run |
| Checks main verdes y aprobación de producción | Pendiente | Pendiente | URL y captura del job |
| Imagen y SBOM publicados | Pendiente | Pendiente | Paquete y artifact |
| Render Live y cambio visto en sesión nueva | Pendiente | Pendiente | URL y versión |

## Preguntas de práctica

- **¿Por qué el navegador de Bruno no ve el ticket de Alba?** La consulta combina el ID con el rol y el ID del dueño. SQLite devuelve cero filas para esa sesión. La respuesta usa un 404 genérico.
- **¿Qué diferencia hay entre expiración y logout?** La consulta exige que la sesión siga vigente. El logout elimina la fila, así que el identificador queda invalidado de inmediato.
- **¿Qué hace CSRF?** Exige un token asociado a la sesión antes de aceptar escrituras. La cookie de login de corta duración protege el formulario previo a la sesión.
- **¿Por qué usar una etiqueta SHA y un digest?** El SHA identifica el commit y el digest identifica el contenido publicado. El hook recibe el digest y Monitoreo lo coteja con la etiqueta operativa.
- **¿Qué pasa si Sonar o Trivy falla?** El job falla y el flujo de publicación no arranca. Se corrige en una rama, se revisa y se ejecutan de nuevo los controles.
- **¿Qué prueba el correo?** La evidencia de recepción acredita que un destinatario recibió el aviso. Los ajustes de GitHub solo acreditan la configuración.
- **¿Qué se conserva tras reiniciar?** El archivo local sobrevive si el filesystem se conserva. Render gratuito puede perderlo en cada reinicio, despliegue o suspensión por inactividad. Las sesiones se invalidan en el arranque.
- **¿Qué hizo la IA?** Preparó diseño, código y evidencias locales. Cada integrante conserva las tareas de revisión, autoría de sus cambios y explicación de las decisiones.
