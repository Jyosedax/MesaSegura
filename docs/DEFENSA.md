# Defensa del proyecto integrador · MesaSegura

## Duración y objetivo

Exposición técnica de 10 minutos y sesión de preguntas de 5 minutos.

El objetivo es demostrar la integración de controles de seguridad durante el ciclo de vida de una aplicación, desde el modelado de amenazas y el desarrollo seguro hasta el despliegue y monitoreo en producción.

## Preparación de la demostración

Preparar una rama de demostración partiendo de `main` aprobado. El cambio propuesto consiste en reemplazar el título de bienvenida **Soporte interno** por **Soporte técnico** en `app/templates/login.html`.

Mantener este cambio pendiente hasta el ensayo o la presentación. Preparar sesiones independientes para los usuarios de prueba y coordinar la participación del revisor autorizado.

## Guion de exposición

| Tiempo | Actividad |
|---|---|
| 0:00–1:00 | Realizar el cambio, commit, push y apertura del Pull Request. Iniciar el cronómetro. |
| 1:00–2:30 | Presentar la arquitectura, los actores, las fronteras de confianza y el modelo de amenazas. |
| 2:30–5:30 | Demostrar la creación de tickets por Alba, la denegación de acceso a Bruno, el registro de auditoría y la actualización autorizada por el técnico. |
| 5:30–7:30 | Presentar las pruebas automatizadas, Gitleaks, pip-audit, SonarQube, Trivy y la aprobación humana. Fusionar únicamente cuando se cumplan los controles requeridos. |
| 7:30–9:15 | Mostrar la ejecución del pipeline en `main`, la publicación en GHCR, el SBOM y el despliegue en Render. Gestionar la aprobación del entorno `produccion` si está configurada como requisito. |
| 9:15–10:00 | Verificar la versión desplegada, presentar el monitoreo y la evidencia de notificación por correo. Explicar los riesgos residuales. |
| 10:00–15:00 | Responder las preguntas del evaluador. |

Si el despliegue no finaliza dentro del tiempo asignado, presentar las evidencias históricas verificadas e indicar el estado real de la ejecución en curso.

## Evidencias técnicas verificadas

- [Pull Request #9: integración del despliegue seguro y trazabilidad por digest](https://github.com/Jyosedax/MesaSegura/pull/9).
- [Pipeline seguro #37: ejecución exitosa en main](https://github.com/Jyosedax/MesaSegura/actions/runs/51419892991).
- [Monitoreo #4: disponibilidad, cabeceras y reescaneo](https://github.com/Jyosedax/MesaSegura/actions/runs/514205623
