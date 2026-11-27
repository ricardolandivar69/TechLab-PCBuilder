# Guion de demostración - 14 minutos (video grupal)

**Este guion es una propuesta.** Sustituir indicaciones entre corchetes por resultados reales de sus cuentas; no afirmar que existen PR, releases ni deploy si todavía no se crearon. Usar Google Meet, OBS u otro grabador y cambiar quién comparte pantalla cuando corresponda.

**Regla de la guía:** duración total 10 a 15 min; deben intervenir **todos** y compartir pantalla para explicar procedimientos **prácticos**. Evitar que alguien lea teoría frente a diapositivas.

| Minuto | Quién | Pantalla real y demostración |
|---|---|---|
| 00:00-01:00 | Ricardo | Presentación UNEMI, integrantes, problema de cliente TechLab y objetivo; abrir TechLab PCBuilder |
| 01:00-03:00 | Ángel | GitHub: ramas `main`, `develop`, `feature/catalogo-angel`; mostrar su commit, PR y cambio en catálogo |
| 03:00-06:00 | Ricardo | GitHub Actions: abrir `ci.yml`, señalar instalación, tests BASIC/PREMIUM y artefacto ZIP descargable |
| 06:00-08:00 | Ángel | Mostrar ejecución fallida con error verdadero en logs, el commit correctivo y una ejecución posterior exitosa |
| 08:00-10:00 | Ricardo | Render: `render.yaml` o configuración After CI Checks Pass, historial de deploy y URL pública `/health/` |
| 10:00-13:00 | Carlos | Cambiar `PCBUILDER_VARIANT`, mostrar BASIC sin validación y PREMIUM con incompatibilidad; corregir componentes, exportar PDF; mostrar su código/PR |
| 13:00-14:00 | Todos | Cierre: Ricardo (CI/CD), Ángel (pruebas), Carlos (variabilidad), enlace a GitHub y releases visibles |

## Texto orientativo para que suene natural

**Ricardo, inicio (00:00-01:00):**

> Buenos días. Somos el equipo formado por Ricardo Landivar Garcia, Ángel Punina y Carlos Llivisupa. Nuestro proyecto se llama TechLab PCBuilder y consiste en una web para configurar computadoras. Lo elegimos porque permite mostrar cómo un solo producto puede ofrecer una versión Básica y otra Premium sin duplicar el código. Durante esta demostración veremos repositorio, pruebas automáticas, despliegue y variantes.

**Ángel, repositorio (01:00-03:00):**

> En GitHub organizamos el trabajo con `main` para los cambios estables, `develop` para integrar avances y ramas para cada funcionalidad. Aquí se puede ver mi rama, el commit donde [explicar el cambio real] y el Pull Request. Al integrarlo, las pruebas se ejecutan antes de aceptar el cambio.

**Ricardo, integración continua (03:00-06:00):**

> Este es el workflow `ci.yml`. Cada vez que enviamos cambios a las ramas configuradas, GitHub Actions descarga el proyecto, instala las dependencias y ejecuta la validación en las variantes BASIC y PREMIUM. También genera un ZIP descargable como artefacto. Aquí se ve una ejecución real y los resultados de las pruebas.

**Ángel, prueba fallida y corrección (06:00-08:00):**

> La guía también nos pide mostrar qué ocurre cuando falla una prueba. Para eso hicimos un fallo controlado en una rama de demostración. En el registro se ve claramente qué aserción falló. Después corregimos el problema y repetimos el workflow; aquí está la ejecución exitosa. No integramos el error al producto principal.

**Ricardo, despliegue (08:00-10:00):**

> En Render configuramos que los cambios de `main` se desplieguen solo después de que GitHub Actions termine correctamente. Si alguna comprobación falla, Render no debe iniciar ese despliegue. Aquí vemos el historial de [nombre real del servicio] y abrimos la aplicación desde la URL pública.

**Carlos, variantes (10:00-13:00):**

> Las dos variantes utilizan el mismo Django y el mismo catálogo. La diferencia se decide con `PCBUILDER_VARIANT`. En BASIC seleccionamos componentes y obtenemos el total. En PREMIUM se habilitan las reglas. Ahora elegiré una CPU AM5 con una placa AM4 para mostrar la advertencia. Al usar piezas compatibles, la advertencia desaparece y se permite descargar la cotización PDF. Este es el archivo que modificamos en mi rama [mostrar aporte real].

**Cierre (13:00-14:00):**

> Ricardo: automatizamos las verificaciones y el despliegue.
>
> Ángel: incorporamos pruebas y aprendimos a corregir fallas a partir de logs.
>
> Carlos: demostramos que una base común soporta productos con funcionalidades distintas.

**Consejos para que se vea bien:** grabar en 1080p si es posible; en VS Code aumentar zoom; cerrar notificaciones; verificar que repositorio y Render se puedan abrir con la cuenta que graba; mostrar URLs verificables; probar micrófonos; no grabar contraseñas, tokens ni secretos.
