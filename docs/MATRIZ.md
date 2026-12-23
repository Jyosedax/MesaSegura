# Matriz de cumplimiento · MesaSegura

## Proyecto integrador de Aplicaciones Seguras

**Universidad Tecnológica de Panamá**  
Maestría en Seguridad Informática  
Fecha de actualización: 23 de diciembre de 2026

## Objetivo

Consolidar el estado de cumplimiento de los requisitos académicos y técnicos del proyecto MesaSegura, garantizando la trazabilidad entre los controles implementados, las evidencias disponibles y las actividades pendientes de validación.

## Matriz de cumplimiento

| Check | Peso | Evidencia exigida | Estado | Documentación | Validación pendiente |
|---|---:|---|---|---|---|
| 1 · Diseño | 10 % | Descripción, DFD e inventario STRIDE | Documentado | [Modelo de amenazas](01-modelo-de-amenazas.md) | Verificar entrega académica. |
| 2 · Riesgos | 10 % | OWASP vigente, cinco CWE y CVSS | Documentado | [Análisis de vulnerabilidades](02-analisis-de-vulnerabilidades.md) | Verificar entrega académica. |
| 3 · Aplicación | 15 % | Repositorio, permalinks y declaración de IA | Documentado | [Controles](03-controles.md) | Verificar accesibilidad de enlaces y entrega. |
| 4 · SAST | 10 % | Proyecto público, Quality Gate, hotspots y correcciones | Quality Gate superado | [Análisis SAST](04-sast.md) | Confirmar evidencia completa de hotspots y correcciones. |
| 5 · Pipeline | 15 % | PR aprobado, main verde, GHCR, SBOM y ruleset | Ejecución exitosa | [Pipeline seguro](05-pipeline.md) | Consolidar evidencias de artefactos y protección de rama. |
| 6 · Nube | 10 % | HTTPS pública y despliegue automatizado | Servicio operativo | [Despliegue en nube](06-nube.md) | Consolidar evidencia de Render Live, versión y digest. |
| 7 · Incidente | 10 % | Monitoreo, correo y captura de logs | Monitoreo y notificación verificados | [Informe de incidente](07-incidente.md) | Consolidar evidencia del incidente y recepción del correo. |
| 8 · Defensa | 20 % | Informe, presentación, aportes y demostración | En cierre | [Informe final](INFORME.md), [Defensa](DEFENSA.md) y [Presentación](MesaSegura-defensa.pdf) | Confirmar aportes, revisar presentación y cronometrar demostración. |

**Ponderación académica total: 100 %.**

## Evidencias técnicas

| Evidencia | Resultado | Referencia |
|---|---|---|
| Repositorio del proyecto | Disponible | [GitHub](https://github.com/Jyosedax/MesaSegura) |
| Análisis estático | Quality Gate superado en PR | [SonarQube Cloud](https://sonarcloud.io/project/overview?id=Jyosedax_MesaSegura) |
| Revisión humana | PR aprobado y fusionado | [Pull Request #9](https://github.com/Jyosedax/MesaSegura/pull/9) |
| Pipeline en main | Success, seis jobs exitosos y seis artefactos | [Pipeline #37](https://github.com/Jyosedax/MesaSegura/actions/runs/51419892991) |
| Monitoreo de producción | Disponibilidad, cabeceras y reescaneo exitosos | [Monitoreo #4](https://github.com/Jyosedax/MesaSegura/actions/runs/51420562381) |
| Segunda validación de monitoreo | Success | [Monitoreo #5](https://github.com/Jyosedax/MesaSegura/actions/runs/51420827793) |
| Ensayo de notificación | Fallo controlado y recepción de correo comprobada | [Monitoreo #7](https://github.com/Jyosedax/MesaSegura/actions/runs/51421935663) |
| Informe final | Aprobado y fusionado a main | [Pull Request #10](https://github.com/Jyosedax/MesaSegura/pull/10) |
| Guion de defensa | Actualización propuesta | [Pull Request #11](https://github.com/Jyosedax/MesaSegura/pull/11) |

## Revisión humana y responsabilidades

La cuenta Jyosedax administra el repositorio y ha realizado actividades de integración, configuración, validación y actualización documental.

La cuenta Jramos149 participó como revisor autorizado, con aprobaciones verificadas en los Pull Requests #9 y #10.

La identificación académica de los integrantes, la distribución definitiva de responsabilidades y la confirmación de sus aportes deberán corresponder a las contribuciones reales del equipo.

No se comparten credenciales entre integrantes.

## Actividades de cierre

- Confirmar la aprobación y fusión del Pull Request #11.
- Verificar la última ejecución del pipeline en main.
- Consolidar los enlaces de entrega académica.
- Verificar la presentación y su correspondencia con el informe final.
- Confirmar la identificación y los aportes de los integrantes.
- Registrar los tiempos reales del ensayo de defensa.
- Conservar las capturas, reportes, SBOM y evidencias de notificación.

## Conclusión

MesaSegura cuenta con evidencias de ejecución exitosa del pipeline seguro, revisión humana, análisis estático, controles sobre imágenes Docker, monitoreo de producción y notificación ante un fallo controlado.

Las actividades pendientes corresponden al cierre documental, la comprobación de evidencias específicas y la preparación de la defensa académica. La acreditación definitiva de los requisitos queda sujeta a su verificación y evaluación por el docente.

[Informe final](INFORME.md) · [Guion de defensa](DEFENSA.md) · [Entregas académicas](ENTREGAS.md)
