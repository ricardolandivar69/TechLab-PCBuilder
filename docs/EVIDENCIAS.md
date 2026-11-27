# Lista de evidencias para el PDF institucional

Guardar capturas de pantalla legibles, sin filtros de realce o recreaciones. Recortar solamente barras vacías, ventanas ajenas y áreas sobrantes; mantener visibles el contexto, nombres de rama y resultados importantes.

## Fase 1 - Producto y planificación

- Portada institucional UNEMI, docentes e integrantes correctos.
- Propósito de TechLab PCBuilder y tabla BASIC/PREMIUM.
- Reparto de tareas; diagrama de características en `docs/diagramas/`.

## Fase 2 - Control de versiones

- Vista de GitHub con ramas `main`, `develop`, `feature/...`.
- Commits **reales de Ricardo, Ángel y Carlos** (autor visible).
- Capturas de PR y revisiones.
- Dos releases con etiquetas `v1.0.0` y `v1.1.0`, fechas y cambios diferentes.

## Fase 3 - Integración continua

- Archivo `.github/workflows/ci.yml`.
- Checks de ambas variantes aprobados.
- Artefactos ZIP disponibles en la ejecución.
- Evidencias de fallo y corrección con logs y URL de cada ejecución.
- Conteo real de pruebas de negocio y Django.

## Fase 4 - Despliegue continuo

- Configuración `After CI Checks Pass` o YAML `autoDeployTrigger: checksPass`.
- Historial de Render con despliegue exitoso asociado a commit de `main`.
- Página web funcionando en URL `onrender.com` y `/health/`.
- Para demostrar condición, relacionar el check fallido de rama de prueba con la ausencia de despliegue a `main`; si necesitan mostrar fallo directo de main, hacerlo bajo supervisión.

## Fase 5 - Variabilidad y reutilización

- BASIC: catálogo, total y bloque de validación desactivado.
- PREMIUM: compatibilidad activada, caso con CPU AM5 y placa AM4; luego caso compatible y PDF generado.
- `product_config.py`, pruebas de variantes y diagrama.
- Explicar que los módulos comparten `builder/catalog.py` y `builder/domain.py` sin copia del proyecto.

## Informe y video

- PDF con introducción, objetivo, sistema, herramientas y su justificación, responsabilidades, cinco fases con evidencia, diagrama CI/CD, modelo de características, pruebas, conclusiones y referencias APA 7.
- Agregar los enlaces **reales y accesibles** de GitHub y del video; probarlos antes de enviar.
- Video de 10-15 minutos: todos hablan, comparten pantalla y demuestran procedimientos.

**Nunca colocar en las capturas** contraseñas, variables secretas, claves API o deploy hooks de Render.
