# Matriz de avance · MesaSegura

| Check | Peso | Evidencia exigida | Estado | Archivo local | Pendiente | Responsable propuesto |
|---|---:|---|---|---|---|---|
| 1 · Diseño | 10 % | Descripción, DFD e inventario STRIDE | Bloqueado | [Modelo](01-modelo-de-amenazas.md) | Trabajo local verificado. Publicar y abrir el enlace | Diseño |
| 2 · Riesgos | 10 % | OWASP vigente, 5 CWE y CVSS | Bloqueado | [Análisis](02-analisis-de-vulnerabilidades.md) | Cinco puntajes validados. Publicar y abrir el enlace | Diseño |
| 3 · Aplicación | 15 % | Repositorio, permalinks y declaración de IA | Bloqueado | [Controles](03-controles.md) | Pruebas locales y Edge verificados. Publicar y comprobar permalinks | Aplicación |
| 4 · SAST | 10 % | Proyecto público, gate, hotspots y 3 correcciones | Bloqueado | [SAST](04-sast.md) | Siete correcciones verificadas y gate automático del PR verde. Configurar el secreto, verificar el gate de CI y completar la evidencia de hotspots | CI |
| 5 · Pipeline | 15 % | PR aprobado, main verde, GHCR, SBOM y ruleset | Bloqueado | [Operación](05-pipeline.md) | PR en borrador, ruleset y producción configurados. Confirmar compañero y ejecutar los controles | CI y revisor |
| 6 · Nube | 10 % | HTTPS pública y ejecución del despliegue | Bloqueado | [Nube](06-nube.md) | Confirmar acceso al servicio Render | Operación |
| 7 · Incidente | 10 % | Monitoreo verde, correo y captura de logs | Bloqueado | [Incidente](07-incidente.md) | Incidente local verificado. Validar producción y recepción de correo | Operación |
| 8 · Defensa | 20 % | Informe, presentación, aportes y demostración | Bloqueado | [Informe](INFORME.md) y [diapositivas](MesaSegura-defensa.pdf) | Confirmar aportes, publicar evidencias y cronometrar el ciclo real | Equipo |

El equipo debe confirmar el grupo del Módulo 8, la afiliación única de cada estudiante y la lista de colaboradores. Falta identificar a otro integrante que revise el PR desde su cuenta. Reparto sugerido de contribuciones verificables: diseño y validación CVSS, aplicación y pruebas, pipeline y revisión SAST, operación y defensa. Si hay menos de cuatro integrantes, combinar responsabilidades y conservar un revisor distinto del autor.

## Punto de reanudación

1. Confirmar compañero revisor y grupo del Módulo 8. El [repositorio público](https://github.com/Jyosedax/MesaSegura) ya existe y `main` tiene un ruleset activo.
2. Añadir al compañero al repositorio y a CODEOWNERS. Completar la [revisión del primer PR y la configuración de producción](05-pipeline.md). Ningún integrante debe compartir credenciales.
3. Vincular SonarQube Cloud, capturar el primer análisis y completar el triage. Tras pasar los controles y obtener las dos aprobaciones reales, publicar la imagen y configurar [Render](06-nube.md).
4. Lanzar Monitoreo manual, comprobar correo, descargar SBOM y abrir las evidencias en sesión anónima. Completar los enlaces en [Entregas](ENTREGAS.md) y cronometrar la defensa.
