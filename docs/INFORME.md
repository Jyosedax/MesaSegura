# Informe final — MesaSegura

**Proyecto integrador de Aplicaciones Seguras**  
Maestría en Seguridad Informática  
Universidad Tecnológica de Panamá  
Diciembre de 2026

**Integrantes:**
- Jasseth Abrego
- Terry Madrid
- Joel Ramos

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

La ejecución #51, posterior a la integración del Pull Request #13 en main, finalizó satisfactoriamente con seis trabajos exitosos, una duración de 2 minutos y 12 segundos y seis artefactos registrados.

La ejecución posterior al PR #9 se conserva como evidencia histórica.

| Trabajo | Resultado |
|---|---|
| Pruebas automatizadas | Exitoso |
| Detección de secretos | Exitoso |
| Auditoría de dependencias | Exitoso |
| Análisis estático SAST | Exitoso |
| Construcción y análisis de imagen | Exitoso |
| Publicación | Exitoso |

El Pull Request #9 obtuvo una revisión humana aprobatoria y siete comprobaciones exitosas, incluyendo la aprobación del Quality Gate de SonarQube Cloud.

El PR #13 incorporó a Joel Ramos (@Jramos149) como revisor en CODEOWNERS para .github/ y Dockerfile, y obtuvo su aprobación antes de integrarse.

La aprobación de un Pull Request no equivale a la aprobación humana de un despliegue. Esta última queda pendiente de acreditación.

El PR #14, relativo a la fijación de acciones mediante SHA completos, no está integrado en main y no se considera un control implementado en la versión estable.

**Evidencias:**

- [Pull Request #13 — Revisión de CODEOWNERS](https://github.com/Jyosedax/MesaSegura/pull/13)
- [Pipeline #51 — Versión estable y artefactos SBOM](https://github.com/Jyosedax/MesaSegura/actions/runs/51449391595)
- [Pull Request #9 — Revisión e integración](https://github.com/Jyosedax/MesaSegura/pull/9)
- [Pipeline seguro — Evidencia histórica](https://github.com/Jyosedax/MesaSegura/actions/runs/51419892991)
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

Las ejecuciones de monitoreo #4, #5 y #6 finalizaron satisfactoriamente. En la ejecución #6, los trabajos de disponibilidad, cabeceras y reescaneo fueron exitosos; el ensayo de correo se omitió por diseño.

### Trazabilidad del despliegue

| Indicador | Resultado verificado |
|---|---|
| Plataforma | Render |
| Estado del despliegue | Live |
| Protocolo | HTTPS |
| Registro de imágenes | GitHub Container Registry |
| Endpoint de salud | Operativo |
| Identificación de versión | Verificada |

**Commit verificado:**

`3d65e756b74dab0d7590027b2b381b5b2c14ffa6`

**Imagen desplegada:**

`ghcr.io/jyosedax/mesasegura@sha256:f2264499b78a2213e4221277184fc36a7640a02b909bc4a16f48c97e967876d0`

El despliegue se observó en estado Live y el endpoint `/health` devolvió `{"status":"ok"}`. El endpoint `/version` devolvió el commit indicado.

**Evidencias:**

- [Aplicación HTTPS](https://mesasegura.onrender.com/)
- [Endpoint de salud](https://mesasegura.onrender.com/health)
- [Endpoint de versión](https://mesasegura.onrender.com/version)
- [Monitoreo #6](https://github.com/Jyosedax/MesaSegura/actions/runs/51421838866)
- [Monitoreo #4](https://github.com/Jyosedax/MesaSegura/actions/runs/51420562381)
- [Monitoreo #5](https://github.com/Jyosedax/MesaSegura/actions/runs/51420827793)
- [Documentación del despliegue](06-nube.md)

## 5. Gestión de incidentes y alertas

La aplicación incorpora controles destinados a impedir accesos no autorizados y registrar eventos de seguridad con información mínima.

La documentación técnica registra una prueba de acceso no autorizado, su denegación y la generación de un evento de auditoría.

Adicionalmente, se ejecutó un ensayo controlado de notificación mediante el workflow Monitoreo #7.

Durante este ensayo, los controles de disponibilidad, cabeceras y reescaneo finalizaron exitosamente. El trabajo `ensayo_correo` produjo intencionalmente un código de salida 1, permitiendo verificar la recepción de una notificación de fallo por correo electrónico.

| Control evaluado | Resultado |
|---|---|
| Disponibilidad de la aplicación | Exitoso |
| Validación de cabeceras | Exitoso |
| Reescaneo de vulnerabilidades | Exitoso |
| Generación de fallo controlado | Ejecutado |
| Notificación por correo electrónico | Confirmada |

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

Durante el proyecto, el uso de IA se complementó con revisiones humanas y verificaciones mediante pruebas automatizadas, análisis de seguridad y observación del despliegue.

La experiencia demuestra que una sugerencia generada por IA no constituye por sí sola evidencia de seguridad ni sustituye la validación técnica.

Las principales lecciones aprendidas fueron:

- Contrastar las propuestas generadas por IA con los requisitos técnicos y académicos.
- Revisar los cambios antes de integrarlos en la rama principal.
- Validar los controles mediante pruebas automatizadas.
- Proteger los secretos y evitar su exposición.
- Conservar evidencias reproducibles de las actividades realizadas.
- Mantener la supervisión humana durante el ciclo de desarrollo.

La responsabilidad por la aceptación de los cambios y la interpretación de los resultados permanece en el equipo humano.

Documentación complementaria: [Uso de IA](../USO_DE_IA.md).

## 8. Aportes individuales del equipo

La siguiente tabla recoge las actividades identificadas durante el seguimiento del proyecto. Cada integrante debe confirmar que la descripción representa sus aportes reales antes de la entrega definitiva.

| Integrante | Aporte identificado | Evidencia o estado |
|---|---|---|
| Jasseth Abrego | Participación en la implementación, configuración del pipeline, despliegue y validación de evidencias técnicas. | [Pipeline #51](https://github.com/Jyosedax/MesaSegura/actions/runs/51449391595). Alcance individual sujeto a confirmación. |
| Joel Ramos (@Jramos149) | Revisión humana y aprobación de cambios, incluida la incorporación de revisores en CODEOWNERS. | [PR #13](https://github.com/Jyosedax/MesaSegura/pull/13). |
| Terry Madrid | Integrante del equipo; actividades específicas pendientes de confirmación. | Pendiente de incorporar evidencia individual. |

No se asignan contribuciones no verificadas ni porcentajes individuales sin confirmación del equipo.

## 9. Conclusiones

MesaSegura demuestra la integración de controles de seguridad desde el diseño hasta el despliegue y monitoreo de una aplicación web de alcance académico.

La autorización por objeto, la autenticación, la gestión de sesiones y la protección de solicitudes constituyen los principales controles de aplicación documentados.

La ejecución exitosa del pipeline, la generación del SBOM y la correspondencia entre commit, digest y versión desplegada proporcionan evidencia de trazabilidad.

El monitoreo periódico y el ensayo controlado de notificación permiten demostrar capacidades de detección y alerta sin afirmar que ocurrió una interrupción real del servicio.

El proyecto evidencia la importancia de incorporar controles de seguridad durante todo el ciclo de vida del software, combinando automatización, revisión humana y gestión de riesgos.

Los resultados no implican ausencia absoluta de vulnerabilidades ni certifican la idoneidad de la aplicación para un entorno empresarial real. Los riesgos residuales identificados requieren tratamiento adicional antes de ampliar su alcance.

## 10. Recomendaciones y cierre de entrega

- Conservar la versión estable de main y sus evidencias de ejecución.
- Acreditar la aprobación humana del entorno de producción y conservar la captura del ruleset.
- No confundir la aprobación de código con la autorización del despliegue.
- Evaluar posteriormente la fijación de acciones mediante SHA completos, sin integrar el PR #14 mientras no supere todas las comprobaciones requeridas.
- Confirmar los aportes individuales de los integrantes.
- Verificar la vigencia de la presentación PDF y realizar el ensayo cronometrado de la defensa.
- Mantener disponible la aplicación durante el período de evaluación.
- Descargar los artefactos relevantes antes de que expire su retención.

## 11. Índice de evidencias y entregables

| Check | Documento o evidencia principal |
|---|---|
| Check 1 — Propuesta y amenazas | [Modelo de amenazas](01-modelo-de-amenazas.md) · [DFD](dfd.svg) |
| Check 2 — Vulnerabilidades | [Análisis OWASP, CWE y CVSS](02-analisis-de-vulnerabilidades.md) |
| Check 3 — Desarrollo seguro | [Controles](03-controles.md) · [Uso de IA](../USO_DE_IA.md) |
| Check 4 — SAST | [Triage](04-sast.md) · [SonarQube Cloud](https://sonarcloud.io/project/overview?id=Jyosedax_MesaSegura) |
| Check 5 — Pipeline | [Documentación](05-pipeline.md) · [PR #13](https://github.com/Jyosedax/MesaSegura/pull/13) · [Ejecución #51](https://github.com/Jyosedax/MesaSegura/actions/runs/51449391595) |
| Check 6 — Nube | [Responsabilidad compartida](06-nube.md) · [Aplicación](https://mesasegura.onrender.com/) |
| Check 7 — Incidente | [Informe](07-incidente.md) · [Monitoreo #6](https://github.com/Jyosedax/MesaSegura/actions/runs/51421838866) · [Ensayo #7](https://github.com/Jyosedax/MesaSegura/actions/runs/51421935663) |
| Check 8 — Defensa | [Presentación PDF](MesaSegura-defensa.pdf) · [Guion](DEFENSA.md) |

---

**Repositorio público:**  
https://github.com/Jyosedax/MesaSegura

**Aplicación desplegada:**  
https://mesasegura.onrender.com/

**Universidad Tecnológica de Panamá**  
**Maestría en Seguridad Informática — 2026**
