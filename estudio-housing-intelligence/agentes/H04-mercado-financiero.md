# H04 · Mercado, estructura de costes, aritmética del −20/−30 % y motor financiero

Fecha: 2026-12-22. **Límite general:** la red bloqueó todas las fuentes (INE, MIVAU, BOE, Registradores, idealista, prensa). **No hay ningún [V]**: los datos externos son [V-ext], vistos solo en extractos o resúmenes del buscador. Antes de decidir una inversión hay que abrir los originales.
Cálculos: `/home/user/apuntao/estudio-housing-intelligence/informe/calculos/h04_calculo_inverso.py`; salida en `h04_salida.txt`, misma carpeta.
Unidad: €/m² construido con elementos comunes (ccc), sin IVA. Marcas: [V-ext], [D] deducido, [S] supuesto.

## 1. Resumen

1. La hipótesis general **no se sostiene comprando suelo a precio de mercado**. En el caso base, vender un 25 % más barato con suelo de mercado deja el beneficio en torno al 1 % de las ventas [D].
2. En el caso base, el −20 % exige pagar el suelo un 40–52 % por debajo de lo que otro promotor podría pagar; el −25 %, un 50–65 %; el −30 %, un 60–78 % [D].
3. El software solo aporta unos 3 puntos si ahorra un 3 % de obra y 1 punto de comercialización [D sobre S].
4. La única vía al −20 % con suelo de mercado es una cooperativa sin margen promotor, con obra un 5 % más barata y comercialización mínima. El riesgo pasa a los socios.
5. **Valencia:** posible con suelo de 690–830 €/m² de techo o menos, público o anterior a la subida. **Alicante:** la más frágil; depende de qué precio de obra nueva sea real (2.763 o 3.806 €/m²).
6. **Benidorm y Calpe:** hay margen aritmético, pero los precios de partida son estimaciones y la demanda es en gran parte extranjera. Un −25 % seguiría costando más de 9 años de renta local [D].
7. La VPP ya queda un 48–61 % por debajo de la obra nueva. No cierra con el coste base ni con suelo gratis y margen del 18 %; sí con obra a 1.131 €/m² o en cooperativa con suelo casi cedido.
8. Vender un 25 % bajo la obra nueva en Valencia (3.431 €/m²) equivale al precio anunciado general (3.500 €/m²). «Comparable» debe definirse antes de prometer nada.
9. Aunque se consiga suelo barato, nada obliga al promotor a trasladarlo al comprador. Hace falta un límite jurídico de precio.

## 2. Sección 1 · Mercado

### 2.1 Comparativa de las cuatro ciudades [V-ext salvo marca]

| Indicador | Valencia | Alicante | Benidorm | Calpe |
|---|---|---|---|---|
| Oferta idealista, nov. 2026 | 3.500 | 2.740 | 3.845 | 3.538 |
| Valor tasado MIVAU, 2T 2026 | No encontrado | 2.279,2 | 3.216,5 | 3.268,5 (133 tasaciones) |
| Tinsa, nueva y usada | 2.650 (1T 2026) | 2.069 (2T 2026) | 2.849 (2T 2026) | No encontrado |
| Notariado, 12 meses | 2.654 | 1.982–1.992 | No encontrado | No encontrado |
| **Obra nueva** | 4.575 (UPV, 3T 2026); 4.168 (prensa, 1T 2026) | 3.806 (Brains, oferta, 3T 2026); 2.763 (Notariado, ámbito por confirmar); 1.859 (ST, prensa ene. 2026) | 7.091 (BarrioRadar, CP 03502, 78 operaciones) | 3.500–4.000 (anuncio de suelo) |
| Población, 1-1-2025 | 840.792 | 366.221 | 77.221 | 27.616 |
| Comprador extranjero | No encontrado (municipio) | Provincia: 46,46 % (Registradores, 3T 2026); 51,52 % (Notariado, 12 meses a abr. 2026) | 43 % (2024, definición dudosa) | 78 %: 909 de 1.161 compras (2024) |
| Alquiler, €/m² y mes (idealista) | 14,3 (jun. 2026) | 12,6 o 13,6 (jun. 2026; ámbito ambiguo) | 14,3 (sin fecha) | 11,6 (sin fecha) |
| Renta neta por persona (Atlas INE) | 16.944 (2024) | 14.361 (2024) | 12.962 (2024) | 11.768 (2023) |
| Años de renta, nueva de 80 m² [D] | 8,6 | 8,5 | 12,5 | 12,7 |
| Ídem con −25 % [D] | 6,5 | 6,4 | 9,4 | 9,5 |

Años de renta = 80 × precio base de §4 ÷ (renta por persona × 2,5 personas [S]). El tamaño real del hogar no se encontró.

**Las fuentes no son intercambiables.** El portal mide lo que se pide; el MIVAU y Tinsa, tasaciones; el Notariado, lo escriturado; la UPV, obra nueva en oferta por m² ccc. En Alicante, la obra nueva va de 1.859 a 3.806 €/m²: esa dispersión basta para invertir la conclusión.

### 2.2 Actividad, precios y esfuerzo

- **Compraventas:** provincia de Alicante, 12.111 en el 3T 2026 (−1,5 % trimestral) y 25.085 en el primer semestre (−7,6 %). Precio registral provincial, 2.403 €/m² [V-ext]. Por municipio solo se halló Calpe.
- **IPV (INE), 3T 2026, España:** +11,9 % anual; vivienda nueva, +10,4 % [V-ext]. La cifra autonómica no se encontró.
- **Obra nueva en Valencia:** +23,5 % anual y solo 189 pisos nuevos en oferta [V-ext].
- **Visados:** provincia de Alicante, 9.659 viviendas hasta nov. de 2025 (+38 %). Provincia de Valencia, 2.408 en el 1T 2025 frente a 723 un año antes [V-ext].
- **Esfuerzo:** Alicante capital, 28 % de la renta para comprar (idealista, 3T 2026) y 38 % para alquilar (2T 2026). Tinsa da un 46 % en la costa de Alicante. En España, 36,9 % (Tinsa, 3T 2026). Los métodos difieren [V-ext].

### 2.3 Demanda local frente a vacacional y extranjera

- **Calpe** es un mercado de comprador extranjero (78 %). La demanda local no fija el precio.
- **Benidorm** es mixto: el 43 % procede de un extracto ambiguo. La cuota de compradores españoles de segunda residencia no se encontró.
- **Consecuencia [D]:** un descuento sin requisitos de residencia, renta y reventa puede acabar en manos de compradores vacacionales o inversores.
- **Valencia y Alicante** tienen una base residencial mucho mayor y son mejores para probar vivienda asequible.

## 3. Sección 2 · Estructura de costes

### 3.1 Partidas

| Partida | Evidencia | Valor base del modelo |
|---|---|---|
| Suelo | «Hasta el 45 %» del precio (CNMC, 2026); «cerca del 30 %» en algunas zonas metropolitanas (promotores, 2026) [V-ext] | Residual: 24–31 % [D] |
| Contrata | 1.105 €/m² (UVE, 2025); 1.131 (IVE vía UPV, 2026); 1.323 (Sociedad de Tasación, sept. 2025); 1.451 (Grupo ST, 2T 2026, fuente secundaria); 1.500–1.700 (atribuido a la UPV, no confirmado en una segunda búsqueda) [V-ext] | 1.451; Benidorm × 1,15 por altura [S] |
| PEM | Contrata ÷ 1,19 (13 % gastos generales + 6 % beneficio industrial) [V-ext, H03] | 1.219 [D] |
| ICIO | 4 % en Benidorm (ordenanza n.º 5), Alicante y Valencia (3 % antes de 2025) [V-ext]. **Calpe: no encontrado** | 4 % del PEM; Calpe [S] |
| Honorarios y gestión | Sin fuente sólida | 8 % de contrata [S] |
| Tasas; seguros y control técnico | Sin fuente | 1 %; 1,5 % [S] |
| Imprevistos | Sin fuente | 3 % [S] |
| Financiación | Euríbor sept. 2026: 3,247 % [V-ext]. Diferencial, comisiones y LTC no encontrados | 6 % total; 80 % financiado; saldo medio del 50 %; 24 meses [S] |
| Comercialización | Sin fuente sólida | 4 % de ventas [S] |
| Margen promotor | 17,9 % de ventas y construcción > 47 % (UVE, datos de 2024) [V-ext]. Neinor: margen bruto del 27 % en 2025 [V-ext] | 18 % de ventas antes de Sociedades |

**Orden ECO/805/2003:** márgenes mínimos del 18 % en primera residencia y del 24 % en segunda [V-ext]. Según el extracto, el margen se fija teniendo en cuenta los gastos financieros y de comercialización habituales. Es una regla de tasación, no un beneficio obligatorio. El caso base (18 % + 4 % de comercialización + ~2 % de financiación de obra) suma cerca del 24 %. El optimista (12 %) queda por debajo del mínimo de primera residencia si no se cuenta el coste financiero del suelo.

### 3.2 Impuestos

| Impuesto | Tipo | Quién lo soporta |
|---|---|---|
| IVA, vivienda nueva | 10 %; 4 % en VPO de régimen especial o promoción pública y, desde el 1-12-2026, en vivienda protegida con calificación permanente vendida por el promotor (RDL 29/2026) [V-ext] | Comprador |
| AJD (C. Valenciana) | 1,4 % general desde el 1-6-2026; 0,1 % en vivienda habitual [V-ext] | Promotor (suelo, obra nueva, división horizontal) y comprador |
| ITP (C. Valenciana) | 9 % desde el 1-6-2026; 11 % por encima de 1 M€ [V-ext; una fuente da el 30-6] | Comprador de usada |
| Plusvalía municipal | Valencia, 29,7 % [V-ext]; demás, no encontrado | Vendedor del suelo y, al vender, promotor. **No modelada** |
| IBI urbano | Benidorm, 0,82 % [V-ext]; demás, no encontrado | Titular. **No modelado** |
| Sociedades | 25 % general; 23 % en 2026 si se facturan menos de 10 M€ [V-ext] | Promotor; el modelo es antes de este impuesto |

Ejemplo, 80 m² en Valencia [D]: nueva a mercado, 402.966 € con impuestos; nueva a −25 %, 302.224 €; usada a 3.500 €/m², 305.200 €. **La nueva con −25 % cuesta lo mismo que la usada anunciada.** Aporta calidad y eficiencia, no un precio de entrada menor.

## 4. Sección 3 · La aritmética del −20/−30 %

### 4.1 Fórmulas

- Coste sin suelo: `K0 = C × (1 + s) × (1 + f)`.
- **Suelo máximo:** `L = [P × (1 − m − k) − K0] ÷ (1 + a)`.
- **Precio mínimo:** `Pmin = [L × (1 + a) + K0] ÷ (1 − m − k)`.
- Rebaja de suelo para un descuento d: `1 − L(P × (1 − d)) ÷ L(P)`.

P = precio; C = contrata; s = gastos sobre contrata; f = financiación de obra; a = gastos y coste del capital del suelo; m = beneficio; k = comercialización.

| Escenario | C | s | f | a | m | k | K0 |
|---|---|---|---|---|---|---|---|
| Pesimista | 1.700 | 23,7 % | 7,0 % | 31,8 % | 20 % | 5 % | 2.249 |
| Base | 1.451 | 19,7 % | 4,8 % | 24,8 % | 18 % | 4 % | 1.820 |
| Optimista | 1.131 | 17,7 % | 3,3 % | 19,6 % | 12 % | 3 % | 1.375 |

Simplificación [S]: 1 m² vendible = 1 m² de techo, con garaje incluido en precio y coste.

Precios de partida:
- **Valencia:** 4.168 / 4.575 / 4.804 (base +5 % [S]).
- **Alicante:** 2.763 / 3.806 / 3.935 (máximo Brains, 2T 2025).
- **Benidorm:** 3.845 / 5.075 / 7.091.
- **Calpe:** 3.750 / 4.670 / 4.904.
- Los valores base de Benidorm y Calpe son **[D/S]**: precio de idealista × 1,32, la prima de obra nueva observada en Alicante. Son los más débiles del estudio.

### 4.2 Tabla del cálculo hacia atrás [D]

| Ciudad | Escenario | Precio | Coste sin suelo | Suelo máx. a mercado (% precio) | Suelo máx. −20 % | −25 % | −30 % | Rebaja de suelo (−20 / −25 / −30 %) | Descuento con suelo a 0 € |
|---|---|---|---|---|---|---|---|---|---|
| Valencia | Pesimista | 4.168 | 2.249 | 665 (16 %) | 191 | 72 | −46 | 71 / 89 / >100 % | 28 % |
| | **Base** | 4.575 | 1.820 | 1.401 (31 %) | 829 | 686 | 544 | **41 / 51 / 61 %** | 49 % |
| | Optimista | 4.804 | 1.375 | 2.264 (47 %) | 1.581 | 1.410 | 1.240 | 30 / 38 / 45 % | 66 % |
| Alicante | Pesimista | 2.763 | 2.249 | −134 | −449 | −527 | −606 | Inviable ya a mercado | −9 % |
| | **Base** | 3.806 | 1.820 | 921 (24 %) | 445 | 326 | 207 | **52 / 65 / 78 %** | 39 % |
| | Optimista | 3.935 | 1.375 | 1.646 (42 %) | 1.087 | 947 | 808 | 34 / 42 / 51 % | 59 % |
| Benidorm | Pesimista | 3.845 | 2.587 | 225 (6 %) | −212 | −322 | −431 | >100 % | 10 % |
| | **Base** | 5.075 | 2.093 | 1.495 (29 %) | 861 | 702 | 544 | **42 / 53 / 64 %** | 47 % |
| | Optimista | 7.091 | 1.581 | 3.716 (52 %) | 2.709 | 2.457 | 2.205 | 27 / 34 / 41 % | 74 % |
| Calpe | Pesimista | 3.750 | 2.249 | 427 (11 %) | 0 | −106 | −213 | 100 / >100 / >100 % | 20 % |
| | **Base** | 4.670 | 1.820 | 1.461 (31 %) | 877 | 731 | 585 | **40 / 50 / 60 %** | 50 % |
| | Optimista | 4.904 | 1.375 | 2.335 (48 %) | 1.638 | 1.464 | 1.289 | 30 / 37 / 45 % | 67 % |

Un suelo negativo significa que haría falta subvención. «Suelo máximo a mercado» es lo que podría pagar un competidor que venda sin descuento; **no es una transacción observada**.

### 4.3 Contraste con precios de suelo

| Ciudad | Referencia (€/m² de techo) | Precio mínimo resultante [D] | Lectura |
|---|---|---|---|
| Valencia | 821–834, tasaciones municipales de 2025; 1.070, anuncio [V-ext] | 3.667 con 834 (−20 %) | El −20 % sería posible **si ese suelo se vendiera hoy a ese valor**. Es dudoso: la obra nueva ha subido un 23,5 % en un año |
| Alicante | 1.200, un promotor en prensa, «urbanizable», base dudosa [V-ext]; 500 en 2020 | 4.253 (+12 %) | A 1.200 €/m² de techo no cierra ni a precio de mercado |
| Benidorm | 583: anuncio de 554.000 € para 950 m² edificables [D sobre V-ext] | 3.616 (−29 %) | Un único anuncio, sin comprobar cargas ni aptitud. No generalizable |
| Calpe | No encontrado | — | Sin conclusión |

El suelo urbano de la estadística oficial (371 €/m² en la provincia de Alicante, 2T 2026) se mide por m² de **parcela**, no de techo. No debe usarse en estas fórmulas.

### 4.4 Qué aporta cada palanca (base, puntos de descuento) [D]

| Palanca | Valencia | Alicante | Benidorm | Calpe |
|---|---|---|---|---|
| Software: obra −3 % y comercialización −1 punto [S] | 2,8 | 3,1 | 2,8 | 2,7 |
| Tipo de deuda del 6 al 4 % | 3,5 | 3,1 | 3,5 | 3,6 |
| Comercialización del 4 al 1 % | 3,7 | 3,7 | 3,7 | 3,7 |
| Industrialización: obra −10 % [S] | 5,1 | 6,1 | 5,3 | 5,0 |
| Beneficio del 18 al 10 % | 9,3 | 9,3 | 9,3 | 9,3 |
| Cooperativa: del 18 al 4 % (gestora y reserva) [S] | 15,2 | 15,2 | 15,2 | 15,2 |
| Suelo −25 % | 12,3 | 9,7 | 11,8 | 12,5 |
| Suelo −50 % | 24,5 | 19,4 | 23,6 | 25,0 |
| Suelo cedido | 49,0 | 38,7 | 47,1 | 50,0 |
| **Cooperativa + obra −5 % + comercialización 1 %, suelo de mercado** | **20,0** | **20,4** | **20,1** | **19,9** |
| **Lo anterior + suelo −25 %** | **30,0** | **28,4** | **29,7** | **30,2** |

- **Industrialización:** H03 recoge que el coste directo no siempre es menor. El −10 % no está probado; el plazo sí puede reducir intereses.
- **Cooperativa:** una comercializadora declara ahorros del 15–25 % [V-ext, parte interesada]. Encaja con el cálculo, pero los socios asumen sobrecostes y retrasos.
- **Derecho de superficie:** los concursos hallados son a 50–55 años, prorrogables hasta 75, y para alquiler asequible [V-ext]. No equivale a vender en pleno dominio: el comparable debe ajustarse.
- **Menos superficie por vivienda:** pasar de 80 a 65 m² baja el precio total un 19 % sin tocar el €/m² [D]. Es útil para el acceso, pero **no es un descuento frente a comparables**. Además, suele subir el coste por m².

### 4.5 VPP con módulo

- Módulo: 2.568 €/m² **útil** desde agosto de 2026 [V-ext]. Con 1,30 m² ccc por m² útil, son **1.975 €/m² ccc** [D].
- Queda por debajo de la obra nueva base un 57 % en Valencia, 48 % en Alicante, 61 % en Benidorm y 58 % en Calpe.

| Caso (parámetros de Valencia; Benidorm sería peor) | Suelo máximo |
|---|---|
| Obra a 1.451, beneficio del 18 % | −223: inviable aun con suelo gratis |
| Obra a 1.131, beneficio del 18 % | 98 |
| Obra a 1.131, beneficio del 10 %, comercialización del 2 % | 256 |
| Obra a 1.451, cooperativa (4 % y 1 %) | 46 |

La VPP supera con creces el objetivo de precio, pero necesita suelo casi cedido, coste contenido o ayudas. La UPV considera insuficiente la subida del 7 %: los costes han crecido un 17,1 % desde 2023 [V-ext]. Las ayudas corresponden a H05.

### 4.6 Conclusión

**Alcanzable, con condiciones:**
- **Valencia, −20 %:** suelo de hasta ~830 €/m² de techo en el caso base, o cooperativa con suelo de mercado y ahorro de obra.
- **Las cuatro ciudades, −30 % o más:** suelo público o cedido con precio limitado, siempre que se cumpla el coste base. En los escenarios pesimistas de Alicante, Benidorm y Calpe no se llega al −25 % ni con suelo gratis.
- **Benidorm y Calpe:** solo con suelo de unos 700–730 €/m² de techo (−25 %) y precios de obra nueva confirmados. La finalidad social exige limitar destinatarios y reventa.

**No alcanzable:**
- Promotor convencional, suelo de mercado y margen normal: en ninguna de las cuatro.
- Alicante, si el precio de cierre real es 2.763 €/m²: una promoción nueva no cubre costes ni margen a precio de mercado.
- «La IA lo consigue por eficiencia»: haría falta un ahorro entre siete y once veces mayor que el supuesto.

## 5. Sección 4 · Motor financiero (especificación)

### 5.1 Entradas

Cada variable guarda valor, unidad, rango, fuente, fecha y marca (observado, estimado o hipótesis). El motor debe rechazar mezclas de m² útil, ccc, de techo y de parcela.

| Grupo | Variables |
|---|---|
| Producto | Unidades `u`; superficie útil y ccc; plantas; garajes y trasteros; calendario de entrega |
| Ingresos | Precio por unidad `P_u`; ritmo de ventas; pagos aplazados; anulaciones |
| Suelo | Precio, techo, cargas de urbanización, impuestos, calendario y condiciones suspensivas |
| Obra | PEM por capítulo, gastos generales, beneficio industrial, curva de certificación, retenciones |
| Indirectos | Honorarios, ICIO, tasas, seguros, AJD, notaría, gestión, comercialización, imprevistos |
| Financiación | Límite, disposición por hitos, tipo, comisiones, preventas exigidas, avales de cantidades entregadas |
| Fiscal | IVA repercutido y soportado, Sociedades, plusvalía, IBI durante la tenencia |

### 5.2 Fórmulas

| Resultado | Fórmula |
|---|---|
| Ingresos `I` | `Σ P_u + anexos` |
| Coste total `CT` | `suelo + gastos de suelo + contrata + indirectos + comercialización + intereses y comisiones` |
| Coste por vivienda; por m² | `CT ÷ n.º de viviendas`; `CT ÷ m² ccc vendibles` |
| Beneficio `B` | `I − CT` (antes de impuestos); `B × (1 − t)` (después) |
| Margen; ROI | `B ÷ I`; `B ÷ CT` |
| Capital propio `CP` | `−mín(flujo acumulado del capital)`: máxima necesidad, no una media |
| ROE | `B después de impuestos ÷ CP` |
| VAN | `Σ F_t ÷ (1 + i)^(t/12)`, con `t` en meses |
| TIR | `i` anual que hace VAN = 0; avisar si hay varios cambios de signo |
| Precio mínimo | `[L(1 + a) + K0] ÷ (1 − m − k)` |
| Punto de equilibrio | En precio: `Pmin` con `m = 0`. En unidades: menor `n` cuyos cobros netos acumulados cubren `CT` |
| Flujo mensual | `F_t = cobros + disposición − suelo − certificaciones − indirectos − comercialización − intereses − amortización ± IVA − impuestos` |

**Reglas:**
1. No contar dos veces el coste del suelo: en el método estático va en `a`; en el dinámico, en la tasa de descuento.
2. No sumar margen ECO y gastos financieros sin aclarar qué incluye el margen.
3. Las cantidades entregadas por compradores se tratan como restringidas (garantías: H05).
4. Resultado mínimo: tres escenarios, sensibilidad de una variable y simulación conjunta con correlación entre precio y ritmo de ventas.
5. Parada: si el pesimista da suelo máximo negativo, la operación no pasa a oferta.

### 5.3 Ejemplo de comprobación (Valencia, 5.000 m², antes de Sociedades) [D/S]

Supuestos: 18 meses previos y 24 de obra; 20 % cobrado durante la obra; 80 % a la entrega.

| Caso | Beneficio / ventas | TIR proyecto | VAN al 12 % | Capital propio máx. | ROE | TIR capital |
|---|---|---|---|---|---|---|
| Precio de mercado, suelo 1.401 | 25,1 % | 16,4 % | 1,22 M€ | 7,75 M€ | 74 % | 17,5 % |
| −25 %, suelo 1.401 | 1,2 % | 1,6 % | −2,55 M€ | 7,75 M€ | 3 % | 0,8 % |
| −25 %, suelo 686 | 22,8 % | 18,8 % | 1,14 M€ | 4,09 M€ | 96 % | 21,9 % |

El margen sale por encima del 18 % porque aquí el capital propio inmovilizado en suelo no se carga como coste; el método estático sí lo carga. El ROE de esta tabla es del periodo completo, no anual, y antes de impuestos.

### 5.4 Sensibilidad (Valencia, base) [D]

| Cambio | Precio mínimo, suelo fijo | Suelo máximo, precio fijo |
|---|---|---|
| Contrata ±10 % | ±5,1 % | ∓10 % |
| Beneficio ±2 puntos | +2,6 / −2,5 % | ∓5 % |
| Tipo de deuda ±2 puntos | ±3,5 % | −7 / +8 % |
| Precio de venta −10 % | — | −20 % |

Un error del 10 % en el precio de venta mueve el suelo admisible un 20 %. **Estimar bien el precio de cierre vale más que optimizar la obra.**

### 5.5 Valoración por unidad

`P_u = P_ref × m²_u × exp(Σ β_j × (x_uj − x_ref,j))`. Después se reescala para que `Σ P_u` coincida con el ingreso previsto: las primas reparten el ingreso, no lo crean.

| Atributo | Evidencia encontrada | Uso |
|---|---|---|
| Vistas amplias al mar | Hasta +14 %; Marina del Este, 97 inmuebles, datos de 2023, UPV, *Ocean and Coastal Management* [V-ext] | Techo provisional, no media |
| Distancia a la playa | +0,21 % de precio por cada 1 % menos de distancia (mismo estudio) [V-ext] | Provisional |
| Ascensor | +18,7 % de media en España (pisos.com, 2025) [V-ext]; comparación simple, sin control hedónico confirmado | No usar como coeficiente; en obra nueva es común a todas |
| Superficie, piscina, ascensor | Las variables con más peso en la provincia de Alicante (Mora-García y otros, 2019, *Sustainability* 11(2):437) [V-ext] | Confirma qué incluir; faltan coeficientes |
| Planta y terraza | En el mismo estudio, efecto similar en precios medios y distinto en los extremos [V-ext] | Estimar por tramo de precio |
| Orientación | No encontrado | Hipótesis, prima 0 hasta tener datos |

**Estimación propia:** regresión de log(precio de cierre) sobre superficie, planta, planta × ascensor, vistas, terraza (con rendimiento decreciente), orientación, estado, barrio y trimestre. Validar fuera de muestra por promoción, no por unidad, y publicar el intervalo. Con precios de oferta hay que etiquetarlo así.

## 6. Sección 5 · Evidencia contraria

1. **El suelo es un residuo, no un coste fijo.** El propietario recibe ofertas de varios promotores que hacen este mismo cálculo. Si el precio de venta sube un 10 %, el suelo admisible sube un 20 % en Valencia [D].
2. **El suelo «infravalorado» suele tener un motivo:** cargas, propiedad dividida, planeamiento sin desarrollar o litigio. La CNMC cifra en 10–15 años, a veces 20, el paso de no urbanizable a edificado [V-ext].
   - Caso: el Ensanche Levante de Benidorm tiene 74,2 M€ de presupuesto de urbanización y 58 meses de plazo; las cargas totales citadas son 102,8 M€ [V-ext].
3. **Los datos públicos no son ventaja duradera.** Si el algoritmo usa Catastro y planeamiento abiertos, otro puede repetirlo. La ventaja estaría en resolver gestión, titularidad y plazos [D].
4. **Los datos de suelo se mueven rápido:** suelo urbano provincial de Alicante, 274,8 a 371,1 €/m² en un trimestre [V-ext]. Una serie tan volátil también refleja la mezcla de parcelas vendidas.
5. **El margen no es una renta fácil de recortar.** Cubre riesgo de precio, plazo y obra. BBVA Research cita un ROE del 4,1 % en construcción de edificios en 2024 [V-ext]; no es comparable con el ROE de una promoción.
6. **Falta incentivo para bajar precios.** Con 189 pisos nuevos en oferta en Valencia, quien consigue suelo barato puede vender a mercado y quedarse la diferencia.
7. **La oferta responde poco:** elasticidad de ~0,45 según un análisis del Banco de España citado en prensa [V-ext].

**Alternativa recomendada:** dejar de plantear la plataforma como fuente de un descuento general. Usarla para (a) filtrar suelo público, permutas y VPP; (b) calcular el precio máximo de oferta; y (c) servir a cooperativas y entidades con precio limitado. Primer piloto: Valencia o su área metropolitana, donde la UPV da precios de obra nueva de 3.210–3.579 €/m² [V-ext]. Esos precios más bajos obligan a repetir el cálculo.

## 7. Tabla de hallazgos

| ID | Afirmación | Marca | URL | Fecha | Consulta |
|---|---|---|---|---|---|
| H04-01 | Valencia, oferta: 3.500 €/m² | V-ext | https://www.idealista.com/sala-de-prensa/informes-precio-vivienda/venta/comunitat-valenciana/valencia-provincia/ | nov. 2026 | 2026-12-22 |
| H04-02 | Alicante ciudad 2.740; Calpe 3.538 | V-ext | https://www.idealista.com/sala-de-prensa/informes-precio-vivienda/venta/comunitat-valenciana/alicante/ | nov. 2026 | 2026-12-22 |
| H04-03 | Benidorm, oferta: 3.845 | V-ext | https://www.idealista.com/sala-de-prensa/informes-precio-vivienda/venta/comunitat-valenciana/alicante/ | nov. 2026 | 2026-12-22 |
| H04-04 | Valor tasado: Benidorm 3.216,5; Alicante 2.279,2 | V-ext | https://ledescaparate.es/blog/mercado-inmobiliario-alicante-2026 (atribución al artículo no segura) | 2T 2026 | 2026-12-22 |
| H04-05 | Valor tasado Calpe: 3.268,5 | V-ext | https://rentaspasivas.com/valor-tasado-espana/municipio/calp | 2T 2026 | 2026-12-22 |
| H04-06 | Obra nueva Valencia 4.575; +23,5 %; 189 pisos; l'Horta 3.210–3.579 | V-ext | https://www.esdiario.com/comunidad-valenciana/valencia/261014/200263/precio-obra-nueva-valencia-aumenta-23-5-ano-alcanza-4575-euros-m2.html | 2026-10-14 | 2026-12-22 |
| H04-07 | Obra nueva Valencia: 4.168 | V-ext | https://www.elespanol.com/valencia/economia/20260417/vivienda-obra-nueva-disparada-valencia-m2-cuesta-hace-ano-triple/1003744211274_0.html | 2026-04-17 | 2026-12-22 |
| H04-08 | Obra nueva Alicante 3.806, máximo 3.935, +32 % sobre usada | V-ext | https://brainsre.news/precio-vivienda-alicante/ | 3T 2026 | 2026-12-22 |
| H04-09 | Notariado: Valencia 2.654; Alicante 1.992 (nueva 2.763) | V-ext; una segunda búsqueda no lo confirmó | https://www.moncloa.com/2026/08/19/vivienda-protegida-comunitat-valenciana-precio-3417630/ | 2026-08-19 | 2026-12-22 |
| H04-10 | Obra nueva Alicante: 1.859 (ST) | V-ext | https://www.elespanol.com/alicante/economia/20260130/alberto-experto-inmobiliario-vivienda-obra-nueva-lleva-ano-entero-encima-eur-metro-cuadrado/1003744109473_0.html | 2026-01-30 | 2026-12-22 |
| H04-11 | Benidorm CP 03502: nueva 7.091; usada 2.823 | V-ext | https://alicanteplaza.es/alicanteplaza/marinabaixa/el-caso-de-benidorm-el-precio-de-la-vivienda-segun-el-codigo-postal-la-obra-nueva-triplica-a-la-de-segunda-mano | s. f. | 2026-12-22 |
| H04-12 | Calpe, obra nueva 3.500–4.000 (anuncio) | V-ext | https://www.fotocasa.es/en/buy/land/calpe-calp/zona-pueblo/187416739/d | s. f. | 2026-12-22 |
| H04-13 | Tinsa: Benidorm 2.849; Alicante 2.069; Valencia 2.650 | V-ext | https://www.tinsa.es/precio-vivienda/comunitat-valenciana/alicante/benidorm/ ; https://www.tinsa.es/precio-vivienda/comunitat-valenciana/alicante/alicante/ ; https://www.tinsa.es/?p=1004057 | 1T–2T 2026 | 2026-12-22 |
| H04-14 | Alicante: 12.111 compraventas; 2.403 €/m² | V-ext | https://alicanteplaza.es/alicanteplaza/plaza-inmobiliaria-alicante/alicante-registra-12111-compras-de-vivienda-en-el-tercer-trimestre-un-15-menos-y-los-precios-suben-un-6 | 3T 2026 | 2026-12-22 |
| H04-15 | Extranjeros: 46,46 % de las compras en la provincia | V-ext | https://dsalicante.com/vivienda/compradores-extranjeros-vivienda-alicante-2026-4646/ | 3T 2026 | 2026-12-22 |
| H04-16 | Notariado: 51,52 % en la provincia | V-ext | https://euroweeklynews.com/2026/09/01/the-five-alicante-towns-where-foreign-buyers-now-outnumber-spanish-ones-nine-to-one/ | 2026-09-01 | 2026-12-22 |
| H04-17 | Calpe: 78 % extranjeros (909 de 1.161) | V-ext | https://www.vivacostainternational.com/the-towns-in-spain-where-up-to-87-of-property-buyers-are-foreign/ | datos 2024 | 2026-12-22 |
| H04-18 | Benidorm: 43 %, definición dudosa | V-ext | https://www.thelocal.es/20250804/the-towns-in-spain-where-up-to-87-percent-of-property-buyers-are-foreign | datos 2024 | 2026-12-22 |
| H04-19 | Población: Valencia 840.792; Alicante 366.221 | V-ext | https://boe.es/boe/dias/2025/12/11/pdfs/BOE-A-2025-25362.pdf | 1-1-2025 | 2026-12-22 |
| H04-20 | Población: Benidorm 77.221; Calpe 27.616 | V-ext | https://alicanteplaza.es/alicanteplaza/marinabaixa/benidorm-registra-la-mayor-poblacion-de-su-historia-con-77221-habitantes-y-podria-optar-a-gran-ciudad ; https://alicanteplaza.es/alicanteplaza/marina-alta/calp-aumenta-su-poblacion-y-llega-a-los-27616-habitantes-segun-el-ine | 1-1-2025 | 2026-12-22 |
| H04-21 | Renta por persona: Valencia, Alicante, Benidorm; Calpe | V-ext | https://ceeielche.emprenemjunts.es/?n=38096&op=8 ; https://cuantocuestavivir.com/calp-espana/ | Atlas 2024; 2023 | 2026-12-22 |
| H04-22 | Alquiler: Valencia 14,3; Alicante 12,6 o 13,6 | V-ext | https://www.idealista.com/sala-de-prensa/informes-precio-vivienda/alquiler/report/ | jun. 2026 | 2026-12-22 |
| H04-23 | Visados provincia de Alicante: 9.659 | V-ext | https://alicanteplaza.es/alicanteplaza/plaza-inmobiliaria-alicante/los-visados-de-obra-nueva-en-alicante-suman-9659-viviendas-hasta-noviembre-de-2025-un-38-mas | nov. 2025 | 2026-12-22 |
| H04-24 | Contrata: 1.105 €/m² (UVE) | V-ext | https://forbes.es/economia/875759/el-coste-de-construccion-de-la-vivienda-nueva-sube-un-32-desde-2020-segun-uve-valoraciones/ | feb. 2026 | 2026-12-22 |
| H04-25 | Construcción > 47 % de ventas; margen 17,9 % | V-ext | https://www.idealista.com/news/inmobiliario/construccion/2025/04/08/840140-el-coste-de-construccion-sigue-subiendo-y-ya-alcanza-1-066-euros-m2-segun-uve | 2025-04-08 | 2026-12-22 |
| H04-26 | PEC 1.131; 1 m² útil = 1,30 ccc | V-ext | https://observa.webs.upv.es/wp-content/uploads/2026/08/Informe_impacto_costes_construccion_en_VPP_GVA.pdf | ago. 2026 | 2026-12-22 |
| H04-27 | Contrata: 1.451 (Grupo ST) | V-ext | https://www.gibobs.com/blog/precio-construccion-m2-edificio-prestamo-promotor/ | 2T 2026 | 2026-12-22 |
| H04-28 | Módulo VPP: 2.568 €/m² útil | V-ext | https://www.idealista.com/news/inmobiliario/vivienda/2026/08/18/910435-la-generalitat-valenciana-sube-un-7-el-precio-de-la-vpo-y-fija-el-tope-en-2-568 | 2026-08-18 | 2026-12-22 |
| H04-29 | Suelo: hasta el 45 % del precio | V-ext | https://www.idealista.com/news/inmobiliario/construccion/2026/09/29/916453-la-cnmc-alerta-de-que-casi-la-mitad-del-precio-de-la-vivienda-se-va-en-pagar-el | 2026-09-29 | 2026-12-22 |
| H04-30 | Transformar suelo: 10–15 años | V-ext | https://blog.cnmc.es/2026/07/06/con-los-pies-en-el-suelo-i-como-movilizar-mas-terreno-para-vivienda-en-espana/ | 2026-07-06 | 2026-12-22 |
| H04-31 | Suelo Valencia: 821–834 €/m² de techo | V-ext | https://mhv.valencia.es/ayuntamiento/urbanismo2.nsf/0/083F7FAE62B9276EC1258C6C0043D778/$FILE/PJE_01_TASACIO%CC%81N_firmado.pdf?OpenElement= (atribución al documento no segura) | 2025 | 2026-12-22 |
| H04-32 | Suelo Alicante: de 500 a 1.200 €/m² | V-ext | https://www.todoalicante.es/economia/promotores-piden-generalitat-suelo-accesible-bajar-precio-20260424065251-nt.html | 2026-04-24 | 2026-12-22 |
| H04-33 | Benidorm: 554.000 €, 950 m² edificables | V-ext | https://www.thinkspain.com/es/venta-viviendas/poniente-benidorm/terrenos-fincas-rusticas-solares (atribución no segura) | s. f. | 2026-12-22 |
| H04-34 | Margen ECO: 18 % y 24 % | V-ext | https://www.boe.es/buscar/pdf/2003/BOE-A-2003-7253-consolidado.pdf | texto consolidado | 2026-12-22 |
| H04-35 | ITP 9 %; AJD 1,4 % y 0,1 % | V-ext | https://guiafiscal.es/patrimonio/itp/valencia/ | 2026 | 2026-12-22 |
| H04-36 | IVA 4 % ampliado desde el 1-12-2026 | V-ext | https://sede.agenciatributaria.gob.es/Sede/iva/novedades-iva/novedades-normativa-2026/real-decreto-ley-29-2026-octubre.html | oct. 2026 | 2026-12-22 |
| H04-37 | ICIO 4 %: Benidorm, Alicante, Valencia | V-ext | https://contenidos.benidorm.org/sites/default/files/descargas/2021-06/ORDENANZA FISCAL NUMERO 5 REGULADORA DEL IMPUESTO SOBRE CONSTRUCCIONES INSTALAC Y OBRAS.pdf ; https://alicanteplaza.es/alicante-eleva-impuesto-obras ; https://tributosmunicipales.es/icio/valencia/ | varias | 2026-12-22 |
| H04-38 | Sociedades: 25 %; 23 % reducida dimensión | V-ext | https://teamsystem.es/magazine/tramos-impuesto-sociedades-2026/ | 2026 | 2026-12-22 |
| H04-39 | Euríbor sept. 2026: 3,247 % | V-ext | https://www.gibobs.com/blog/euribor-ventas-obra-nueva-preventas/ | 2026 | 2026-12-22 |
| H04-40 | Vistas al mar: hasta +14 % | V-ext | https://www.infobae.com/espana/agencias/2024/10/26/un-nuevo-metodo-permite-saber-cuanto-vale-tener-vistas-al-mar-o-la-cercania-de-la-playa/ | 2024-10-26 | 2026-12-22 |
| H04-41 | Hedónico de Alicante | V-ext | https://doi.org/10.3390/su11020437 | 2019 | 2026-12-22 |
| H04-42 | Ascensor: +18,7 % | V-ext | https://www.infoconstruccion.es/noticias/20251112/ascensor-encarece-premio-vivienda | 2025-11-12 | 2026-12-22 |
| H04-43 | Cooperativa: ahorro del 15–25 % (parte interesada) | V-ext | https://personalhome.es/cooperativas-de-vivienda-en-el-area-metropolitana-de-alicante-la-alternativa-eficiente-frente-a-la-escasez-de-obra-nueva/ | s. f. | 2026-12-22 |
| H04-44 | Ensanche Levante: 74,2 M€ y 58 meses | V-ext | https://calvarielperiodicdelcordebenidorm.com/2026/06/11/el-nuevo-proyecto-de-urbanizacion-del-pp-1-ensanche-levante-establece-el-presupuesto-base-de-licitacion-en-742-millones-de-euros/ | 2026-06-11 | 2026-12-22 |
| H04-45 | −25 % exige suelo un 50–65 % más barato (base) | D | `informe/calculos/h04_salida.txt`, bloque B | 2026-12-22 | — |
| H04-46 | −25 % con suelo de mercado: beneficio ~1 % | D | ídem, bloque H | 2026-12-22 | — |

## 8. Lo que no se encontró

- Precio de cierre de obra nueva, fiable y comparable, en las cuatro ciudades. **Es la carencia más grave.**
- Transacciones de suelo por m² de techo; en Calpe, ninguna referencia.
- Valor tasado MIVAU de Valencia; IPV autonómico del 3T 2026.
- Compraventas municipales de Valencia, Alicante y Benidorm; comprador extranjero actualizado por municipio.
- Hogares y viviendas principales y secundarias por municipio; visados municipales.
- ICIO de Calpe; plusvalía e IBI de varios municipios.
- Condiciones reales del préstamo promotor: LTC, diferencial, preventas y comisiones.
- Fuentes sólidas de honorarios, seguros, comercialización e imprevistos.
- Coeficientes hedónicos de planta, terraza y orientación.
- El «Informe de valores de repercusión del suelo» del PAI PP 1/1 de Benidorm existe, pero no se pudo abrir: https://benidorm.org/es/ayuntamiento/concejalias/urbanismo/planeamiento-y-gestion/informacion-publica/pai-sector-pp-11-ensanche-de-levante

## 9. Preguntas abiertas

1. ¿«Comparable» significa obra nueva, vivienda usada equivalente o ambas? De ello depende el éxito.
2. ¿La cifra de 2.763 €/m² del Notariado es de la ciudad o de la provincia de Alicante, y con qué superficie?
3. ¿Hay suelo residencial en venta en Valencia a menos de 830 €/m² de techo, sin cargas ocultas?
4. ¿Los 1.131 €/m² de contrata incluyen garaje, urbanización interior y la calidad de la vivienda libre?
5. ¿Quién se queda el ahorro? ¿Aceptará el promotor limitar precio, destinatario y reventa?
6. ¿El objetivo es vivienda para residentes? Si lo es, ¿por qué empezar en Benidorm y Calpe?
