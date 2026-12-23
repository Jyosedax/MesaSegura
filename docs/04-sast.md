# SonarQube Cloud

## Estado actual

**Estado: Operativo — Quality Gate aprobado.**

El proyecto público MesaSegura se encuentra integrado con GitHub Actions y SonarQube Cloud para ejecutar análisis estático de código (SAST) dentro del pipeline CI/CD seguro.

Las variables SONAR_ORGANIZATION y SONAR_PROJECT_KEY están configuradas. El secreto SONAR_TOKEN está almacenado en GitHub Actions y permite ejecutar el análisis automatizado.

## Resultados del análisis

| Indicador | Resultado |
|---|---|
| Quality Gate | Passed |
| Cobertura de código en desarrollo | 93.9 % |
| Cobertura del Pull Request #1 | 93.9 % |
| Líneas sujetas a cobertura | 262 |
| Líneas cubiertas | 246 |
| Líneas sin cobertura | 16 |
| Security Hotspots revisados en main | 100 % |
| Quality Gate de main | Aprobado |
| Quality Gate de desarrollo | Aprobado |
| Quality Gate del Pull Request #1 | Aprobado |
| Ejecución del job SAST #26 | Exitosa |

## Evidencia inicial

El análisis inicial de main quedó registrado el 22 de diciembre de 2026 a las 21:24 (UTC-5), sobre el commit de diseño cc612b674770e76312babd4965db63325a41b3f8.

El análisis inicial del Pull Request #1 obtuvo un resultado ERROR debido a la calificación de seguridad del código nuevo.

La primera ejecución del pipeline confirmó el funcionamiento de las pruebas, Gitleaks y la auditoría de dependencias. Inicialmente, el job SAST presentó un inconveniente relacionado con la configuración del secreto SONAR_TOKEN, posteriormente resuelto.

- [Primera ejecución del pipeline](https://github.com/Jyosedax/MesaSegura/actions/runs/51227965647)
- [Análisis del Pull Request #1](https://sonarcloud.io/dashboard?id=Jyosedax_MesaSegura&pullRequest=1)

## Documentación de hallazgos corregidos

Durante el análisis inicial se identificaron siete hallazgos: seis relacionados con seguridad y uno con accesibilidad.

| Hallazgo real | Antes | Corrección aplicada |
|---|---|---|
| [S8541 - Pruebas](https://sonarcloud.io/project/issues?id=Jyosedax_MesaSegura&pullRequest=1&open=AaKguH1UyhlVb78Tls6s) | pip permitía distribuciones fuente. | Instalación exclusiva de wheels. |
| [S8544 - Pruebas](https://sonarcloud.io/project/issues?id=Jyosedax_MesaSegura&pullRequest=1&open=AaKguH1UyhlVb78Tls6t) | Dependencias transitivas sin hashes. | Versiones fijadas y verificación SHA-256. |
| [S6506 - Gitleaks](https://sonarcloud.io/project/issues?id=Jyosedax_MesaSegura&pullRequest=1&open=AaKguH1UyhlVb78Tls6u) | Redirecciones sin exigir HTTPS en todos los saltos. | Descargas y redirecciones limitadas a HTTPS, con verificación SHA-256. |
| [S8541 - Auditoría](https://sonarcloud.io/project/issues?id=Jyosedax_MesaSegura&pullRequest=1&open=AaKguH1UyhlVb78Tls6v) | Instalación de herramientas con posibilidad de distribuciones fuente. | Instalación de wheels con verificación de integridad. |
| [S8541 - Docker](https://sonarcloud.io/project/issues?id=Jyosedax_MesaSegura&pullRequest=1&open=AaKguH1WyhlVb78Tls6w) | La imagen admitía distribuciones fuente. | Instalación de dependencias exclusivamente mediante wheels. |
| [S8544 - Docker](https://sonarcloud.io/project/issues?id=Jyosedax_MesaSegura&pullRequest=1&open=AaKguH1WyhlVb78Tls6x) | Dependencias sin comprobación de integridad durante la instalación. | Incorporación de hashes SHA-256 y validación mediante pip. |
| [S9379 - Accesibilidad](https://sonarcloud.io/project/issues?id=Jyosedax_MesaSegura&pullRequest=1&open=AaKguH0TyhlVb78Tls6r) | Foco automático en el campo de usuario. | Eliminación del foco automático. |

El análisis posterior registró los siete hallazgos como FIXED y obtuvo un Quality Gate aprobado.

- [Commit histórico de corrección](https://github.com/Jyosedax/MesaSegura/commit/a367c55a030a6c721b0f1f41aef607d5fe0101c3)
- [Ejecución posterior a las correcciones](https://github.com/Jyosedax/MesaSegura/actions/runs/51229315809)

Estas correcciones corresponden al análisis histórico documentado. Su permanencia debe comprobarse frente a la versión definitiva del pipeline y del Dockerfile.

## Validación del pipeline CI/CD

La ejecución número 26 del pipeline seguro confirmó la finalización exitosa de los siguientes controles:

- Pruebas automatizadas.
- Detección de secretos.
- Auditoría de dependencias.
- Análisis estático SAST.
- Validación de la imagen Docker.

El job de publicación no se ejecutó debido a que esta ejecución corresponde a un Pull Request y no a una publicación desde main.

[Evidencia del pipeline exitoso](https://github.com/Jyosedax/MesaSegura/actions/runs/51310825771)

## Evidencias de cumplimiento

| Evidencia | Estado |
|---|---|
| Proyecto público de SonarQube Cloud | Verificado |
| Integración con GitHub Actions | Verificada |
| Configuración de SONAR_TOKEN | Operativa |
| Quality Gate | Aprobado |
| Cobertura de código | 93.9 % |
| Security Hotspots en main | 100 % revisados |
| Documentación histórica de siete hallazgos | Disponible |
| Ejecución del job SAST #26 | Exitosa |

## Enlaces de verificación

- [Proyecto público SonarQube Cloud](https://sonarcloud.io/project/overview?id=Jyosedax_MesaSegura)
- [Cobertura de la rama desarrollo](https://sonarcloud.io/component_measures?id=Jyosedax_MesaSegura&branch=desarrollo)
- [Cobertura del Pull Request #1](https://sonarcloud.io/component_measures?id=Jyosedax_MesaSegura&pullRequest=1)
- [Security Hotspots](https://sonarcloud.io/project/security_hotspots?id=Jyosedax_MesaSegura)
- [Pipeline seguro exitoso](https://github.com/Jyosedax/MesaSegura/actions/runs/51310825771)

## Conclusión

La integración de SonarQube Cloud con GitHub Actions permite incorporar el análisis estático de seguridad como parte del ciclo de desarrollo de MesaSegura.

Los resultados obtenidos evidencian un Quality Gate aprobado, una cobertura de código del 93.9 % y la documentación de siete hallazgos corregidos durante el proceso de desarrollo.

Estos controles contribuyen a la identificación temprana de vulnerabilidades, la trazabilidad de las correcciones y la mejora continua de la seguridad del software.
