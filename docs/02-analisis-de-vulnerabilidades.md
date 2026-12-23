# Análisis de vulnerabilidades

Edición consultada el 23 de diciembre de 2026 (UTC). [OWASP Top 10:2025](https://top10.owasp.org/2025/)

| Categoría | Aplicabilidad y escenario de diseño | Control de MesaSegura |
|---|---|---|
| A01 · Control de acceso roto | Alta. Lectura o edición de tickets fuera del alcance del rol. | Filtro por objeto y rol en servidor. CSRF en escrituras. |
| A02 · Configuración insegura | Alta. Sesiones expuestas si se despliega HTTP o debug. | TLS en Render, headers, cookies seguras y debug apagado. |
| A03 · Fallos de cadena de suministro | Alta. Dependencias, imagen o Actions comprometidas. | Versiones fijas, SHA completos, Gitleaks, auditoría y Trivy bloqueantes. Dependabot y SBOM. |
| A04 · Fallos criptográficos | Alta. Almacenamiento inseguro de contraseñas o tránsito sin TLS. | Argon2id, TLS y cookies Secure. |
| A05 · Inyección | Alta. Campos de título y descripción llegan a SQLite y a HTML. | Parámetros enlazados, escape de plantillas y CSP. |
| A06 · Diseño inseguro | Alta. Permisos solo en la interfaz o trabajo sin fronteras. | Modelo STRIDE, política por objeto y pruebas de recorrido. |
| A07 · Fallos de autenticación | Alta. Intentos excesivos o sesiones sin invalidación. | Límite atómico, respuestas genéricas, rotación, expiración y logout real. |
| A08 · Fallos de integridad de software o datos | Alta. La imagen desplegada podría diferir de la escaneada. | Transferencia de tar del mismo run, publicación con SHA y despliegue por digest. |
| A09 · Fallos de registro y alertas | Alta. Denegaciones y caída del servicio pueden pasar inadvertidas. | Eventos con hora UTC y razón, monitor periódico y correo por comprobar. |
| A10 · Manejo incorrecto de condiciones excepcionales | Alta. Cuerpos grandes, identificadores fuera del rango o SQLite indisponible. | Lectura acotada, validación, respuesta genérica y transacciones. |

## Escenarios previstos

Cada puntuación base usa CVSS **3.1**. Los cinco vectores se ejecutaron con `CVSS31.calculateCVSSFromVector` del calculador oficial. Los impactos modelan cada fallo **si el control estuviera ausente**. Ninguno de estos escenarios se registró como vulnerabilidad observada en la implementación. [Calculador de FIRST](https://www.first.org/cvss/calculator/3-1), [implementación oficial de FIRST](https://www.first.org/cvss/calculator/cvsscalc31.js)

| Orden | Riesgo hipotético y CWE | Vector base completo | Base | Prioridad operativa |
|---:|---|---|---:|---|
| 1 | Entrada estructurada interpretada como instrucción SQL por una ruta autenticada. [CWE-89](https://cwe.mitre.org/data/definitions/89.html) | `CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:H` | 8.8 | Alta. Comprometería toda la base y la continuidad. Parametrizar antes de exponer rutas. |
| 2 | Lectura de un ticket ajeno por un solicitante autenticado. [CWE-639](https://cwe.mitre.org/data/definitions/639.html) | `CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:U/C:L/I:N/A:N` | 4.3 | Alta para el equipo. La confidencialidad entre cuentas es el requisito central. |
| 3 | Texto almacenado se interpreta como código al abrir un ticket en el navegador de otra cuenta. [CWE-79](https://cwe.mitre.org/data/definitions/79.html) | `CVSS:3.1/AV:N/AC:L/PR:L/UI:R/S:C/C:L/I:L/A:N` | 5.4 | Alta. El técnico abre contenido de ambos solicitantes en el flujo normal. |
| 4 | Adivinación remota de una contraseña de solicitante si faltara el límite. [CWE-307](https://cwe.mitre.org/data/definitions/307.html) | `CVSS:3.1/AV:N/AC:H/PR:N/UI:N/S:U/C:L/I:L/A:N` | 4.8 | Media. El supuesto exige adivinar una contraseña individual fuerte. Limitar y observar. |
| 5 | Cambio no consentido de un estado con intervención de un técnico ya autenticado y ausencia de CSRF. [CWE-352](https://cwe.mitre.org/data/definitions/352.html) | `CVSS:3.1/AV:N/AC:L/PR:N/UI:R/S:U/C:N/I:L/A:N` | 4.3 | Media. Afecta integridad del ticket y requiere interacción de la víctima. |

## Resultados observados

Las pruebas automatizadas e interactivas verificaron controles de autorización, sesión, CSRF, límite y validación. El HTTP 404 de la prueba del incidente demuestra una denegación esperada. El análisis de dependencias informa cero avisos conocidos para los requisitos resueltos localmente. El [análisis SAST](04-sast.md) requiere ejecución externa.
