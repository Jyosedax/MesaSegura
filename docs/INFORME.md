# Informe final — MesaSegura

**Proyecto integrador de Aplicaciones Seguras**  
Maestría en Seguridad Informática  
Universidad Tecnológica de Panamá  
Diciembre de 2026

## 1. Resumen ejecutivo

MesaSegura es una aplicación web orientada a la gestión de tickets de soporte técnico ficticios, desarrollada bajo un enfoque de seguridad desde el diseño y de integración de controles de seguridad durante el ciclo de vida del software (DevSecOps).

La solución permite que los solicitantes registren y consulten sus propios tickets, mientras que los técnicos únicamente pueden actualizar aquellos que les han sido asignados.

El proyecto integra controles de autenticación, autorización, gestión de sesiones, protección de datos, análisis de vulnerabilidades, integración continua, despliegue automatizado y monitoreo de seguridad en producción.

## 2. Decisiones de seguridad

| Control | Decisión implementada |
|---|---|
| Autorización | Validación del identificador, rol y relación del usuario con cada ticket. |
| Protección contra IDOR | Respuesta HTTP 404 genérica ante solicitudes de objetos fuera del alcance autorizado. |
| Autenticación | Protección de contraseñas mediante Argon2id y limitación de intentos de autenticación. |
| Gestión de sesiones | Identificadores opacos y sesiones revocables almacenadas en SQLite. |
| Protección CSRF | Validación de solicitudes antes de ejecutar operaciones de escritura. |
| Seguridad del contenedor | Ejecución mediante un usuario no privilegiado. |
| Seguridad HTTP | Validación de CSP, HSTS, X-Frame-Options y X-Content-Type-Options. |
| Seguridad del código | Análisis estático mediante SonarQube Cloud y aplicación del Quality Gate. |
| Cadena de suministro | Análisis de dependencias, detección de secretos, escaneo de imágenes y generación de SBOM. |
| Control de cambios | Protección de la rama main, revisión humana y comprobaciones automatizadas. |
| Trazabilidad | Asociación entre el commit, la imagen publicada y su digest SHA-256. |

Documentación técnica: [Controles de seguridad](03-controles.md).

## 3. Integración y despliegue continuo seguro

El pipeline de GitHub Actions incorpora controles automatizados que permiten evaluar la aplicación antes de su publicación.

La ejecución posterior a la integración del Pull Request #9 finalizó satisfactoriamente, con seis trabajos exitosos, una duración de 2 minutos y 16 segundos y seis artefactos registrados.

| Trabajo | Resultado |
|---|---|
| Pruebas automatizadas | Exitoso |
| Detección de secretos | Exitoso |
| Auditoría de dependencias | Exitoso |
| Análisis estático SAST | Exitoso |
| Construcción y análisis de imagen | Exitoso |
| Publicación | Exitoso |

El Pull Request #9 obtuvo una revisión humana aprobatoria y siete comprobaciones exitosas, incluyendo la aprobación del Quality Gate de SonarQube Cloud.

**Evidencias:**

- [Pull Request #9 — Revisión e integración](https://github.com/Jyosedax/MesaSegura/pull/9)
- [Pipeline seguro — Ejecución final](https://github.com/Jyosedax/MesaSegura/actions/runs/51419892991)
- [Proyecto SonarQube Cloud](https://sonarcloud.io/project/overview?id=Jyosedax_MesaSegura)
- [Documentación del pipeline](05-pipeline.md)

## 4. Despliegue y monitoreo en producción

MesaSegura incorpora un mecanismo de despliegue automatizado en Render y trazabilidad de la imagen mediante su digest SHA-256.

El monitoreo se configura para ejecutarse cada seis horas y también admite ejecuciones manuales.

Los controles comprenden:

- Verificación de disponibilidad mediante el endpoint de salud.
- Identificación de la versión desplegada.
- Validación de cabeceras HTTP de seguridad.
- Recuperación y contraste del digest de la imagen.
- Reescaneo de vulnerabilidades de severidad alta y crítica mediante Trivy.

Las ejecuciones de monitoreo #4 y #5 finalizaron satisfactoriamente.

**Evidencias:**

- [Monitoreo #4](https://github.com/Jyosedax/MesaSegura/actions/runs/51420562381)
- [Monitoreo #5](https://github.com/Jyosedax/MesaSegura/actions/runs/51420827793)
- [Documentación del despliegue](06-nube.md)

## 5. Gestión de incidentes y alertas

La aplicación incorpora controles destinados a impedir accesos no autorizados y registrar eventos de seguridad con información mínima.

La documentación técnica registra una prueba de acceso no autorizado, su denegación y la generación de un evento de auditoría.

Adicionalmente, se ejecutó un ensayo controlado de notificación mediante el workflow Monitoreo #7.

Durante este ensayo, los controles de disponibilidad, cabeceras y reescaneo finalizaron exitosamente. El trabajo ensayo_correo produjo intencionalmente un código de salida 1, permitiendo verificar la recepción de una notificación de fallo por correo electrónico.

Este resultado corresponde a una simulación controlada y no a una interrupción real de la aplicación.

**Evidencias:**

- [Monitoreo #7 — Ensayo controlado](https://github.com/Jyosedax/MesaSegura/actions/runs/51421935663)
- [Informe de incidente](07-incidente.md)

## 6. Riesgos residuales y tratamiento

| Riesgo residual | Tratamiento propuesto |
|---|---|
| Pérdida de datos por almacenamiento efímero | Implementar almacenamiento persistente, copias de seguridad y pruebas de restauración antes de un uso productivo real. |
| Limitaciones del control de autenticación detrás de proxies | Revisar la confianza de cabeceras, aplicar límites progresivos y evaluar MFA. |
| Aparición de nuevas vulnerabilidades | Mantener Dependabot, ejecutar reescaneos periódicos y aplicar actualizaciones mediante Pull Requests revisados. |
| Retención limitada de artefactos y registros | Conservar evidencias relevantes y establecer políticas de retención y responsables. |
| Dependencia de servicios externos | Documentar procedimientos de recuperación ante indisponibilidad de GitHub, GHCR, SonarQube Cloud o Render. |
| Latencia durante la demostración | Realizar ensayos previos y conservar evidencias de ejecuciones exitosas. |

La aceptación de estos riesgos se limita al alcance académico y al tratamiento de información ficticia.

## 7. Lecciones aprendidas del uso de inteligencia artificial

La inteligencia artificial se utilizó como herramienta de apoyo para el desarrollo, la revisión de código, la documentación y la resolución de problemas técnicos.

Durante el proyecto se
