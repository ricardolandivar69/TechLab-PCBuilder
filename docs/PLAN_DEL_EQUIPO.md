# Plan de trabajo real: Ricardo, Ángel y Carlos

**Producto:** TechLab PCBuilder. **Dos variantes:** BASIC y PREMIUM. **Una sola base de código.**

## Aclaración sobre el video

La guía del Componente Práctico 2 de UNEMI pide **un video grupal de 10 a 15 minutos**. No son 15 minutos por estudiante. Todos deben hablar, compartir pantalla y explicar técnicamente **acciones reales que realizaron**. Para evidenciar colaboración, un solo desarrollador no debe realizar commits fingiendo ser los demás.

## Reparto propuesto (a validar entre compañeros)

| Integrante | Rama | Trabajo tangible que puede modificar | Demostración |
|---|---|---|---|
| Ricardo Landivar Garcia | `feature/ci-cd-ricardo` | Ajustar CI en `.github/workflows/ci.yml`, probar ambas variantes, conectar Render, documentación y despliegue | Workflows, artefactos, resultado de Render, dos releases |
| Ángel Punina | `feature/catalogo-angel` | Agregar al menos dos piezas nuevas a `builder/catalog.py`, actualizar precio/demo y añadir tests propios en `tests/test_domain.py` | Producto nuevo en interfaz, test local y PR |
| Carlos Llivisupa | `feature/premium-carlos` | Ampliar una regla de validación en `builder/domain.py` o mejorar `builder/pdf_export.py`, añadir test y documento de variante | Compatibilidad real y PDF, cambios visibles en PR |

**El ZIP trae una base funcional** para evitar que los tres comiencen desde cero. Los aportes anteriores son tareas pendientes deliberadas para asegurar participación verificable; pueden cambiarlos por otros aportes reales equivalentes.

## Secuencia sugerida

1. **Ricardo:** crea repositorio y sube versión inicial a `main`; crea `develop`. No publica como suyo el trabajo futuro de otros.
2. **Ricardo, Ángel y Carlos:** aceptan invitación de colaboración (si es repositorio privado o necesitan escribir directamente), clonan, crean sus ramas desde `develop`.
3. **Ángel:** agrega catálogo y tests; hace commit(s) propios y PR a `develop`. Guarda capturas.
4. **Carlos:** modifica lógica Premium/PDF y tests; hace commit(s) propios y PR a `develop`. Guarda capturas.
5. **Ricardo:** ajusta documentación, CI y Render; PR de `feature/ci-cd-ricardo` a `develop`.
6. Se ejecutan pruebas del workflow y se revisan los tres PR.
7. Se documenta una **falla de prueba intencional en rama temporal**, se corrige, se comprueba la transición rojo/verde. **No fusionar el commit fallido.**
8. PR de `develop` a `main`, verificar CI, observar despliegue automático en Render.
9. Marcar **dos hitos diferentes** en GitHub Releases, con cambios reales entre ellos. Se puede taguear `v1.0.0` sobre el primer hito BASIC estable y `v1.1.0` sobre el hito posterior a los aportes del equipo.
10. Grabar demostración 14 minutos, editar mínimamente y colocar enlaces en el PDF técnico.

## Qué debe demostrar cada uno en pantalla

- **Ricardo:** `.github/workflows/ci.yml`, dos checks por variante, artefactos ZIP, `render.yaml`, despliegue en Render.
- **Ángel:** `builder/catalog.py`, nuevo ítem seleccionado, sus tests, su commit y Pull Request.
- **Carlos:** `builder/domain.py` y/o `builder/pdf_export.py`, configuración `PCBUILDER_VARIANT`, un caso incompatible y uno compatible, su Pull Request.

Si la participación real difiere de este reparto, ajustar el informe y el guion. El trabajo se evalúa por evidencias auténticas, no por nombres impresos.

## Riesgos y verificaciones

- La guía dice **grupo de 4 a 5 estudiantes**. Son tres; solicitar autorización o incorporar miembros.
- Sin conexión a GitHub y Render no se puede afirmar que CI/CD esté ejecutada.
- La cuenta gratis de Render puede tardar en despertar; abrir el enlace antes del video.
- Registrar fecha, URLs, rama y hash de cada ejecución/captura.
