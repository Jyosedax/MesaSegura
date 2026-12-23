# Pipeline seguro

Repositorio público [Jyosedax/MesaSegura](https://github.com/Jyosedax/MesaSegura). La rama `main` se inicializó con el diseño y se protegió con el [ruleset activo Proteger main](https://github.com/Jyosedax/MesaSegura/rules/30281651). El código y las evidencias preparadas se revisan en `desarrollo`.

El [PR #1](https://github.com/Jyosedax/MesaSegura/pull/1) está abierto como borrador. En la [ejecución inicial](https://github.com/Jyosedax/MesaSegura/actions/runs/51227965647) pasaron las pruebas, Gitleaks y dependencias. Desde entonces se configuraron las variables públicas de Sonar. Falta el secreto de análisis, la aprobación de otro integrante y la ejecución aprobada en `main`.

La [ejecución posterior a las correcciones](https://github.com/Jyosedax/MesaSegura/actions/runs/51229315809) mantuvo esos tres jobs en verde. El [análisis automático del PR](https://sonarcloud.io/dashboard?id=Jyosedax_MesaSegura&pullRequest=1) quedó en verde. El job obligatorio `sast` sigue bloqueado hasta configurar su secreto, por lo que `imagen` aún se omite.

[Configuración del ruleset recuperada de GitHub](evidencias/ruleset-main.json). Dependabot alerts está activo. El entorno `production` está restringido a la rama `main`, exige aprobación del titular y bloquea la autoaprobación y las excepciones de administrador. Falta añadir a otro integrante autorizado antes del primer despliegue.

El workflow ejecuta pruebas y sube cobertura. Sonar espera al Quality Gate. Gitleaks revisa todas las referencias disponibles y el HEAD con redacción. Su binario oficial tiene checksum verificado. pip-audit revisa dependencias. Trivy bloquea por HIGH o CRITICAL, incluso si el aviso aún no tiene corrección. El contenedor ejecuta como UID 10001. Dependabot revisa Python, Docker y Actions semanalmente. Los SHA de las Actions se resolvieron por la API de los repositorios oficiales de cada Action.

`publicar` solo puede ejecutarse por push a `main` y exige autorización del entorno `production`. Tiene escritura en GHCR y restaura el tar que produjo el job que escaneó la imagen. Usa una etiqueta con el commit completo y despliega el digest resultante de la misma imagen. Genera y valida `sbom.spdx.json`.

## Configuración real en GitHub

1. Crear un repositorio independiente en la cuenta `Jyosedax` con `main` inicial y visibilidad pública. Confirmar los colaboradores del equipo y que un compañero de la UTP acepte y pueda revisar.
2. Añadir en [.github/CODEOWNERS](../.github/CODEOWNERS) al compañero con escritura que revisará los cambios de `/.github/` y `/Dockerfile`. Ya figura la cuenta de destino indicada, `Jyosedax`. Habilitar Dependabot alerts.
3. Configurar Sonar según el [check 4](04-sast.md). Preconfigurar el ruleset desde el primer momento y añadir los nombres de checks tras su primera aparición. Publicar la rama `desarrollo` contra `main` y abrir un PR entre ramas del mismo repositorio. Si el `main` inicial tiene un commit de README generado por GitHub, integrar el historial de trabajo mediante rebase sobre ese commit antes de subir la rama.
4. Ruleset activo para la rama por defecto con lista de excepciones vacía, PR con mínimo una aprobación real de otro integrante, revisión de CODEOWNERS y bloqueo de force pushes. Exigir `pruebas`, `sast`, `secretos`, `dependencias` e `imagen` del origen GitHub Actions. Activar la caducidad de aprobaciones con nuevos cambios.
5. Crear el entorno `production` antes de cualquier push de código a `main`. Limitarlo a `main`, exigir un revisor real, impedir la autoaprobación y deshabilitar bypass de administrador.
6. Tras aprobar y fusionar el PR, aprobar `publicar` en la ejecución de `main`. En el primer arranque, la imagen y el SBOM pueden existir antes de que exista el hook. El paso de despliegue debe fallar si falta configuración. Luego hacer público el paquete, preparar Render con esa imagen y volver a ejecutar y aprobar `publicar` con el hook configurado. Mantener el mismo commit y digest y comprobar el resultado real.
7. Guardar captura de ruleset, PR con la aprobación, aprobación del entorno, Trivy, auditoría y acciones Dependabot. Descargar el SBOM. Cotejar la etiqueta, digest, registro `despliegue.json` y `/version`. Revisar los enlaces en sesión anónima.

La guía de 12 páginas se usa como referencia de los pasos 1 a 8. Para este semestral se usa un repositorio propio, se mantiene la aprobación real y se comprueba el bloqueo con la configuración del gate y las ejecuciones reales que produzca el equipo.

| Evidencia | Estado |
|---|---|
| PR aprobado desde cuenta de otro integrante | Bloqueado hasta identificar revisor |
| Ruleset, CODEOWNERS y producción aprobada | Ruleset y protección de `production` verificados. CODEOWNERS apunta al titular. Falta añadir al compañero y obtener la aprobación del primer despliegue. |
| Main verde y paquete público GHCR | Pendiente |
| SBOM y registro de despliegue de un run real | Pendiente |

[Rulesets de GitHub](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets), [Entornos de despliegue de GitHub](https://docs.github.com/en/actions/how-tos/deploy/configure-and-manage-deployments/manage-environments)
