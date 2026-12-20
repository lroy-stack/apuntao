# A3 · Línea L4 — Economía del intermediario de objetos singulares

Fecha de redacción y consulta: 2026-12-20. Autor: subagente A3.

**Nota de método (léase antes).** En este entorno la lectura directa de páginas solo funcionó en `platform.claude.com`; casi todos los demás dominios (christies.com, stripe.com, catawiki.com, nber.org, pubsonline.informs.org, kellogg…) estaban fuera de la red permitida. Por eso, salvo que se diga lo contrario, las marcas **[V]** de este documento significan «verificado en el extracto que devuelve el buscador para esa URL», no «página abierta y leída entera». En la tabla de hallazgos aparecen como **V-ext**. Solo la tarifa de Claude es **V-pág.** (página leída entera). Además, el presupuesto de búsquedas compartido se agotó a mitad del trabajo, así que algunos puntos quedaron sin fuente; se dice en §«Lo que no se encontró». Las citas bibliográficas de libros o artículos que no pude ver en esta sesión llevan «(cita no verificada aquí)».

---

## 1. Resumen

1. El valor del intermediario está en hacer posible una transacción que **sin él no ocurre**: un mercado de un solo ejemplar es el caso extremo de mercado delgado. No se trata de bajar el precio que se paga [D].
2. La IA abarata la parte de **búsqueda**, que es la barata. No abarata la verificación, la negociación, la logística ni la confianza, que es donde se van las horas. Una búsqueda con agente cuesta entre 0,7 y 4,5 $ por caso [D sobre tarifa V].
3. **T1 (< 500 €):** con una comisión del 10–25 %, la cuenta **no sale** si hay más de unos 15 minutos de trabajo humano por intento. Solo sale con casi todo automatizado y una recompensa fija pagada por el comprador (unos 30–40 € por éxito), y aun así exige unos 1.900 intentos al año para ganar 20.000 € [D].
4. **T2 (500–10.000 €):** el punto de equilibrio con un 10 % de comisión está en un ticket de unos **5.000 €**. Por debajo hace falta una cuota previa (modelo mixto). La cuota fija hace que la ganancia casi no dependa de la tasa de éxito, porque traslada el riesgo al comprador [D].
5. **T3 (> 10.000 €):** la cuenta sale sobre el papel (unos 34 €/h con un ticket de 50.000 €, comisión del 8 % y éxito del 25 %). Pero supone una pericia, una reputación y un flujo de encargos que un fundador solo y sin trayectoria no tiene. Además, el incentivo a saltarse al intermediario es máximo [D].
6. Saltarse al intermediario es el riesgo central en transacciones únicas. Lo que mejor lo frena es **cobrar antes de revelar la identidad** (cuota previa o pago por contacto, como Thumbtack), una **cláusula de cola** (como la búsqueda de directivos o Collecting Cars) o **actuar como comprador-revendedor** [D sobre V].
7. Precio justo: Myerson-Satterthwaite demuestra que ningún mecanismo bilateral con información privada es a la vez eficiente, compatible con incentivos, voluntario y sin subsidio [V]. Lo practicable es lo siguiente: en T1, precio publicado con comparables; en T2, comparables más tasación y, si hay varios compradores, subasta; en T3, tasación experta con reserva, sabiendo que entre el 20 y el 30 % de los lotes de arte no se vende [V].
8. Juicio. **Empresa pequeña rentable:** posible solo en T2 alto o T3, y solo si hay pericia en un nicho; no con la tesis «cualquier objeto». **Empresa escalable:** no con este modelo; solo como mercado de listas de deseos casi sin intervención humana en T1–T2, donde compite con Wallapop, eBay y Todocolección [D].

---

## 2. Origen del valor (punto 1)

**2.1 Teoría de la búsqueda.** Stigler (1961, *JPE* 69(3):213-225) trata la dispersión de precios como medida de la ignorancia del mercado: compensa consultar a más vendedores cuando la dispersión es grande respecto al coste de buscar [V]. La teoría posterior (Diamond) mostró que los costes de búsqueda por sí solos pueden no generar dispersión en equilibrio [V].
- *Aplicación* [D]: en un objeto de ejemplar único no hay «varios vendedores» entre los que comparar precios. El problema es encontrar al menos uno. El valor de la búsqueda no es ΔP (ahorro en el precio), sino **Δπ·(V_b − V_s)**: el aumento de la probabilidad de que la transacción ocurra multiplicado por las ganancias del intercambio, más el coste de búsqueda propio que el comprador se ahorra.

**2.2 Intermediarios en la búsqueda.** Rubinstein y Wolinsky (1987, *QJE* 102(3):581-593): los intermediarios están activos cuando emparejan a un ritmo mayor que compradores y vendedores por su cuenta [V]. Extensiones posteriores (Masters) muestran que, en el modelo base, pueden reducir el bienestar, y que su número crece cuanto mayores son las fricciones [V].
- *Aplicación* [D]: la ventaja del intermediario tiene que ser un ritmo de emparejamiento demostrablemente superior. El software con IA puede aumentar el número de canales que se rastrean, pero no despierta la oferta «dormida» de quien no sabe que tiene el objeto; ese es el terreno de A1/A2.

**2.3 Mercados delgados.** Roth (2008, *Economic Journal* 118(527):285-310) señala tres cosas que un mercado debe proveer: **densidad** (suficientes participantes), gestión de la **congestión** y **seguridad** para revelar preferencias sin manipular [V]. Un objeto descatalogado es el máximo de delgadez. El intermediario solo añade valor si **agrega demanda** (muchas listas de deseos visibles para quien vende) o **agrega oferta** (inventario o redes de rastreo) [D].

**2.4 Dos caras (Rochet-Tirole 2003, *JEEA* 1(4):990-1029).** En un mercado de dos caras importa la estructura de precios, no solo el nivel: cuánto paga cada lado [V]. *Aplicación* [D]: el comprador que busca un objeto concreto con carga emocional tiene una demanda poco elástica. El poseedor «dormido» es muy elástico: no sabe que el objeto vale y le da pereza vender. La estructura lógica es **cobrar al comprador y subvencionar al vendedor** (cero comisión, recogida resuelta, pago rápido).

**2.5 Cuándo el ahorro supera lo que cobra el intermediario** [D]. El comprador paga f_b si f_b ≤ c_b·H_b + Δπ·S_b, donde c_b·H_b es el valor de las horas que dedicaría a buscar por su cuenta y S_b su excedente (lo que el objeto vale para él menos el precio). El vendedor acepta si P − f_s ≥ su precio de reserva y su coste de esfuerzo es pequeño. En T1, S_b y H_b son pequeños en euros: por ejemplo, 5 h × 15 €/h = 75 € [S]. El margen disponible es, por tanto, de decenas de euros y debe cubrir horas humanas. En T3, S_b y H_b son grandes, pero los compradores ya tienen intermediarios especializados (subastas, marchantes) con costes de hasta un 25 % [V, Ashenfelter-Graddy] o más (§3).

---

## 3. Quién paga y cuándo (punto 2)

**3.1 Tarifas de referencia.** Todas son [V-ext] salvo que se indique otra marca.

| Canal | Quién paga y cuánto | Fuente (fecha de la fuente) |
|---|---|---|
| Christie's | Comprador: 27 % hasta 1 M£ (1,5 M$), 22 % hasta 6 M£ (8 M$), 15 % por encima. Vigente desde el 1-9-2025 | christies.com.cn guía de compra (2025) |
| Sotheby's | Comprador: 28 % hasta 1,5 M£ (2 M$), 22 % hasta 6 M£ (8 M$), 15 % por encima. Desde el 13-2-2026 | Antiques Trade Gazette (2026); The Art Newspaper (17-2-2026) |
| Setdart (España) | Prima del comprador del 26 % en un lote de marzo de 2024. Fuente débil: un solo lote | invaluable.com (2024) |
| Durán (lotes judiciales ORGA) | 3 % + IVA = 3,63 %. Es un caso especial; no representa sus subastas ordinarias [D] | mjusticia.gob.es catálogo (15-1-2026) |
| Catawiki | Comprador: 9 % + 3 € (IVA incluido), no reembolsable. Vendedor: 12,5 % + un importe fijo que no encontré | catawiki.com/help (sin fecha) |
| eBay.es, particular | 11,5 % sobre el total más una tarifa de unos 0,35 %. Sale de un ejemplo de la ayuda; hay que confirmarlo | es.ebay.com ayuda id=4822 (sin fecha) |
| Wallapop Envíos | Protección del comprador: 1,69 € fijos para compras de 1 a 13 €; voluminosos, 10 % | androidguias.com (mayo de 2025), fuente secundaria |
| Chrono24 | Vendedor particular: unos 6,5 %. Fuentes secundarias contradictorias | glossy.co (2025) y foros |
| Bring a Trailer | Comprador: 5 %, mínimo 250 $, máximo 7.500 $; otras fuentes dicen máximo 5.000 $. Vendedor: 99 $ | insights.classic.com (sin fecha) |
| Collecting Cars | Comprador: 7,2 % IVA incluido. Si la venta se cierra fuera de la plataforma, el vendedor paga las comisiones del comprador | classic.com; collectingcars.com/faqs |
| RM Sotheby's (coches) | Vendedor: 10 % | sothebys.com condiciones para vendedores |
| Consigna de coches clásicos | Ferraris Online: 15 % hasta 50 k$, 10 % hasta 150 k$, 8 % hasta 250 k$, 6 % hasta 1 M$. Motorcar Classics: 5 % o mínimo de 3.000 $. Rango «típico»: 8–15 % (blog) | webs de los comerciantes (sin fecha) |
| Anticuario (compra y reventa) | Regla «keystone»: precio de venta = 2 × coste (margen bruto del 50 %). Ofertas de compra del 30–50 % del precio de reventa esperado. Fuente débil, no hay encuestas | antiquetrader.com; timelineauctions.com |
| Búsqueda de directivos con retención | 25–35 % de la retribución del primer año, cobrado en tercios. Se paga aunque no haya contratación | blogs del sector (pin.com, kitalent.com…), fuente secundaria |

**3.2 Modelos comparados** [D, salvo que se indique otra marca]

| Modelo | Dónde funciona | Ventaja | Problema en este caso |
|---|---|---|---|
| Comisión de éxito al vendedor | Consigna, subasta (lado del vendedor), eBay | Bien conocida | El vendedor «dormido» es elástico (§2.4) y se va |
| Comisión de éxito al comprador (prima) | Subastas, Catawiki, BaT | Paga el lado poco elástico | Con un solo comprador y un solo vendedor, el incentivo para cerrar fuera es máximo (§4) |
| Cuota de búsqueda por adelantado | Búsqueda de directivos (retención) | Cubre las horas y elimina la fuga después de revelar la identidad | No encontré evidencia de que el consumidor final pague por adelantado en coleccionismo |
| Mixto (retención + éxito) | Búsqueda de directivos: tercios | Reparte el riesgo; la ganancia por hora no depende casi de la tasa de éxito (§6) | Hace falta reputación para que alguien pague antes |
| Suscripción | Alertas de búsquedas guardadas (A2) | Ingreso recurrente | La necesidad es puntual (se busca un objeto); la retención será baja [S] |
| Recompensa del comprador | Anuncios de «se busca»; r/HelpMeFind (A1) | Señala la disposición a pagar | Sin depósito no es creíble; con depósito, la custodia de fondos plantea cuestiones legales (A6) |
| Compraventa por cuenta propia | Anticuarios y marchantes (margen bruto de ~50 %) | **Elimina la fuga**: las partes no se conocen. Resuelve el precio como creador de mercado | Necesita capital, asume el riesgo del objeto y la garantía como vendedor (A6). IVA en régimen REBU sobre el margen |

**Compraventa «bajo pedido» (back-to-back)** [D]. El comprador deposita un anticipo y el intermediario compra al poseedor y revende. El riesgo de capital es mínimo y el intermediario se queda con el diferencial. Fiscalmente, el REBU grava solo el margen: base imponible = margen × 100 / (100 + tipo) [V-ext, AEAT]. Es el diseño que mejor resuelve juntos la fuga y la formación del precio. Su coste es asumir la responsabilidad de vendedor (A6 debe confirmarlo).

---

## 4. Desintermediación (punto 3)

**Evidencia empírica**
- **Gu y Zhu (2021, *Management Science* 67(2):794-807):** experimento aleatorizado en un mercado de trabajadores autónomos. Una señal de confianza más fuerte aumenta la contratación de trabajadores de calidad, pero **a partir de cierto nivel de confianza aumenta la desintermediación** y anula la ganancia de ingresos [V-ext]. La fuga se midió por frases como «mi número de teléfono» o «evitar comisiones» en el chat [V-ext, resumen de terceros].
- **Xie y Zhu**, plataforma china de transporte de mercancías: la introducción de comisiones subió la fuga en casi 4 puntos porcentuales, lo que **duplicó** las transacciones fuera de la plataforma [V-ext, extracto; no pude leer el artículo].
- **Astashkina et al.**, plataforma de limpieza a domicilio (*Service Science*, doi 10.1287/serv.2026.0028): con comisiones del 20–40 %, demanda recurrente y servicio presencial, encuentran **muy poca limpieza fuera de la plataforma** [V-ext]. Es evidencia contraria: la fuga no es inevitable.
- **Airbnb, Austin:** se estima que un 5,4 % de las transacciones se cierran fuera (documento de trabajo de Sekar y Siddiq) [V-ext, resumen secundario].
- **Mercado de autónomos:** «~90 % de las transacciones iniciadas se hacen fuera» (Zhu et al., 2018, caso de HBS) [V-ext, cita de segunda mano; **no fiable sin el original**].
- **Teoría:** Enache y Rhodes (2025, *Management Science*) sostienen que a la plataforma a veces le conviene permitir la desintermediación para filtrar información privada de los compradores [V-ext].

**Qué la frena** [D sobre V]
1. **Cobrar antes de revelar la identidad.** Thumbtack cobra por contacto («pay for leads») precisamente para limitar la desintermediación [V-ext, caso de HBS]. La búsqueda de directivos cobra en tercios por adelantado [V-ext].
2. **Cláusula de cola contractual.** En Collecting Cars, si la venta se cierra fuera, el vendedor paga las comisiones del comprador [V-ext]. Su eficacia depende de que pueda probarse y ejecutarse (A6).
3. **Ser parte de la transacción** (compraventa por cuenta propia): elimina la fuga por diseño.
4. **Custodia de fondos o garantía con valor real.** Funciona cuando la desconfianza entre las partes es alta, que es más probable en T2 y T3 con desconocidos. Pero Gu y Zhu muestran que, cuando la confianza ya existe, la custodia deja de retener.
5. **Ocultar el contacto.** No encontré ningún estudio que aísle su efecto.

**¿Aplica a transacciones únicas?** [D] Sí, y con más fuerza. La plataforma retiene cuando ofrece valor **recurrente** (limpieza: seguros, sustitutos, pagos) y la pareja de partes se repetiría. En un objeto singular no hay repetición. Una vez que comprador y vendedor se conocen, el único valor que queda es la logística y la garantía. Con un ticket de 50.000 € y una comisión del 8 %, saltarse al intermediario ahorra 4.000 €: incentivo máximo. **Conclusión:** en T2 y T3 el cobro tiene que ser previo o en forma de margen de compraventa, o el intermediario tiene que custodiar el objeto. En T1 la comisión en euros es tan pequeña que fugarse apenas compensa, pero eso mismo hace que el ingreso no cubra horas.

---

## 5. Formación de un precio justo (punto 4)

**Teoría**
- **Myerson-Satterthwaite (1983, *JET* 29:265-281):** cuando comprador y vendedor tienen valoraciones privadas independientes con rangos que se solapan, ningún mecanismo es a la vez eficiente ex post, compatible con incentivos, voluntario y con presupuesto equilibrado [V-ext]. Garratt y Pycia: la eficiencia vuelve a ser posible si la asimetría de información es pequeña [V-ext]. *Aplicación* [D]: en T1 y T2 bilaterales, el intermediario no puede garantizar un precio «justo» y eficiente. O acepta perder algunos tratos (precio publicado o partir la diferencia) o subvenciona, o reduce la asimetría con información pública: comparables.
- **Subastas.** Vickrey (1961) y Milgrom-Weber (1982), con su principio de vinculación, son la base (cita no verificada aquí, salvo que Milgrom-Weber se cita como argumento de que las estimaciones previas no tienen sesgo [V-ext]). Una subasta necesita **al menos dos pujadores con valoración seria**. Con un solo comprador que busca, la subasta degenera en negociación bilateral [D].
- **Doble subasta.** McAfee (1992) da un mecanismo con estrategia dominante a cambio de perder la operación marginal (cita no verificada aquí; búsqueda agotada). Solo tiene sentido con varios compradores y vendedores del mismo objeto, lo que puede darse en T1 en series de juguetes [D].
- **Tasación hedónica y comparables.** Es el método estándar cuando no hay mercado líquido. No encontré estudios de precisión hedónica para juguetes o coleccionables de bajo valor (§«Lo que no se encontró»).

**Evidencia empírica**
- Las estimaciones de las casas de subastas son «en general veraces y precisas», con sesgos sistemáticos en ciertas categorías (Ashenfelter y Graddy, resumen del NBER, 2002) [V-ext]. Ekelund et al. encuentran estimaciones sesgadas a la baja tras corregir la selección de los lotes no vendidos [V-ext].
- Las reservas secretas están en el 70–80 % de la estimación baja; **entre el 20 y el 30 % de las obras de arte no se vende** en subasta [V-ext].
- **Anclaje:** el precio de una obra se ancla en estimaciones anteriores (Beggs y Graddy, *AER* 99(3):1027-1039, 2009) [V-ext]. Una obra que no se vende puede venderse más barata después (Beggs y Graddy, documento de trabajo de Oxford, 2006) [V-ext].
- **Volatilidad.** Sellos británicos de 1900 a 2008: rentabilidad del 7,0 % nominal y 2,9 % real; tras «desalisar» la serie, la **volatilidad se acerca a la de la renta variable** (Dimson y Spaenjers, *JFE* 100(2), 2011) [V-ext]. En 2025, el índice Knight Frank de inversión en lujo cayó un 0,4 %: coches clásicos −3,7 %, relojes +5,1 %, arte impresionista +13 % (Knight Frank Wealth Report, abril de 2026) [V-ext]. Rentabilidad real del arte: 1–4,9 % en 15 estudios, **sin contar costes de transacción de hasta el 25 %** [V-ext].

**Mecanismo practicable por tramo** [D]

| Tramo | Mecanismo | Por qué |
|---|---|---|
| T1 | Precio publicado por el intermediario, con referencia a ventas cerradas comparables (precios realizados en eBay o Todocolección). Si hay más de un comprador, minisubasta | La tasación humana no se paga. El comprador revela su precio máximo al encargar y el riesgo es que el intermediario lo explote: hay que fijar la comisión de antemano |
| T2 | Comparables más opinión experta externa. El vendedor fija una reserva. Si hay varios compradores, subasta privada o plataforma (Catawiki); si hay uno, precio publicado con reserva | Myerson-Satterthwaite: aceptar que se perderán algunos tratos |
| T3 | Tasación independiente y certificado de estado. Venta privada con reserva o consigna en subasta | La subasta solo merece la pena con densidad de pujadores. Hay que contar con un 20–30 % de lotes sin vender y con el anclaje |

Si el intermediario actúa como **compraventa** (§3), el problema bilateral se convierte en dos precios publicados (oferta al poseedor y precio al comprador). Es más simple, a cambio de cargar con el riesgo del diferencial [D].

---

## 6. Costes de operar y economía unitaria (punto 5)

**6.1 Costes unitarios con fuente**
- **IA (Claude):** Sonnet 5.5 a 2 $ por millón de tokens de entrada y 10 $ por millón de salida. Haiku 5.5 a 0,10 $ y 0,50 $ (consultas de hasta 100 mil tokens). Opus 5.5 a 4 $ y 20 $. Búsqueda web: 10 $ por cada 1.000 búsquedas. El procesamiento por lotes tiene un 50 % de descuento [V-pág., platform.claude.com, consulta 2026-12-20].
  - Cálculo por intento de búsqueda [D, supuesto de volumen S]: 1,5 millones de tokens de entrada + 0,1 millones de salida + 50 búsquedas. Con Sonnet 5.5: 3 + 1 + 0,5 = **4,5 $**. Con Haiku 5.5: 0,15 + 0,05 + 0,5 = **0,7 $**.
  - Se usa 1 € por intento en T1, 5 € en T2 y 20 € en T3, contando la verificación por imagen y los reintentos [S; tipo de cambio $/€ ≈ 1, supuesto no verificado].
- **Pasarela de pago (Stripe, empresas del EEE):** 1,5 % + 0,25 € con tarjetas estándar del EEE; 1,9 % + 0,25 € con tarjetas premium; 3,15 % + 0,25 € con tarjetas internacionales (+2 % si hay conversión de divisa) [V-ext; no pude abrir la página de España].
- **Custodia de fondos (Escrow.com):** 2,6 % (mínimo 50 $) hasta 5.000 $; 2,4 % (mínimo 130 $) hasta 50 k$; 1,9 % hasta 200 k$; 1,5 % hasta 500 k$ [V-ext; tablas parciales].
- **Envío:** Correos Paq Estándar de 2 kg en la Península, 17,10 € con IVA (tarifa de 2026, fuente secundaria Shippypro) [V-ext]. Baleares no encontrado.
- **Verificación o autenticación externa:** no encontré tarifas → 100 € por éxito en T2 y 1.000 € en T3 (tasación, informe de estado, procedencia) [S].
- **Hora humana:** no busqué la cuota de autónomos (búsqueda agotada). Se toman 20 €/h en T1, 25 €/h en T2 y 40 €/h en T3 [S] como coste de oportunidad. En la tabla se calcula la **ganancia por hora** para no depender de ese supuesto.

**Fijo y variable** [D]
- **Fijo:** desarrollo y mantenimiento del software, cuota de autónomos, seguro de responsabilidad civil (A6), presencia y marca.
- **Crece con el volumen:** horas humanas por intento (casi lineal), IA (lineal pero pequeña), pasarela y custodia (proporcionales al ticket), verificación y envío (por éxito).
- La IA no cambia la forma del coste: **el coste marginal es humano**.

**6.2 Modelo.** Ganancia por hora del fundador:

E_h = (p·R − IA − p·X) / (H_a + p·H_c)

donde p es la tasa de éxito por intento aceptado, R el ingreso por éxito, X el coste externo por éxito, H_a las horas por intento y H_c las horas adicionales de cierre. Supuestos de base, todos [S]:

| | T1 | T2 | T3 |
|---|---|---|---|
| Ticket P | 80 € | 2.000 € | 50.000 € |
| Ingreso por éxito R | 20 % de P = 16 € | 10 % de P = 200 € | 8 % de P = 4.000 € |
| p | 0,30 | 0,35 | 0,25 |
| H_a / H_c | 1,5 h / 1 h | 4 h / 4 h | 15 h / 25 h |
| IA por intento | 1 € | 5 € | 20 € |
| X por éxito | Stripe sobre P + envío = 1,71 € | 100 € de verificación | 1.000 € de verificación |
| **E_h de base** | **1,8 €/h** | **5,6 €/h** | **34 €/h** |
| Ingreso por éxito necesario para cubrir el coste de la hora | 125 € (156 % de P) | 500 € (25 % de P) | 4.480 € (9 % de P) |

Cálculos [D] (script reproducible en el borrador; los resultados se copian aquí):
- **T1:** E_h = (0,3·16 − 1 − 0,3·1,71) / (1,5 + 0,3·1) = 3,29 / 1,8 = 1,83 €/h.
- **T2:** E_h = (0,35·200 − 5 − 0,35·100) / (4 + 0,35·4) = 30 / 5,4 = 5,56 €/h.
- **T3:** E_h = (0,25·4.000 − 20 − 0,25·1.000) / (15 + 0,25·25) = 730 / 21,25 = 34,4 €/h.

**6.3 Sensibilidad** (E_h en €/h) [D]

*T1, comisión del 20 %*

| Ticket \ p | 0,10 | 0,30 | 0,50 |
|---|---|---|---|
| 80 €, 1,5 h + 1 h por intento | 0,3 | 1,8 | 3,1 |
| 400 €, 1,5 h + 1 h por intento | 4,0 | 11,7 | 17,9 |
| 80 €, casi automatizado (0,25 h + 0,5 h) | 1,4 | 8,2 | 12,3 |
| 200 €, casi automatizado | 8,8 | 24,9 | 34,5 |

*T1, recompensa fija de 40 € pagada por el comprador*

| Variante \ p | 0,10 | 0,30 | 0,50 |
|---|---|---|---|
| 1,5 h + 1 h por intento | 1,8 | 5,8 | 9,1 |
| Casi automatizado (0,25 h + 0,5 h) | 9,4 | 26,2 | 36,3 |

Para ganar 20.000 €/año en la variante automatizada hacen falta unos 1.900 intentos y unos 570 éxitos al año.

*T2, comisión del 10 %*

| Ticket \ p | 0,10 | 0,35 | 0,50 |
|---|---|---|---|
| 1.000 € | −1,1 | −0,9 | −0,8 |
| 2.000 € | 1,1 | 5,6 | 7,5 |
| 5.000 € | 8,0 | 25,0 | 32,5 |
| 10.000 € | 19,3 | 57,4 | 74,2 |

*T2, modelo mixto (75 € por adelantado + 8 % al éxito), ticket de 2.000 €*

| p | 0,10 | 0,35 | 0,50 |
|---|---|---|---|
| E_h | 17,3 | 16,9 | 16,7 |

La ganancia apenas depende de p: el riesgo pasa al comprador.

*T3, comisión del 8 %*

| Ticket \ p | 0,10 | 0,25 | 0,50 |
|---|---|---|---|
| 20.000 € | 2,3 | 6,1 | 10,2 |
| 50.000 € | 16,0 | 34,4 | 53,8 |
| 200.000 € | 84,6 | 175,5 | 272,0 |

Capacidad en T3 con 800 h/año a tiempo parcial [S]: unos 38 intentos y 9 éxitos, con unos 27.500 € netos de costes externos. Exige **38 encargos serios al año**: es el supuesto más frágil.

**Lectura** [D]
- Las horas por intento pesan más que p. Llevar H_a de 1,5 h a 0,25 h multiplica E_h en T1 por 4–5.
- Para cubrir 20–25 €/h con una comisión del 10 % hace falta un ticket de unos 5.000 € con p ≈ 0,35. En T3 basta un 8 % a partir de unos 50.000 €.

---

## 7. Juicio (punto 6)

**Empresa pequeña rentable** [D]
- **T1: no**, con intermediación hecha por personas. Solo sería defendible como servicio casi automatizado de **recompensa fija pagada por el comprador** (unos 30–40 € por éxito, cobro previo o depósito), y su viabilidad depende de un volumen de demanda que A1 debe medir (unos 1.900 intentos al año).
- **T2: marginal.** Sale con tickets de 3.000–10.000 € o con un modelo mixto, y mejor si el intermediario compra y revende (margen de compraventa, sin fuga). Requiere un nicho (por ejemplo, juguetes o relojes vintage) donde el fundador desarrolle pericia de verificación.
- **T3: sale la cuenta, pero no para este fundador.** Las 15–40 h por caso suponen pericia y reputación que no tiene. El flujo de encargos (unos 38 al año) no está demostrado. Compite con marchantes y casas de subastas que cobran entre el 6–15 % (consigna) y el 22–28 % (prima del comprador). Además, el riesgo de fuga y las obligaciones contra el blanqueo (A6) son máximos.

**Empresa escalable** [D]: no con «intermediación de casos». El coste marginal es humano y no baja con la IA en verificación, negociación y logística. La única forma escalable es un **mercado de listas de deseos** con emparejamiento automático (densidad, según Roth). Ahí el intermediario no toca el caso y cobra a la manera de un mercado (9–12,5 % por lado, como Catawiki y eBay). Pero eso compite directamente con plataformas que ya tienen densidad, y la fuga es alta en transacciones únicas. Lo que «escala» es el software, no el servicio.

**Lo que haría cambiar el juicio:**
1. Que A1 encuentre una disposición a pagar por adelantado medible en T1–T2.
2. Que H_a real (medido en un piloto conserje) baje de 0,5 h.
3. Que p real supere 0,3 en objetos «dormidos».

---

## 8. Tabla de hallazgos

V-ext = verificado en el extracto del buscador; V-pág. = página leída entera. Fecha de consulta de todos los hallazgos: 2026-12-20.

| ID | Afirmación | Marca | Fuente | Fecha fuente |
|---|---|---|---|---|
| A3-01 | Stigler: la dispersión de precios mide la ignorancia; compensa buscar si la dispersión es grande respecto al coste de búsqueda | V-ext | econpapers.repec.org/RePEc:ucp:jpolec:v:69:y:1961:p:213 | 1961 |
| A3-02 | Middlemen: los intermediarios están activos si emparejan a mayor ritmo; en extensiones pueden reducir el bienestar | V-ext | ideas.repec.org/a/oup/qjecon/v102y1987i3p581-593..html | 1987 |
| A3-03 | Roth: densidad, congestión y seguridad | V-ext | nber.org/papers/w13530; Economic Journal 118(527) | 2008 |
| A3-04 | Rochet-Tirole: la estructura de precios entre lados determina el resultado | V-ext | academic.oup.com/jeea/article-abstract/1/4/990/2280902 | 2003 |
| A3-05 | Christie's: 27/22/15 % (umbrales 1 M£ y 6 M£), desde el 1-9-2025 | V-ext | christies.com.cn/buying-services/buying-guide/financial-information | 2025 |
| A3-06 | Sotheby's: 28 % hasta 1,5 M£ / 2 M$, desde el 13-2-2026 | V-ext | antiquestradegazette.com/news/2026/sotheby-s-raises-buyer-s-premium-to-28-at-the-lower-tier/ | 2026 |
| A3-07 | Catawiki: comprador 9 % + 3 €, IVA incluido; vendedor 12,5 % + importe fijo | V-ext | catawiki.com/en/help/fees/what-are-the-auction-fees | s. f. |
| A3-08 | Setdart: prima del comprador del 26 % (un lote) | V-ext (débil) | invaluable.com, lote de Setdart | 2024-03 |
| A3-09 | Durán, lotes judiciales: 3,63 % IVA incluido | V-ext | mjusticia.gob.es, catálogo ORGA | 2026-01-15 |
| A3-10 | eBay.es particular: 11,5 % + ~0,35 % (ejemplo) | V-ext (débil) | es.ebay.com/help/…?id=4822 | s. f. |
| A3-11 | Wallapop: protección de 1,69 € (compras de 1 a 13 €); voluminosos, 10 % | V-ext (secundaria) | androidguias.com/envios-wallapop/ | 2025-05 |
| A3-12 | Chrono24, vendedor particular: unos 6,5 % | V-ext (secundaria, contradictoria) | glossy.co | 2025 |
| A3-13 | BaT: comprador 5 %, mínimo 250 $, máximo 7.500 $ (hay fuentes que dicen 5.000 $) | V-ext | insights.classic.com/classic-car-auction-fees/ | s. f. |
| A3-14 | Collecting Cars: comprador 7,2 %; si se vende fuera, el vendedor paga las comisiones del comprador | V-ext | collectingcars.com/faqs; classic.com | s. f. |
| A3-15 | RM Sotheby's: vendedor 10 % en coches | V-ext | sothebys.com/0520 | s. f. |
| A3-16 | Consigna de coches clásicos: tramos del 15 al 6 % (Ferraris Online); 5 % o 3.000 $ (Motorcar Classics) | V-ext | ferraris-online.com/fees-and-process; motorcarclassics.com | s. f. |
| A3-17 | Anticuarios: regla «keystone» (2 × coste); ofertas del 30–50 % del precio de reventa | V-ext (débil) | antiquetrader.com; timelineauctions.com | s. f. |
| A3-18 | Búsqueda de directivos: 25–35 % del primer año, en tercios, se paga aunque no haya contratación | V-ext (secundaria) | pin.com/blog/retained-vs-contingent-search; kitalent.com | s. f. |
| A3-19 | Gu y Zhu: más confianza aumenta la fuga a partir de cierto umbral | V-ext | Management Science 67(2):794-807, doi 10.1287/mnsc.2020.3583 | 2021 |
| A3-20 | Xie y Zhu: las comisiones subieron la fuga ~4 puntos (la duplicaron) | V-ext | resumen en kellogg.northwestern.edu (Bray) | s. f. |
| A3-21 | Limpieza a domicilio: muy poca fuga con comisiones del 20–40 % | V-ext | doi 10.1287/serv.2026.0028 | 2026 |
| A3-22 | Airbnb Austin: ~5,4 % de transacciones fuera | V-ext (secundaria) | anderson-review.ucla.edu | s. f. |
| A3-23 | ~90 % fuera en un mercado de autónomos (Zhu et al., 2018) | V-ext (2.ª mano, no fiable) | resumen de terceros | 2018 |
| A3-24 | Thumbtack: cobro por contacto para limitar la desintermediación | V-ext | d3.harvard.edu/platform-digit/?p=6922 | s. f. |
| A3-25 | Enache y Rhodes: permitir la fuga puede convenir para filtrar compradores | V-ext | Management Science (2025) | 2025 |
| A3-26 | Myerson-Satterthwaite: imposibilidad de eficiencia bilateral con información privada | V-ext | JET 29:265-281; cs.princeton.edu (copia pdf) | 1983 |
| A3-27 | Las estimaciones de subasta son en general precisas, con sesgos por categoría; reservas del 70–80 % de la estimación baja; rentabilidad real del arte 1–4,9 %; costes de transacción de hasta el 25 % | V-ext | nber.org/digest/oct02/art-good-investment; w8997 | 2002 |
| A3-28 | Entre el 20 y el 30 % del arte no se vende en subasta | V-ext | revisión de Graddy y Ashenfelter (citada en el extracto) | s. f. |
| A3-29 | Anclaje en subastas de arte | V-ext | AER 99(3):1027-39 | 2009 |
| A3-30 | Sellos: 7,0 % nominal y 2,9 % real; volatilidad cercana a la de la renta variable | V-ext | JFE 100(2):443-458 | 2011 |
| A3-31 | Índice Knight Frank 2025: −0,4 %; coches clásicos −3,7 %; relojes +5,1 %; impresionismo +13 % | V-ext | knightfrank.com/research/article/2026/4/… | 2026-04 |
| A3-32 | Tarifas de Claude: Sonnet 5.5 2/10 $; Haiku 5.5 0,10/0,50 $; Opus 5.5 4/20 $; búsqueda web 10 $ por 1.000; lotes −50 % | V-pág. | platform.claude.com/docs/en/about-claude/pricing | vigente |
| A3-33 | Coste de IA por intento: 0,7–4,5 $ | D | cálculo §6.1 sobre A3-32 | — |
| A3-34 | Stripe EEE: 1,5 % + 0,25 € estándar; 1,9 % + 0,25 € premium; 3,15 % + 0,25 € internacional | V-ext | stripe.com/en-es/payments/pricing; support.stripe.com | 2023–2026 |
| A3-35 | Escrow.com: 2,6 % (mínimo 50 $) hasta 5 k$; 2,4 % hasta 50 k$; 1,9 % hasta 200 k$ | V-ext | escrow.com/fee-calculator | s. f. |
| A3-36 | Correos Paq Estándar de 2 kg en la Península: 17,10 € con IVA (2026) | V-ext (secundaria) | shippypro.com/blog/es/precios-de-envíos-de-paquetes-en-2026 | 2026 |
| A3-37 | REBU: base imponible = margen × 100 / (100 + tipo) | V-ext | sede.agenciatributaria.gob.es (funcionamiento del REBU) | s. f. |
| A3-38 | E_h de base: T1 1,8, T2 5,6, T3 34 €/h | D | §6 (supuestos S) | — |
| A3-39 | Punto de equilibrio en T2 con 10 % de comisión: ticket ≈ 5.000 € | D | §6.3 | — |
| A3-40 | El modelo mixto hace que E_h casi no dependa de p | D | §6.3 | — |
| A3-41 | En transacciones únicas, la fuga es máxima tras revelar la identidad; lo que la frena es el cobro previo, la cláusula de cola o la compraventa | D | §4 | — |
| A3-42 | Horas, tasas de éxito y costes de verificación usados en el modelo | S | — | — |

---

## 9. Evidencia contraria

- **La fuga no es inevitable.** En la plataforma de limpieza hubo muy poca pese a comisiones del 20–40 % (A3-21), y Enache y Rhodes defienden que tolerarla puede convenir (A3-25). Mi conclusión de que la fuga es «máxima» en transacciones únicas es deducida, no medida.
- **Mercados con comisiones muy altas funcionan.** Las casas de subastas cobran al comprador entre el 22 y el 28 % y además cobran al vendedor (A3-05, A3-06), y Catawiki cobra a ambos lados (A3-07). Es decir, hay disposición a pagar mucho por la intermediación cuando aporta confianza y densidad. Esto contradice en parte el pesimismo sobre T1 y T2, si se alcanzara densidad.
- **Puede que la IA reduzca H_a más de lo que supongo.** Si la identificación, el contacto y el seguimiento se automatizan con fiabilidad (A5/A6), T1 con recompensa fija da 26 €/h (§6.3). Mi caso de base pesimista podría estar desfasado.
- **La recompensa del comprador puede ser mucho mayor que el valor del objeto** en casos nostálgicos (el caso del peluche apunta a ello). No tengo datos; si fuera habitual, T1 mejoraría.
- **Las estimaciones de subasta tienen sesgo según el estudio** (Ekelund et al. frente a Ashenfelter). La «precisión» de las tasaciones depende de cómo se traten los lotes no vendidos.

## 10. Lo que no se encontró

- Comisión de Todocolección (las búsquedas no devolvieron su tarifa).
- Comisión del vendedor de Setdart y Ansorena, y tarifas ordinarias de Durán.
- Importe fijo del vendedor en Catawiki; página oficial de Chrono24.
- Tarifa de Correos a Baleares y coste de asegurar envíos de valor.
- Comisiones de PayPal en España (no buscadas por falta de presupuesto).
- Cuota de autónomos de 2026 (búsqueda agotada), por lo que la hora humana va como supuesto.
- Coste de autenticación o tasación por pieza en España.
- Estudios que aíslen el efecto de **ocultar el contacto** sobre la fuga.
- Evidencia de consumidores finales que paguen cuota de búsqueda por adelantado en coleccionismo.
- Precisión de la tasación hedónica en coleccionables de bajo valor (juguetes, peluches).
- Verificación en esta sesión de Vickrey (1961), Milgrom-Weber (1982, salvo citas de terceros) y McAfee (1992).
- Lectura completa de cualquier artículo académico: la red bloqueó nber.org, informs, kellogg y otros.

## 11. Preguntas abiertas

1. ¿Cuántas horas humanas reales cuesta un intento en T1 y T2? Solo un piloto conserje puede medir H_a y p (es la variable más sensible).
2. ¿Pagaría un comprador de T1 una recompensa o cuota de 30–40 € **por adelantado o con depósito**? (A1)
3. ¿Qué responsabilidad asume el intermediario si compra y revende (garantía, REBU, consumo)? ¿Es viable esa vía con menos de 10.000 €? (A6)
4. ¿Es ejecutable en España una cláusula de cola tipo Collecting Cars frente a particulares? (A6)
5. ¿Existe un nicho de T2 (por ejemplo, juguetes vintage o relojes) con tickets de 3.000–10.000 € y suficiente frecuencia de encargos?
6. ¿Qué fracción de búsquedas de T1 se resuelve ya gratis con alertas de Wallapop, eBay o Todocolección? (A2) Esa fracción no se puede cobrar.
7. ¿Desintermedian más o menos los poseedores «dormidos» (no profesionales) que los profesionales? Gu y Zhu encuentran que cada lado se comporta distinto, pero no hay datos para este caso.
