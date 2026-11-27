# Cómo obtener una prueba fallida y corregida de forma auténtica

**Objetivo:** demostrar la capacidad de detectar y solucionar errores sin comprometer `main`.

1. Desde `develop`, crear `feature/demo-fallo-ci`.
2. Abrir `tests/test_domain.py` y localizar `test_basic_valid_build_and_total`.
3. Cambiar **temporalmente** `self.assertEqual(result["total"], 795)` por `self.assertEqual(result["total"], 999)`.
4. Guardar, hacer commit `test: provocar fallo controlado en total` y `git push -u origin feature/demo-fallo-ci`.
5. Abrir **GitHub > Actions**. La ejecución de esa rama debe quedar en rojo. Tomar captura del resumen y del log con `AssertionError: 795 != 999` (puede variar el formato).
6. Restaurar la aserción correcta `795`; crear commit `fix: corregir expectativa de precio total`; subir otra vez la misma rama.
7. En Actions, esperar a que ambas variantes queden en verde. Tomar captura del resultado y guardar enlace a cada ejecución.
8. **No fusionar el estado fallido**. Si se abre un PR, comprobar que el último commit sea el corregido y que las pruebas estén verdes. El historial conservará ambas ejecuciones.
9. En el informe describir la razón del fallo: prueba con valor esperado incorrecto, detectado mediante GitHub Actions; y cómo se corrigió. Si el docente prefiere un fallo real de implementación, se puede cambiar una suma de precios temporalmente, pero siempre en rama aislada.

**Nota:** estos pasos son instrucciones, no evidencias ejecutadas; las capturas y URLs deberán obtenerse en GitHub cuando lo hagan.
