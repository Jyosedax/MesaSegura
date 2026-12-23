# Informe final · MesaSegura

MesaSegura gestiona tickets de soporte ficticios. Un solicitante crea y lee sus tickets. Un técnico actualiza únicamente los asignados. El flujo se verificó en pruebas automatizadas y en Edge. [Controles y verificación](03-controles.md)

## Decisiones de seguridad

- El servidor filtra cada ticket por identificador, rol y relación con la cuenta. Los solicitantes ven un 404 genérico si el objeto está fuera de su alcance.
- El servidor conserva sesiones revocables en SQLite. El navegador recibe un identificador opaco. Se valida CSRF antes de escrituras y se limita el volumen de autenticación antes del cálculo Argon2id.
- SQLite mantiene pequeño el alcance de la demostración. En el plan gratuito de Render se pierde el archivo al reiniciar, desplegar o suspenderse por inactividad. El archivo local puede conservarse entre reinicios si existe. Todas las sesiones expiran o se invalidan al reiniciar.
- La entrega exige que la imagen se escanee antes de publicar. Se planea usar el digest en Render y conservar el commit, el SBOM y la evidencia de aprobación. La ejecución externa aún está pendiente.
- La prueba de incidente denegó acceso y produjo una línea de auditoría con datos mínimos. El workflow comprueba salud, cabeceras y CVE de la imagen publicada. [Informe de incidente](07-incidente.md)

## Riesgos residuales y tratamiento

| Riesgo | Tratamiento previsto |
|---|---|
| Pérdida de datos ficticios en Render gratuito | Reiniciar la demostración con nuevas cuentas aprovisionadas desde el mismo entorno y tickets ficticios. Para un uso duradero, emplear almacén persistente, copias y pruebas de restauración. |
| Clientes agrupados por proxy o bloqueo provocado de una cuenta | Verificar origen de los headers del proxy y ajustar la política de confianza. Valorar límites progresivos y MFA si cambia el alcance. |
| Nueva CVE o dependencia retirada | Revisar Dependabot y Trivy. Actualizar la dependencia, aprobar el PR y desplegar nuevamente por digest. |
| Retención limitada de logs y artifacts | Descargar las evidencias evaluadas y conservar su contexto. Programar retención de logs con responsables y revisar que el registro de despliegue siga disponible. |
| Día de la defensa con latencia de CI o Render | Cronometrar un ensayo real con el revisor. Abrir desde el inicio el PR de la demostración y mantener visible el estado de la ejecución. |

## Lecciones del uso de IA

Hubo que comprobar dependencias, compatibilidad y resultados reales. Un workflow válido a nivel de sintaxis no demuestra que GitHub, Sonar, GHCR y Render estén vinculados ni que una aprobación haya ocurrido. La revisión humana debe conservar su propia trazabilidad. [Registro de IA](../USO_DE_IA.md)

## Aportes del equipo

La cuenta indicada para alojar el repositorio es `Jyosedax`. Los commits de preparación local usan autoría identificada como Codex. Las contribuciones humanas se registrarán tras contrastar el historial y obtener confirmación del equipo.

| Integrante | Aporte real confirmado | Commit o PR | Confirmación |
|---|---|---|---|
| Titular de la cuenta indicada | Pendiente | Pendiente | Pendiente |
| Compañero revisor | Pendiente de identificar | Pendiente | Pendiente |
| Otros integrantes, si los hay | Pendiente de confirmar | Pendiente | Pendiente |

[Guion y preguntas](DEFENSA.md) · [Matriz](MATRIZ.md)
