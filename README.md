# TechLab PCBuilder — CI/CD y gestión de variantes

**Componente Práctico 2 · Gestión de la Configuración del Software · UNEMI**

Prototipo educativo de configurador de PC asociado al contexto de TechLab.ec. Se desarrolló con una sola base de código Django y dos variantes activadas mediante `PCBUILDER_VARIANT`:

| Función | BASIC | PREMIUM |
|---|:---:|:---:|
| Selección de CPU, placa, RAM, GPU, SSD, fuente y gabinete | Sí | Sí |
| Cálculo del precio total | Sí | Sí |
| Validación socket CPU / placa | No | Sí |
| Validación DDR y tamaño de gabinete | No | Sí |
| Estimación de potencia y validación de fuente | No | Sí |
| Exportación de cotización PDF | No | Sí |

**Diseño TechLab.ec:** la web usa los logotipos oficiales aportados por el equipo, la paleta azul/violeta/cian y el **modo oscuro de forma predeterminada**. La barra superior incluye un interruptor **Modo claro / Modo oscuro**; la preferencia se guarda en el navegador. Esta personalización es independiente de las variantes funcionales BASIC y PREMIUM.

**Actualización de una instalación anterior en Windows:** reemplaza los archivos del proyecto pero conserva tu carpeta `.venv` y, si la usas, tu base `db.sqlite3`. Se incluye también la corrección del backend de archivos estáticos en `config/settings.py` para ejecutar pruebas en modo local (`DJANGO_DEBUG=1`). Después de reemplazar, actualiza Chrome con `Ctrl+F5`.

**Avisos:** Los productos y precios son ficticios o ilustrativos. La validación se limita a reglas educativas y no sustituye la verificación física completa de hardware. La app no procesa pagos ni registra clientes.

## 1. Ejecutar en Windows (CMD)

Requisitos: **Python 3.13 o compatible con Django 5.2** y una terminal abierta en la carpeta que contiene `manage.py`.

```bat
py -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
python manage.py migrate
set PCBUILDER_VARIANT=BASIC
python manage.py runserver
```

Abrir `http://127.0.0.1:8000/`.

Para ver la variante Premium, **detener primero** el servidor con `Ctrl+C`, y ejecutar:

```bat
set PCBUILDER_VARIANT=PREMIUM
python manage.py runserver
```

Si se usa **PowerShell**, el comando equivalente es `$env:PCBUILDER_VARIANT="PREMIUM"`. En Linux/Mac: `export PCBUILDER_VARIANT=PREMIUM`.

No hace falta modificar ni duplicar archivos Django para cambiar entre las variantes.

## 2. Ejecutar las pruebas

Pruebas independientes de Django (motor de compatibilidad):

```bat
python -m unittest discover -s tests -p "test_*.py" -v
```

Comprobaciones y pruebas Django:

```bat
python manage.py check
python manage.py test -v 2
```

Comprobar las dos variantes automáticamente:

```bat
python scripts\verificar_variantes.py
```

El flujo de GitHub Actions ejecuta automáticamente ambos modos (`BASIC` y `PREMIUM`), instala dependencias, corre pruebas y genera artefactos descargables.

## 3. Árbol del proyecto

```text
TechLab_PCBuilder/
├── .github/workflows/ci.yml       # CI con pruebas de ambas variantes y ZIP
├── builder/
│   ├── catalog.py                  # Catálogo académico de piezas
│   ├── domain.py                   # Cálculo y compatibilidad (reutilizable)
│   ├── forms.py                    # Selectores Django
│   ├── views.py                    # Interfaz, exportación PDF y health
│   ├── pdf_export.py               # PDF solo para PREMIUM
│   ├── tests.py                    # Pruebas integradas Django
│   ├── templates/builder/          # HTML
│   └── static/builder/             # CSS y JavaScript
├── config/                         # Configuración y URLs Django
├── docs/                           # Guías, modelo SPL y diagramas
├── scripts/package.py              # Generar artefacto ZIP
├── scripts/verificar_variantes.py   # Comprobar BASIC y PREMIUM
├── tests/test_domain.py            # Pruebas de negocio independientes
├── product_config.py               # Feature flags BASIC y PREMIUM
├── manage.py
├── render.yaml                      # Despliegue condicionado a CI aprobada
└── requirements.txt
```

## 4. GitHub y las ramas que exige la actividad

**No son suficientes los commits de una sola persona.** Cada integrante debe hacer cambios reales, subirlos con su cuenta y participar en Pull Requests.

1. Crear un repositorio vacío, público o con permiso de lectura para el docente.
2. Subir el proyecto a `main`.
3. Crear y publicar `develop` desde `main`.
4. Cada integrante crea una rama `feature/...` **desde `develop`**.
5. Modifica su parte, hace commits con su propia cuenta y abre un Pull Request hacia `develop`.
6. Revisar los PR, solucionar conflictos y unir los cambios.
7. Abrir PR de `develop` a `main` y verificar CI antes del merge.
8. Crear dos releases reales `v1.0.0` y `v1.1.0` después de hitos diferentes.

Ejemplo inicial **solo para el dueño del repositorio** (reemplazar la URL):

```bat
git init
git branch -M main
git add .
git commit -m "chore: iniciar TechLab PCBuilder"
git remote add origin https://github.com/TU_USUARIO/techlab-pcbuilder.git
git push -u origin main
git checkout -b develop
git push -u origin develop
```

**Ejemplo de un compañero, después de clonar:**

```bat
git clone https://github.com/TU_USUARIO/techlab-pcbuilder.git
cd techlab-pcbuilder
git checkout develop
git pull origin develop
git checkout -b feature/catalogo-angel
# Editar archivos realmente, probar y luego:
git add .
git commit -m "feat: ampliar catalogo de componentes"
git push -u origin feature/catalogo-angel
```

Luego abrir el PR en la interfaz de GitHub. **No crear commits con el nombre de otra persona ni inventar evidencia de participación.** Los cambios específicos de cada integrante están en `docs/PLAN_DEL_EQUIPO.md`.

## 5. Configurar GitHub Actions

El flujo está listo en `.github/workflows/ci.yml`. Después de subir a GitHub, abrir **Actions**. Cada push a `main`, `develop` o `feature/**` y PR hacia `main` o `develop` ejecuta:

- Instalación de dependencias.
- Pruebas de negocio y Django en BASIC y PREMIUM.
- Verificación `python manage.py check`.
- Generación de archivos estáticos.
- ZIP descargable por variante en **Actions > Ejecución > Artifacts**.

Para fabricar la evidencia exigida de un fallo real seguido de una corrección, seguir `docs/EVIDENCIA_FALLO_CI.md`. No se deja una prueba rota en el código final.

## 6. Despliegue automático en Render

Usar **Render Blueprint** conectado a la rama `main` del repositorio, leyendo `render.yaml`. Alternativamente, crear un servicio web Python manualmente con:

- Build command: `pip install -r requirements.txt && python manage.py collectstatic --noinput && python manage.py migrate --noinput`
- Start command: `gunicorn config.wsgi:application --bind 0.0.0.0:$PORT`
- Health check: `/health/`
- `DJANGO_DEBUG=0`
- `DJANGO_SECRET_KEY`: valor aleatorio generado en Render (nunca en Git)
- `PCBUILDER_VARIANT=PREMIUM`
- **Auto-Deploy = After CI Checks Pass** (nunca On Commit para esta demostración)

Con el Blueprint, `autoDeployTrigger: checksPass` ya configura ese comportamiento. Cuando se envía un commit a `main`, Render espera los checks de GitHub Actions; si fallan, no lanza el nuevo despliegue.

> Importante: la versión gratuita de Render tiene condiciones y recursos cambiantes. El SQLite local del servicio puede perder datos al reiniciar o redesplegar. Este proyecto usa un catálogo en código y no conserva cotizaciones, por lo que es adecuado como demostración académica, **no como producción**.

## 7. Releases semánticos

- `v1.0.0`: primer hito funcional con selección y cálculo BASIC comprobados.
- `v1.1.0`: segundo hito posterior a PRs reales con mejoras, validación PREMIUM y exportación PDF.

En GitHub ir a **Releases > Draft a new release**; seleccionar la etiqueta que corresponda a cada hito. No crear etiquetas sin cambios verificables entre versiones.

## 8. Documentación y grabación

- `docs/PLAN_DEL_EQUIPO.md`: reparto y secuencia de ramas/commits.
- `docs/GUION_VIDEO_14_MINUTOS.md`: demostración grupal, todos comparten pantalla.
- `docs/EVIDENCIAS.md`: capturas que deben guardar para el informe PDF.
- `docs/EVIDENCIA_FALLO_CI.md`: fallo, corrección y reejecución.
- `docs/diagramas/`: modelo de características y diagrama CI/CD con fuente editable `.dot` y PNG.

La guía académica solicita repositorio, informe técnico en PDF y video de 10 a 15 minutos. Confirmen con el docente si acepta un grupo de tres, pues el documento menciona equipos de cuatro a cinco estudiantes.

## Fuentes tecnológicas

- Django 5.2 LTS: https://docs.djangoproject.com/en/5.2/
- Render y checks de CI: https://render.com/docs/deploys
- Render Blueprint: https://render.com/docs/blueprint-spec
- GitHub Actions: https://docs.github.com/en/actions

## Identidad TechLab.ec y galería de trabajos

- Cabecera con isotipo simple, sin repetir el logotipo en el panel de variante.
- Enlaces directos al Instagram público: https://www.instagram.com/techlab.ec/
- Tres fotografías aportadas por TechLab.ec, integradas como archivos estáticos locales sin filtros ni retoque generativo.
- Catálogo gráfico ampliado con variantes NVIDIA de ASUS, ROG Strix, Gigabyte y AORUS. Los precios son ejemplos académicos y **no ofertas de venta ni stock real**.
- El botón oscuro/claro funciona tanto en BASIC como en PREMIUM.

Antes de grabar el video, ejecutar `python scripts/verificar_variantes.py` y refrescar `http://127.0.0.1:8000/` con Ctrl+F5.

## Galería de vídeos TechLab.ec — V4

Las tres tarjetas de trabajos son completamente clicables, tienen un indicador de reproducción
y apuntan por defecto a los reels de TechLab.ec. Para vincular cada una con el video específico,
consulta `docs/ENLACES_VIDEOS_INSTAGRAM.md`. Las capturas PNG aportadas son de baja
resolución (335 × 597 px); se presentan sin ampliar y sin filtros generativos.

## Redes y portada de videos

La galería principal enlaza tres publicaciones específicas de Instagram aportadas por el usuario y distingue entre una portada original disponible y una portada pendiente. Ver `docs/ENLACES_VIDEOS_INSTAGRAM.md`. El área de hardware conserva fotos del usuario sin filtros generativos; una sección adicional presenta TechLab.ec.


### Sobre TechLab.ec (V6)

La seccion `Sobre TechLab.ec` incorpora la fotografia proporcionada para este proyecto
(`builder/static/builder/techlab-about-foto.png`) y la descripcion comercial elegida.
La foto se muestra sin retoques generativos, solo con recorte visual de CSS.
La seccion tiene un enlace a `https://www.instagram.com/techlab.ec/`.
Las 3 publicaciones de la galeria principal mantienen sus enlaces originales;
las miniaturas individuales siguen pendientes de los archivos originales
(`reel-1.jpg`, `reel-2.jpg`, `reel-3.jpg`, etc.).


### V7 - cierre de interfaz y favicon circular

- Favicon circular de TechLab, con esquinas transparentes, en PNG e ICO; incluye `?v=7` para renovar caché.
- Cabecera: variante BASIC/PREMIUM a la izquierda, botón de modo claro/oscuro en medio e Instagram solo con ícono a la derecha.
- Tres miniaturas de reels incorporadas, tomadas de las capturas aportadas por el usuario, en orden 1, 2 y 3. No fueron descargadas de Instagram ni reemplazadas por imágenes generadas.
- Textos de componentes centrados: Ensamblajes personalizados, Tarjetas gráficas de alta gama, Equipos de alta gama.
- Se conservan las dos variantes, cotizaciones, galería y sección Sobre TechLab.ec.
