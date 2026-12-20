# Paso 0 · Medir la oferta publicada de vajilla descatalogada (4 semanas, sin cuenta ni contacto)

## 1. Qué se mide
- **P**: precio por unidad de venta (pieza o lote) de piezas sueltas de motivos descatalogados.
- **Flujo**: anuncios nuevos por referencia y semana.
- **Rotación**: proporción de anuncios que desaparecen en 30 días. Es un proxy de venta, con sesgo, porque un anuncio también desaparece si se retira.

## 2. Reglas (límites del estudio)
- Solo webs públicas, **sin iniciar sesión** ni crear cuentas: Wallapop web y Todocoleccion; eBay solo si se ve sin cuenta.
- **No se registra ningún dato del vendedor**: ni nombre, ni usuario, ni ubicación exacta. Solo la referencia, el precio, la fecha de alta aproximada, la fecha en que se ve por última vez y la URL del anuncio. Las URL se borran al terminar el paso.
- Sin contactar con nadie y sin herramientas automáticas: búsqueda a mano.

## 3. Procedimiento
1. **Semana 0 (2–3 h).** Buscar «Cartuja Pickman» en las dos plataformas. Elegir **15–20 referencias** (motivo + tipo de pieza, por ejemplo «motivo X · plato hondo») entre las que más aparecen, mezclando motivos que la fábrica sigue haciendo y otros que ya no. Si el motivo se sigue fabricando, anotarlo en la columna `fabricado_hoy`: sirve de grupo de control, porque el fabricante compite.
2. **Semanas 1 a 4 (unas 4–6 h/semana).** Dos veces por semana, buscar cada referencia y anotar los anuncios nuevos en `registro-paso0.csv`. Para los anuncios ya registrados, actualizar `ultima_vez_visto`.
3. **Al final**, pasarme el CSV.

## 4. Umbrales para pasar al paso 1 [S, fijados antes de medir]
Se pasa al paso 1 si se cumplen **los tres**:
- precio mediano por unidad de venta **≥ 40 €** en los motivos no fabricados hoy;
- **≥ 1 anuncio nuevo por referencia y mes** de media (hay oferta que comprar);
- **≥ 30 %** de los anuncios desaparecen antes de 30 días (hay demanda que compra).

Si falla el precio pero se cumplen los otros dos, se estudia vender por lotes o servicios completos antes de abandonar. Si fallan dos o más, se abandona el nicho y se pasa a D6.
