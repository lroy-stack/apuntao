# Housing Intelligence Engine: investigación y especificación

22 de diciembre de 2026. Ámbito: Benidorm, Calpe, Alicante y València.

**Marcas de evidencia.** [V]: fuente leída en origen. [V-ext]: visto solo en un extracto de buscador. [D]: deducido o calculado. [S]: supuesto. Los cálculos se reproducen con `calculos/modelo_coordinador.py` y las fuentes están en `../registro/verificacion-fuentes.md`. Todo es sin IVA y antes del Impuesto sobre Sociedades, salvo indicación.

---

## 1. Resumen ejecutivo

**La hipótesis general no está demostrada.** Si el suelo ya se paga al máximo que permite el precio de mercado, rebajar la vivienda un 25 % deja pérdidas. Solo cuadra comprando el suelo muy por debajo de ese máximo: entre un 47 % y un 83 % menos para rebajar un 20–25 %. En Alicante, con la referencia de precio más baja, no basta ni con suelo gratis. Hay dos referencias aisladas de suelo barato en València y Benidorm que acercarían la rebaja al 13–23 %, pero son una tasación y un anuncio, no operaciones repetibles.

**El software no produce la rebaja.** Si ahorrase un 3 % de obra y un punto de comercialización, aportaría unos 3 puntos de precio. Es un supuesto sin medir. La rebaja sale sobre todo de suelo barato, menos margen, ayudas públicas o un precio máximo legal.

**La vía más defendible es la vivienda protegida (VPP) sobre suelo público, con ayuda ya concedida.**
- **Sin ayuda es frágil.** En una promoción como la de la calle Ceuta de Alicante, el margen va del −4 % al 29 % según el coste de obra, con un 15 % en el caso intermedio. La UPV, con el precio máximo anterior de 2.400 €, considera la VPP «totalmente inviable» [V]. El máximo subió después un 7 %, frente a un 17,1 % de alza de costes desde 2023.
- **Con ayuda cambia.** El Plan Estatal prevé hasta 500 €/m² útil para viviendas protegidas permanentes en venta cuando se promueven sobre suelo público en colaboración público-privada [V]. Aplicada entera, llevaría el margen a entre el 11 % y el 43 %. Falta confirmar que cubra una permuta como la de Ceuta y no se ha encontrado la convocatoria valenciana.

**Decisiones propuestas**

| Decisión | Propuesta |
|---|---|
| Promesa «20–30 % bajo mercado» | **No.** No publicarla ni construir el producto sobre ella |
| Zona piloto | **Alicante ciudad**, VPP sobre suelo público. Provisional hasta reunir diez expedientes |
| Cliente | Promotores pequeños y medianos y cooperativas que preparan ofertas a concursos de VPP |
| Primer producto | Informe de viabilidad de pago, revisado por un arquitecto. No una plataforma |
| Siguiente paso | Contrastar el motor con concursos ya resueltos y cobrar tres informes antes de programar |

---

## 2. Mercado

### Precios y demanda

| Indicador | València | Alicante | Benidorm | Calpe |
|---|---|---|---|---|
| Obra nueva, €/m² [V-ext] | 4.575 (UPV, 3T 2026) | 1.859 a 3.806 según fuente | Sin dato fiable; 5.075 estimado | Sin dato fiable; 4.670 estimado |
| Oferta general, €/m² (idealista, nov. 2026) [V-ext] | 3.500 | 2.740 | 3.845 | 3.538 |
| Población, 1-1-2025 [V-ext] | 840.792 | 366.221 | 77.221 | 27.616 |
| Renta neta media por hogar, 2024 [V, INE] | No extraída | 36.891 € | 31.128 € | 32.801 € |
| Viviendas vacías / total, 2021 [V, INE] | 36.321 / 414.988 | 15.383 / 187.658 | 8.766 / 60.479 | 4.777 / 26.156 |

- **Calpe** depende del comprador extranjero: 78 % de las compras en 2024 [V-ext]. **Benidorm** es mixto. En ambos, una rebaja sin requisitos de residencia y reventa puede acabar en segunda residencia [D].
- **València** tiene el precio de obra nueva mejor medido, con solo 189 pisos nuevos en oferta [V-ext].
- **Alicante** tiene un problema de medición. Sus fuentes de obra nueva difieren hasta el doble porque unas miden oferta, otras tasación y otras escrituras.
- **Demanda de VPP en Alicante: por contrastar.** El censo municipal tenía 870 inscritos en febrero de 2026 [V-ext]. Enfrente hay oferta en camino: más de 220 viviendas del Plan Vive en solares cedidos por el Ayuntamiento [V] y 407 VPP en Lomas de Garbinet [V-ext].
- **Esfuerzo:** una vivienda de 60 m² con garaje y trastero, a precio máximo, pide una entrada de unos 41.000 € y una cuota de 736 € al mes al 3,5 % y 30 años [D/S]. La renta media de un hogar alicantino alcanza para la cuota; el obstáculo es la entrada. También hay límites de ingresos y reservas para jóvenes.

### Qué significa «por debajo de mercado»

Hay que fijar el comparable antes de prometer nada. El precio máximo de VPP equivale a 1.975 €/m² construido (con elementos comunes) y su distancia al mercado de Alicante cambia por completo según la referencia [D]:

| Referencia | Distancia del precio VPP |
|---|---|
| Obra nueva en oferta (Brains, 3.806) | −48 % |
| Oferta general (idealista, 2.740) | −28 % |
| Obra nueva tasada (Housfy, 2.570) | −23 % |
| Escrituras, toda la vivienda (Notariado, 1.982) | 0 % |
| Obra nueva (Sociedad de Tasación, 1.859) | +6 % |

Las superficies de estas fuentes no son homogéneas, por lo que la tabla muestra dispersión, no un descuento.

### Competencia

- **Fuera de España:** TestFit, Archistar, LandTech, Finch y Autodesk Forma.
- **En España:** Nestra, Gestinmo/Prayde y OPTIMIZA ofrecen viabilidad. Syte y Orygen fueron finalistas del concurso de IA de Metrovacesa. Normatia, Licencia.ai y VisualUrb trabajan la normativa [V-ext].

No se encontraron sus precios ni pruebas independientes de precisión. **La viabilidad automática ya no es una novedad**; la posible diferencia es la especialización en concursos de VPP y un historial de aciertos publicado.

---

## 3. Viabilidad

### Vivienda libre: cálculo hacia atrás

Supuestos: obra sobre rasante de 1.451 €/m² [V-ext] (Benidorm, 15 % más [S]), sótano aparte a 700 €/m² [S], garaje y trastero vendidos en 20.000 € [S], beneficio del 18 % y comercialización del 4 %.

| Ciudad | Precio, €/m² | Suelo máximo a precio de mercado, €/m² | Recorte de suelo para −20 / −25 / −30 % |
|---|---|---|---|
| València | 4.575 | 1.241 | 49 / 61 / 73 % |
| Alicante, precio alto | 3.806 | 760 | 67 / 83 / más del 100 % |
| Alicante, precio bajo | 2.763 | 109 | Más del 100 % en los tres |
| Benidorm (precio estimado) | 5.075 | 1.335 | 50 / 62 / 75 % |
| Calpe (precio estimado) | 4.670 | 1.300 | 47 / 59 / 71 % |

El suelo de esta tabla es el máximo que el proyecto puede pagar, **no un precio observado**. Pagándolo, una rebaja del 25 % deja −8 % de margen en cualquier ciudad: es una consecuencia aritmética, no cuatro pruebas independientes. Los recortes bajan unos 5–14 puntos si el garaje se vende al precio de VPP, o si la obra de 1.451 € ya incluye el sótano, algo que la fuente no aclara.

**Contraste con suelo observado.** Hay muy pocos datos y son débiles [V-ext]:

| Ciudad | Suelo observado, €/m² | Rebaja posible con 18 % de beneficio | Beneficio con −20 % | Con −25 % |
|---|---|---|---|---|
| València (tasación municipal de 2025) | 834 | 13,5 % | 11,7 % | 6,0 % |
| Benidorm (un anuncio; precio de venta estimado) | 583 | 22,6 % | 20,5 % | 15,5 % |
| Alicante, precio alto (un promotor en prensa) | 1.200 | Ninguna | −18,4 % | −26,0 % |

La hipótesis puede cumplirse en una parcela concreta comprada muy barata. No hay prueba de que se pueda repetir ni de que esos suelos se vendan hoy a ese precio.

### De dónde puede salir la rebaja

Puntos sobre el precio, según H04 [D/S]. Los rangos recogen las cuatro ciudades y no se suman sin más:

| Palanca | Puntos | ¿Depende del software? |
|---|---|---|
| Optimización de diseño y análisis (supuesta, sin medir) | ~3 | Sí |
| Comercialización del 4 % al 1 % | 3,7 | En parte |
| Obra un 10 % más barata | 5–6 | No |
| Beneficio del 18 % al 10 % | 9,3 | No |
| Suelo un 25 % más barato | 10–12,5 | Solo ayuda a encontrarlo |
| Cooperativa sin margen de promotor | ~15 | No; el riesgo pasa al socio |
| Suelo un 50 % más barato | 19–25 | Solo ayuda a encontrarlo |

Una cooperativa con obra un 5 % más barata y comercialización mínima llega a unos 20 puntos con suelo de mercado. Es la única vía privada que se acerca, a cambio de que los compradores asuman sobrecostes y retrasos.

### VPP sobre suelo público

Caso inspirado en la calle Ceuta: 32 viviendas, de las que seis se entregan como pago del suelo. Las superficies en venta son supuestas.

| Escenario (obra sobre rasante) | Margen | Con obra +15 % | Beneficio tras financiación | TIR del proyecto, sin deuda | Margen con ayuda de 500 €/m² |
|---|---|---|---|---|---|
| Favorable: 1.131 €/m² [V] | 28,8 % | 18,3 % | 1,55 M€ | 38,5 % | 43,4 % |
| Intermedio: 1.250 €/m² [S] | 15,3 % | 2,9 % | 0,82 M€ | 20,4 % | 30,0 % |
| Adverso: 1.451 €/m² [V-ext] | −4,1 % | −19,2 % | −0,22 M€ | 1,5 % | 10,6 % |

- **El caso intermedio está al límite.** Para conservar un 15 % de margen, el contrato de obra completo, con sótano, no puede pasar de unos **3,6 M€, 113.000 € por vivienda**. El sótano es un supuesto: entre 550 y 1.000 €/m², el margen se mueve del 18,5 % al 8,9 %.
- **La columna con ayuda es condicional.** Supone el importe máximo y que la permuta sea un «negocio jurídico análogo» a los que cita el plan.
- El garaje decide: si las plazas y trasteros no se venden, el margen intermedio pasa a −11,5 %.
- Con el módulo anterior (2.400 €), el margen intermedio era del 9,5 %. Eso es compatible con que la calle Ceuta tuviera un solo licitador, pero no lo explica: Hermanos Machado reunió siete en julio de 2026 con el mismo módulo [V-ext].

### Efecto de la ayuda estatal

El RD 326/2026 tiene dos líneas útiles para venta [V]:

| Línea | Importe máximo | Condición principal |
|---|---|---|
| Suelo público, colaboración público-privada (arts. 33–38) | 500 €/m² útil en las viviendas de venta con las que se paga al adjudicatario | Protección permanente; derecho de superficie, concesión «o negocio jurídico análogo» |
| Suelo privado (arts. 50–58) | 600 €/m² útil y 55 % de la inversión | Protección permanente |

**¿Bajaría el precio en suelo privado?** Precio mínimo frente al máximo legal de 2.568 €, con ayuda completa y margen del 15 % [D/S]:

| Suelo por vivienda de 75 m² | Favorable | Intermedio | Adverso |
|---|---|---|---|
| 20.000 €, nivel de concurso público | −37 % | −22 % | −1 % |
| 36.517 €, tope legal en lectura estricta | −28 % | −14 % | +8 % |
| 44.779 €, tope legal en lectura amplia | −24 % | −10 % | +12 % |

En el caso intermedio la rebaja sería del 10–22 % y en el adverso, casi nula. No hay datos de precio de suelo privado para VPP.

**Reservas**
1. No se encontró la convocatoria valenciana; sí un convenio de 798 M€ [V-ext].
2. Los importes son máximos y la concesión no es automática.
3. El decreto valenciano limita la protección a 30 años, pero remite al plan estatal cuando la promoción se acoge a él (art. 7.4) [V].
4. El último 20 % se cobra con la obra terminada y parte de las viviendas vendidas. En la línea de suelo privado consta así [V]; ese tramo hay que financiarlo.
5. Sin un precio de venta fijado en las bases, la ayuda puede acabar en el suelo o en el margen, no en el comprador [D].

Si la calificación es permanente, el IVA es del 4 % en vez del 10 % y el comprador paga un 5,5 % menos [V]. No se aplica por defecto a la VPP con plazo.

---

## 4. Arquitectura de agentes

**Regla:** solo es agente lo que no se puede escribir como una secuencia fija. Los cálculos nunca los hace un modelo de lenguaje.

| Pieza del encargo | Qué debe ser |
|---|---|
| 01 Suelo y geoespacial | **Código.** Cruces de capas, filtros y puntuación |
| 02 Urbanismo y legal | **Flujo con LLM** para extraer parámetros. **Agente** solo para seguir remisiones entre plan, modificaciones y ordenanzas |
| 03 Arquitectura y construcción | **Código** para volumetría, programa y mediciones. **Arquitecto** para el proyecto |
| 04 Mercado y finanzas | **Código** íntegro |
| 05 Capital y auditoría | **Reglas** para las puertas de financiación. **LLM revisor** que busca fallos y no puede cambiar cifras |
| Coordinador | **Flujo fijo** con estados y puntos de aprobación |

El único agente inicial, el **investigador normativo**, recibe parcela y zona; busca en un archivo cerrado de documentos oficiales; y devuelve valor, cita literal, página y remisiones pendientes. Se detiene cuando resuelve la cadena, agota su presupuesto de pasos o encuentra una contradicción.

**Controles**
- El componente que lee documentos externos no puede escribir en la base validada, enviar mensajes ni gastar.
- Todo valor extraído nace como «sin revisar».
- Una persona aprueba tres pasos: parámetros urbanísticos, hipótesis de precio y coste, y entrega al cliente.
- Se mide la constancia: el mismo caso, repetido varias veces, debe dar el mismo resultado.

Un agente consume unas cuatro veces más que un chat y un sistema multiagente unas quince (Anthropic, junio de 2025) [V-ext]. No hay motivo para pagarlo en pasos deterministas.

---

## 5. Arquitectura de datos

### Fuentes

| Dato | Fuente | Límite |
|---|---|---|
| Parcela, edificio, superficie, año | Catastro INSPIRE | Conexión fallida desde este entorno. Revisar la licencia de redistribución |
| Altura y ocupación física | LiDAR y ortofoto autonómicos | Cobertura reciente de Alicante sin confirmar |
| Calificación | Mapa municipal de Alicante, capa PGOU87 [V] | Consulta visual; descarga sin confirmar |
| Normas de zona | Plan de 1987 y modificaciones | PDF; requiere revisión |
| Concursos de suelo | Plataforma de Contratación, EVHA y Patronato de Alicante | La plataforma no se pudo leer |
| Costes | Informe de la UPV e IVE | Excluye el sótano [V] |
| Precio de VPP | Decreto 180/2024 y resolución anual | Automatizable |
| Precio libre | Testigos propios | Sin fuente pública por vivienda |

**No se usan** titulares, domicilios ni valores catastrales: son datos protegidos [V]. Tampoco se deduce la situación personal de nadie.

### Cuatro estados distintos del suelo

| Estado | Cómo se comprueba | Automático |
|---|---|---|
| Físicamente vacío | LiDAR y ortofoto | Sí, con muestra revisada |
| Sin construcción en Catastro | Capa de edificios | Sí |
| Jurídicamente disponible | Registro, cargas y voluntad de vender | No |
| Realmente edificable | Plan, gestión pendiente y afecciones | Parcial; exige técnico |

El producto nunca debe mostrar los dos primeros como si fueran los dos últimos.

### Entidades principales

`parcela`, `parametro_urbanistico`, `documento`, `concurso`, `alternativa`, `unidad`, `supuesto`, `escenario`, `validacion` y `decision`.

Cada parámetro guarda valor, unidad, cita literal, documento, página, fecha, versión, estado de vigencia, método, confianza y validador.

| Confianza | Significado | Qué se puede mostrar |
|---|---|---|
| A | Informe municipal de la parcela | Cifra |
| B | Texto y plano coinciden, revisado por arquitecto | Cifra |
| C | Texto vigente sin revisar | Solo rango |
| D | Fuente secundaria o remisión sin resolver | Solo alerta |

### Puntuación de oportunidades

Primero, filtros excluyentes: clasificación, afecciones y condición de solar. Después, una puntuación con capacidad, margen en el escenario adverso, plazo, competencia y calidad de la evidencia. Los pesos son hipótesis hasta calibrarlos con concursos reales. **Una parcela con evidencia C o D no puede encabezar la lista.**

---

## 6. Motor financiero

### Cálculo inverso

1. Precio objetivo o máximo legal.
2. Menos margen exigido y coste comercial: coste total admisible.
3. Menos obra, sótano, indirectos y financiación: suelo máximo.
4. Si el suelo pedido lo supera, la operación es inviable y se muestra la rebaja de suelo necesaria.

```
K0         = obra × (1 + indirectos) × (1 + financiación)
Suelo máx. = [ventas × (1 − margen − comercial) + ayuda − K0] / (1 + gastos de compra)
Precio mín.= [suelo × (1 + gastos) + K0 − ayuda] / (1 − margen − comercial)
```

En VPP se añade el límite legal: el suelo no puede superar el 15 % de los precios máximos de venta [V], salvo programa o bases con otro criterio.

### Reglas obligatorias

- Rechazar mezclas de m² útiles, construidos, de techo y de parcela.
- Separar obra sobre rasante y sótano.
- Tres escenarios y una prueba conjunta: obra +15 %, 12 meses de retraso y 20 % de preventas canceladas.
- Contar las ayudas solo cuando estén **concedidas**.
- Tratar el dinero de compradores como restringido.
- Si el escenario adverso da suelo máximo negativo, exigir una decisión humana expresa.

**Resultados:** coste total y por vivienda, beneficio, margen, ROI, ROE, TIR, VAN, flujo mensual, caja máxima, punto de equilibrio y sensibilidad.

### Valoración vivienda a vivienda

- **VPP:** precio máximo × superficie útil, más garaje (hasta 25 m²) y trastero (hasta 8 m²) al 60 % del precio por metro. Una vivienda de 60 m² con ambos sale por 204.926 € como máximo, más IVA.
- **Vivienda libre:** precio de referencia ajustado por superficie, planta, vistas, terraza, orientación, estado y barrio. Después se reescala para que la suma coincida con el ingreso previsto. No hay coeficientes locales fiables: hasta tener testigos de cierre, el ajuste por orientación debe ser cero y el resto llevar intervalo.

---

## 7. Especificación de producto

### Módulo 1: viabilidad de concursos de VPP (primero)

**Usuario:** promotor o gestora de cooperativas que decide si presentarse a un concurso.

**Pregunta que responde:** «¿Me presento, con qué oferta máxima y qué tiene que ser cierto para no perder dinero?»

| Entrada | Salida |
|---|---|
| Pliego, parcela, programa y costes propios del cliente | Resumen del pliego con citas, capacidad con confianza, oferta máxima, tres escenarios, riesgos y datos pendientes |

**Criterios de aceptación**
- Cada cifra muestra fuente, fecha y marca.
- El cliente puede cambiar cualquier supuesto y ver el efecto.
- El informe declara qué falta por comprobar.
- Rótulo visible: «Estudio orientativo. No es licencia, certificado ni proyecto».
- Un arquitecto firma la revisión urbanística de la versión de pago.

### Módulo 2: búsqueda de suelo (después)
Solo si el módulo 1 se vende. Empieza por parcelas públicas y por el registro municipal de solares.

### Módulo 3: vivienda existente (motor separado)
Evalúa inmuebles **ofrecidos voluntariamente** o públicos: estado, coste de reforma por rango, cambio de uso, ayudas y precio final. No comparte cálculo con la obra nueva y no intenta averiguar qué propietarios podrían vender. No hay cifras oficiales de coste de reforma localizadas; las comerciales van de 500 a más de 900 €/m² [V-ext].

### Fuera de alcance
Marketplace, captación de inversión, firma de proyectos, renders comerciales y vivienda libre con promesa de descuento.

---

## 8. Arquitectura técnica

### Para el piloto

| Capa | Elección | Motivo |
|---|---|---|
| Datos | PostgreSQL con PostGIS | Suficiente para una ciudad |
| Cálculo | Python, GeoPandas, Shapely, Rasterio | Licencias permisivas [V] |
| Documentos | Archivo con huella digital de cada versión; Docling para PDF | Trazabilidad |
| Extracción | LLM multimodal con salida estructurada | Texto y planos |
| Revisión | QGIS y hoja de validación | El arquitecto no necesita una aplicación nueva |
| Salida | Informe en PDF y hoja de cálculo | Es lo que se vende |

### Más adelante, solo con una necesidad probada

| Tecnología | Cuándo |
|---|---|
| FastAPI y Next.js | Cuando varios clientes necesiten usarlo sin ayuda |
| Supabase | Cuando haga falta gestionar usuarios y permisos |
| pgvector y RAG | Cuando el archivo normativo no se pueda recorrer por zona y artículo |
| MCP | Cuando varios agentes compartan las mismas herramientas |
| Orquestador de agentes | Cuando exista más de un agente real |

### Diseño y 3D

- **Geometría editable:** IfcOpenShell genera modelos IFC. TestFit exporta a Revit, DXF y SketchUp; Finch genera plantas en Revit [V-ext].
- **Solo visualización:** visores web y renders de IA. No sirven para medir ni tramitar.
- El piloto necesita volumen, programa de viviendas y mediciones aproximadas, no plantas terminadas. Conviene probar una herramienta comercial antes de programar un generador.
- Ninguna herramienta encontrada demuestra plantas conformes a la normativa sin arquitecto. Reglas mínimas: iluminación, ventilación, accesibilidad y superficies de habitabilidad mandan sobre el número de viviendas.
- Licencias: IfcOpenShell y TopologicPy son LGPL. Ladybug es AGPL y puede obligar a publicar código en un servicio web; requiere consulta antes de usarla.

### Auditoría
Registro inmutable de cada dato, versión, cálculo, aprobación y cambio. Cualquier informe debe poder regenerarse con los datos de su fecha.

---

## 9. Hoja de ruta

Las fases avanzan por resultado, no por calendario.

| Fase | Trabajo | Condición para seguir | Si falla |
|---|---|---|---|
| 0. Problema | 10 entrevistas a promotores y cooperativas; ofrecer 3 informes de pago | 3 informes cobrados | Parar o cambiar de cliente |
| 1. Contraste | Reunir 10 expedientes resueltos de la Comunitat y ordenarlos por margen calculado sin mirar el resultado | En al menos el 80 % de las parejas posibles, el concurso con más margen tuvo más licitadores [S] | El motor no aporta señal; replantear |
| 2. Extracción | 40 parcelas de Alicante, 8 parámetros, resueltas por un arquitecto | ≥ 95 % de acierto en lo aceptado y ningún error de edificabilidad sin avisar [S] | Vender asistencia a arquitectos, no cálculo automático |
| 3. Informe asistido | Producir informes con código propio y revisión humana | Clientes que repiten y coste menor que el precio | Mantenerlo como consultoría |
| 4. MVP web | Autoservicio para concursos de VPP | Uso recurrente | No ampliar |

El umbral de la fase 2 se propuso para 40 parcelas en cuatro ciudades; aquí se concentra en Alicante. Diez concursos son pocos para una conclusión estadística: la fase 1 descarta un motor inútil, no certifica uno bueno.

**Presupuesto: sin cerrar.** No hay base para dar un coste total. Las fases 0 y 1 no necesitan programar una plataforma ni comprar datos. La fase 2 exige el presupuesto de un arquitecto para 40 parcelas: conviene pedirlo antes de empezar y fijar entonces un tope de gasto. En la fase 0, probar varios precios de informe con clientes distintos y anotar horas reales por informe; sin esas dos cifras no se puede saber si el negocio gana dinero.

---

## 10. Proyecto piloto

### Zona elegida: Alicante ciudad, VPP sobre suelo público

| Criterio | Alicante | València | Benidorm | Calpe |
|---|---|---|---|---|
| Concursos con precio de suelo publicado | **Varios** | Algunos, con permuta discutida | No localizados | No localizados |
| Plan consultable | Mapa con capa del plan | **Datos abiertos** | PDF | Geoportal |
| Precio de vivienda libre fiable | No | **Sí** | No | No |
| Demanda residencial local | Por contrastar | Por contrastar | Mixta | Baja |

El punto débil de Alicante, su precio libre, importa menos en VPP porque el precio es legal. **Para vivienda libre, la elección sería València**, como proponía el informe de mercado H04.

**La elección es provisional.** Solo se ha leído un expediente resuelto en la ciudad, Ceuta. Antes de confirmarla hay que comprobar que se pueden reunir diez en Alicante, su provincia y el resto de la Comunitat.

### Operaciones públicas para contrastar

| Operación | Valor del suelo | Viviendas | € por vivienda | Situación |
|---|---|---|---|---|
| Alicante, calle Ceuta 5 [V] | 562.282 € | 32 | 17.571 | Adjudicada; un licitador |
| Gandia, Montdúver 58 [V-ext] | 1.650.382 € | 70 | 23.577 | Adjudicada |
| Sant Joan, tres parcelas [V-ext] | 3,1 M€ | 126 | 24.603 | Adjudicada |
| San Vicente, cuatro parcelas [V-ext] | 1.622.761 € | ~80 | ~20.285 | En licitación |
| Alicante, Rabasa, dos parcelas [V-ext] | 642.994 € | más de 30 | menos de 21.433 | En licitación |

### Caso en vivo: Rabasa

Dos parcelas de la EVHA, publicadas el 16 de diciembre: R-12 en Vasco de Gama (1.916,94 m²) y R-14 en Teulada (2.127 m²). Las ofertas de Alicante se admiten hasta el **5 de marzo**; por la fecha de publicación, de 2027 [V-ext/D]. Falta leer el pliego: no se conoce la edificabilidad ni el programa exacto.

**Uso propuesto:** hacer el informe completo y guardarlo con fecha **antes** de conocer el resultado. Es una prueba honesta y no exige presentar oferta.

### Qué debe entregar el piloto
Capacidad con confianza A o B, programa de viviendas, coste con dos referencias de constructora, oferta máxima en tres escenarios, plan de financiación y comparación posterior con las ofertas reales.

---

## 11. Modelo de negocio

| | A. SaaS | B. Promoción gestionada | C. Marketplace | Híbrido por fases |
|---|---|---|---|---|
| Cliente | Promotor pyme, fondo | Dueño de suelo, inversor | Todos | Promotor pyme, cooperativa |
| Problema | Ahorrar tiempo | Convertir suelo en vivienda | Encontrar contraparte | Decidir y financiar una oferta |
| Ingresos | Suscripción | Honorarios y margen | Comisión | Informe; después suscripción |
| Coste | Datos y soporte | Capital y equipo | Captar dos lados | Técnico y arquitecto |
| Escala | Alta | Baja | Media | Media |
| Riesgo legal | Medio: error en los datos | Alto: promotor, LOE | Alto: inversión regulada | Medio |
| Ventaja sostenible | Débil con datos públicos | Ejecución y capital | Red | Historial de aciertos y costes reales |

**Recomendación: híbrido por fases.** Primero informes de pago; después software para clientes recurrentes; por último, y solo con un socio autorizado, conexión con financiación. El modelo B queda descartado al inicio: exige capital y asume el riesgo que el estudio muestra como más frágil.

- **Precio:** no hay dato español. Como referencia lejana, TestFit va de 100 USD al mes a unos 8.000 USD al año [V-ext]. El precio debe salir de las entrevistas.
- **Tamaño:** el nicho puede ser pequeño. Las 49.200 empresas inscritas como promotoras incluyen muchas sin actividad comparable [V-ext].
- **Ventaja defendible:** la base de concursos con oferta, coste y resultado reales. El acceso a Catastro o a un LLM no lo es.
- **Conflicto de interés:** no se debe asesorar a dos competidores en el mismo concurso ni cobrar por recomendar que se presenten.

---

## 12. Registro de riesgos

Probabilidad e impacto son juicios razonados, no frecuencias.

| Riesgo | Prob. | Impacto | Mitigación |
|---|---|---|---|
| Sobrecoste de obra: +15 % deja el margen intermedio en 3 % | Alta | Muy alto | Precio cerrado y dos ofertas antes de licitar |
| Ayuda no convocada, tardía o no aplicable a la permuta | Alta | Muy alto | No contarla hasta que esté concedida |
| Garajes sin vender | Media | Muy alto | Estudiar demanda de plazas; pedir reducción |
| Constructora ausente o insolvente | Media-alta | Muy alto | Constructora desde el diseño; aval y sustitución |
| Retraso de licencia | Alta | Alto | Holgura de 12 meses; no fiarse del plazo legal |
| Error urbanístico | Media | Muy alto | Confianza B como mínimo, arquitecto y seguro |
| Ley 6/2026 recién aprobada, sin reglamento | Alta | Medio-alto | Versionar cada norma; vigilar exclusiones municipales |
| Banco no financia | Media | Muy alto | Diseñar para cumplir preventas y capital |
| Compradores sin ahorro para la entrada | Media | Alto | Comprobar solvencia antes de comprar suelo |
| Adjudicación irregular de viviendas, como en Les Naus | Media | Muy alto | Sorteo o baremo auditable por terceros |
| Nadie paga el informe | Media-alta | Muy alto para el negocio | Vender antes de programar |
| Competidores ya instalados | Alta | Alto | Especialización y aciertos publicados |
| Reventa especulativa | Alta en venta libre | Alto | Precio tasado e inscripción registral |

### Cuándo está «completamente financiada» una promoción

> Capital desembolsado + préstamo firmado + ayudas concedidas y cobrables a tiempo + anticipos garantizados ≥ suelo + obra + indirectos + impuestos + intereses + contingencia

Además debe superar la prueba conjunta. Ocho puertas, en orden:
1. Suelo bajo control, con condición de licencia y financiación.
2. Informe urbanístico municipal o firmado.
3. Compradores con requisitos y solvencia comprobados, sin cobrar anticipos.
4. Licencia y calificación provisional de VPP.
5. Aval o seguro individual y cuenta separada: obligatorios desde la licencia, también en cooperativas [V].
6. Preventas suficientes.
7. Contrato de obra a precio cerrado, con aval.
8. Firma simultánea de suelo, capital, préstamo y obra.

En el caso intermedio sin ayuda, el préstamo rondaría 2,96 M€ con financiación del 65 % del coste [S]. La Autoridad Bancaria Europea fija dos referencias [V/D]:
- **Preventas:** contratos por el 50 % del préstamo, con un depósito del 10 % que el comprador pierda si se retira. Serían siete u ocho de las 26 viviendas.
- **Capital:** 25 % del valor terminado, unos 1,49 M€. El caso necesitaría 1,59 M€. Una subvención solo computa si ya está invertida o apartada.

Estas referencias determinan cuánto capital consume el préstamo al banco; **no obligan a concederlo** y el banco puede exigir más.

Con obra +15 % y 12 meses de retraso, el margen queda en torno al 1 %, sin contar todavía cancelaciones de preventas. **Este caso no pasaría el filtro sin una obra más barata, más capital o una ayuda concedida.**

---

## 13. Decisión: seguir o no

| Propuesta | Decisión | Motivo |
|---|---|---|
| Vivienda libre un 20–30 % más barata con suelo a mercado | **No como modelo general** | Exige suelo muy por debajo de su valor; sin prueba de que sea repetible |
| Plataforma nacional completa | **No ahora** | Sin cliente probado ni precisión medida |
| Promotora propia | **No ahora** | Margen frágil y mucho capital |
| Cooperativa en suelo de mercado | **Condicionado** | Puede acercarse al 20 %, pero traslada el riesgo al socio |
| VPP en suelo público con ayuda | **Condicionado** | Soporta incluso la obra cara si la ayuda máxima se concede y cubre la permuta |
| VPP en suelo público sin ayuda | **Solo con precio de obra cerrado** | Margen del −4 % al 29 % según la obra |
| Informe de viabilidad de VPP en Alicante | **Sí, como prueba** | Se puede validar sin plataforma y con concursos reales |

### Respuesta al criterio final

| Pregunta | Respuesta hoy |
|---|---|
| ¿Dónde podemos construir? | Hay parcelas públicas de VPP en licitación en Alicante y San Vicente. No se ha verificado ninguna parcela privada |
| ¿Qué y cuántas viviendas? | Rabasa: más de 30 VPP según la prensa. El número exacto exige pliego y arquitecto |
| ¿Cuánto cuesta? | Obra de 1.131 a 1.451 €/m² sobre rasante, más un sótano sin coste contrastado |
| ¿Qué paga el comprador? | VPP: hasta 2.568 €/m² útil más IVA; unos 205.000 € por 60 m² con garaje y trastero |
| ¿Cuánto por debajo de mercado? | **No demostrable en Alicante** hasta fijar un comparable. En suelo privado con ayuda completa, un 10–22 % bajo el máximo legal en el caso intermedio |
| ¿Quién financia? | Banco, capital propio y ayuda pública. Ninguno está comprometido |
| ¿Qué demanda hay? | 870 inscritos en el censo municipal, frente a cientos de VPP en camino; falta comprobar su solvencia |
| ¿Cuándo está garantizada? | Al superar las ocho puertas. Hoy, ninguna operación estudiada |

### Señales para abandonar
- Ningún cliente paga en la fase 0.
- El motor no distingue concursos en la fase 1.
- Dos constructoras sitúan el contrato de una promoción como Ceuta por encima de unos 113.000 € por vivienda, sótano incluido, y no hay ayuda.

### Lo que falta y quién puede resolverlo

| Pendiente | Quién |
|---|---|
| Pliego de Rabasa | Descarga desde la Plataforma de Contratación, que aquí no abre |
| Coste de sótano y obra | Dos constructoras |
| ¿Cubre el art. 38.4 del RD 326/2026 una permuta de suelo público? ¿Cuándo se convoca? | Conselleria de Vivienda |
| Plan de 1987 aplicado a las parcelas | Arquitecto local |
| Preventas y capital exigidos | Dos bancos |
| Disposición a pagar | Tus entrevistas |

Antes de actuar, abogado y arquitecto deben confirmar la lectura de la Ley 6/2026, que entra en vigor a mediados de enero de 2027. Este documento no es asesoramiento jurídico, urbanístico ni financiero.
