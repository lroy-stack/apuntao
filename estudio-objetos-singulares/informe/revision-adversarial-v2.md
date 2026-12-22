# Revisión adversarial del informe v2 · Objetos singulares

Fecha: 2026-12-20. Revisor independiente, sin participación previa en el estudio ni en la revisión v1.
Objeto: `informe/informe-v2.md`, contrastado con `revision-adversarial-v1.md`, `correcciones-v1-v2.md`, `calculos/modelo_inventario.py`, `agentes/*.md` (A1–A8, F3c, F3d) y `registro/`.

**Método y límites.**
- He ejecutado el script con `python3 -I`. Su salida coincide con la tabla de §1.3a y con las cifras de volumen (1.558 ventas, 2.597 piezas, 10.390 € de compras, 1.117 h).
- He cotejado las siete filas de la tabla de §1.2 con A3 §6.2–6.3. Todas coinciden: 1,8 · 11,7 · 26,2 · 5,6 · 25,0 · ≈17 · 34.
- He hecho cuatro búsquedas externas: Makeship, el 1,4 % de Anthropic, Pactum/Walmart y ZenMarket/Buyee. Las cuatro son **extractos del buscador**: no he abierto ninguna página entera. Un resumen de herramienta no es la fuente primaria.

---

## 1. Comprobación externa de las afirmaciones nuevas de v2

| Afirmación de v2 | Resultado | Matiz que v2 no recoge | Fuente (extracto) |
|---|---|---|---|
| Makeship convierte la demanda agrupada en tiradas de peluches, con pedido mínimo por campaña y sin coste para el creador (§1.3b) | **Confirmada en lo esencial.** Las campañas fijan un mínimo de pedidos y solo se fabrica si se alcanza. El consejero delegado dice que los mínimos han bajado desde 2018 | No he encontrado la cifra de 3.200 campañas ni la de 20 M CAD. v2 ya las da como «sin verificar en origen» | https://toybook.com/?p=600036 ; https://www.richmond-news.com/local-news/vancouver-company-makeship-creators-make-custom-plush-toys-5672821 ; https://blog.makeship.com/programs/makers |
| Inyección contra agentes de navegador: 1,4 % con salvaguardas mejoradas (nov. 2025, Opus 4.5) (§2, §3) | **Confirmada.** Opus 4.5: 8,0 % solo con el modelo, 7,6 % con las salvaguardas antiguas y 1,4 % con las mejoradas, frente a un atacante adaptativo «Best-of-N» de 100 intentos | El 11,2 % de agosto de 2025 se midió con otro método, así que «ha bajado» compara cifras no homogéneas. Según el extracto, hay cifras posteriores (0,5 % en la ficha de Opus 4.8), tampoco comparables | https://www.anthropic.com/research/prompt-injection-defenses ; https://the-decoder.com/opus-5-may-have-solved-browser-based-prompt-injection-the-biggest-security-flaw-haunting-ai-agents/ |
| Walmart con Pactum: la negociación con IA funciona en compras B2B estructuradas y con límites (§1.1.2, §3) | **Confirmada.** Acuerdos con el 68 % de los proveedores, un ahorro medio del 3 % y unos 3 de cada 4 proveedores que prefieren el bot (cifras de 2023) | Se aplicó a suministros no comerciales, como carritos, y no a la mercancía. No consta que fuera un LLM. No hay cifras de 2025–2026 | https://www.engadget.com/walmarts-suppliers-would-rather-negotiate-with-ai-than-a-human-162131831.html ; https://fortune.com/2021/04/27/a-i-startup-pactum-negotiating-software-saving-walmart-money/ |
| ZenMarket y Buyee cobran 300–800 ¥ por artículo (§1.4) | **Confirmada solo para ZenMarket.** Cobra 300, 500 u 800 ¥ por artículo; 800 ¥ en Mercari | Buyee cobra 300 ¥, o 500 ¥ por **pedido** según un tercero (desde el 01-04-2026, sin confirmar en origen). La fila de v2 atribuye el rango de ZenMarket a los dos | https://zenmarket.jp/en/fees.aspx ; https://japanlanded.pages.dev/articles/buyee-vs-zenmarket/ |

---

## 2. Estado de los 30 hallazgos de la revisión v1

| nº | Estado | Por qué |
|---|---|---|
| 1 | Resuelto | El 1,8 €/h sale de §1.1 y pasa a §1.2 como dependiente de [S], con su sensibilidad. Queda un resto en el nuevo n.º 9 |
| 2 | Resuelto | Aparecen los 26,2 €/h y el volumen como lo que decide (§1.2) |
| 3 | Resuelto | Se añade el tramo T2 con tres variantes que coinciden con A3. Cómo se interpreta es el nuevo n.º 2 |
| 4 | **Parcial** | Hay modelo propio y la viabilidad queda como hipótesis. Pero el modelo omite costes y confunde compras anuales con capital (nuevo n.º 5) |
| 5 | **Parcial** | Hay dos brazos y todo se cobra antes de revelar el contacto. Pero el brazo A prueba el encargo en nichos de ticket bajo, donde §1.2 da 1,8–5,8 €/h (nuevo n.º 1). Además, s no se puede medir en 6–8 semanas (nuevo n.º 3) |
| 6 | Resuelto | «Acotado, pero no nulo, y pendiente de consulta», y se precisa quién escribe y quién compra |
| 7 | Resuelto | Recoge las tres lecturas del umbral y el riesgo para (a) |
| 8 | Resuelto | La condición 6 se cita bien. La condición 4 pierde «y envío» (nuevo n.º 15) |
| 9 | Resuelto | eBay queda como razón de automatización, con la salvedad de eBay.es |
| 10 | Resuelto | Cifra fechada y actualizada. Falta advertir de que los métodos no son comparables (nuevo n.º 12) |
| 11 | Resuelto | Se matiza con Pactum. Falta precisar su alcance (nuevo n.º 14) |
| 12 | Resuelto | Makeship aparece como precedente escalable, condicionado a licencias |
| 13 | Resuelto | La intermediación transfronteriza figura como alternativa no estudiada. La cifra de Buyee es imprecisa (nuevo n.º 13) |
| 14 | Resuelto | El reparto de horas pasa a [S] |
| 15 | Resuelto | Se separa el precio de mercado de la disposición a pagar |
| 16 | Resuelto | El «≈ 0» se limita a coleccionables |
| 17 | Resuelto | El hueco en Derbi queda «como mucho parcial». Su única fuente es la revisión, y F3c-20 dice lo contrario (nuevo n.º 8) |
| 18 | Resuelto | Hay tabla de alternativas con su estado. La fila B2B contiene un error legal probable (nuevo n.º 6) |
| 19 | **Parcial** | Se añaden entrevistas y la medición de lo que ya resuelven gratis las alertas. Los €/h netos de cuota de autónomos solo aparecen como métrica: no se estiman en ninguna parte, y eso afecta a la lectura de T2 (nuevo n.º 2) |
| 20 | Resuelto | «Cerraron o pivotaron», y Alchemy aparece como función de Etsy |
| 21 | Resuelto | The Register queda registrado en O-02. Las citas nuevas siguen el mismo patrón sin registrar (nuevo n.º 8) |
| 22 | Resuelto | Da ShoppingComp y Visa y explica que son tareas distintas |
| 23 | Resuelto | «≈ 5 $, de 1 a 25 $». A5 da ≈ 5,5–6 $ y A3 0,7–4,5 $: es coherente |
| 24 | Resuelto | Añade «en productos corrientes, otro dominio» |
| 25 | Resuelto | tau-bench queda fechado |
| 26 | Resuelto | Añade el envío en Discogs y «para particulares» en Cardmarket |
| 27 | Resuelto | Mallorca sale de la recomendación |
| 28 | Resuelto | Presupuesto desglosado y moneda en €. La partida de inventario no cuadra con el modelo (nuevo n.º 4) |
| 29 | Resuelto | Wallapop sale de las razones. Al hacerlo, se cae también la prohibición de eBay y Meta, que sí está documentada (nuevo n.º 10) |
| 30 | **Parcial** | `correcciones-v1-v2.md` dice que las horas «esperadas» están explícitas en §1.2. No lo están: la tabla da «1,5 h por intento + 1 h al cerrar» sin decir que las de cierre solo cuentan en caso de éxito. Tampoco explica que X = 1,71 € excluye el envío de 17,10 € (A3-36), es decir, que lo paga el comprador |

Recuento: **resuelto 26 · parcial 4 (n.º 4, 5, 19 y 30) · no resuelto 0.**

---

## 3. Hallazgos nuevos en v2

| nº | Ubicación | Tipo | Gravedad | Evidencia | Corrección |
|---|---|---|---|---|---|
| 1 | §5, paso 2, brazo A, junto con §6.2 | Salto lógico / incoherencia interna | **Alta** | La prueba se hace «en un solo nicho» de §6.2: vajilla, recambios, piezas de juguete. Son tickets de T1. Para el encargo con trabajo humano en T1, §1.2 da 1,8 €/h con comisión y 5,8 €/h con recompensa fija de 40 € (A3 §6.3). El propio §1.2 dice que en el tramo bajo el encargo «no cubre las horas». F3c §1.9 descarta el encargo para un fundador solo. Tal como está, el brazo A mide algo cuyo resultado negativo ya predice el informe | Hacer el brazo A en un nicho de T2 (2.000–10.000 €) con cobro mixto, que es donde §1.2 lo ve plausible. Si se mantiene en T1, presentarlo como prueba de la variante casi automatizada con recompensa fija y fijar como métrica las horas por intento (≤ 0,25 h) |
| 2 | §7, fila 2 («Sí en el tramo medio/alto con pericia»); §1.4, fila 1 («viable solo en tramo medio/alto»); §1.3 («plausible en el tramo medio»); §1.2, «Lectura» («viable si… paga por adelantado») | Marca que infla la certeza / contradicción con la fuente | **Alta** | A3 §7: «T2: **marginal**» y «T3: sale la cuenta, pero **no para este fundador**». `registro/supuestos.md` S2: «marginal en T2». El modelo mixto da ≈ 17 €/h **brutos**. El criterio de abandono de §5 es de 15 €/h **netos** de cuota de autónomos, y esa cuota no se ha estimado (A3 §10). Con cualquier cuota realista, los ≈ 17 brutos pueden quedar por debajo de 15 netos. El propio §1.2 dice del tramo alto que el hueco «ya lo cubren» asesores y brókeres | Sustituir «Sí» y «viable» por «marginal en T2 y solo sobre el papel; T3 fuera del alcance de este fundador (A3 §7)». Estimar la cuota de autónomos y recalcular la fila mixta en neto |
| 3 | §5, paso 2: «s < 0,4 en el brazo B» en una prueba de 6–8 semanas | Error de método | Media | En el script y en §1.3a, s es la probabilidad de vender la pieza **en 12 meses**. En 6–8 semanas solo se observa la venta a unos 2 meses, que será menor. Con 20–40 piezas, además, el intervalo de confianza de s es muy ancho (con n = 30 y s = 0,4, aproximadamente ±0,18) | Definir la métrica como venta a 60 días y fijar su umbral por separado, o alargar el brazo B. Dar el intervalo junto con s |
| 4 | §5, presupuesto: 600–1.500 € de inventario para 20–40 piezas o lotes | Cifra incoherente con el modelo | Media | Salen 15–75 € de compra por pieza. Con la compra al 16 % de P que supone el modelo, eso equivale a precios de venta de unos 94–470 €, fuera de la tabla (P = 15–80 €). Con P = 25 €, 40 piezas costarían unos 160 € | Alinear el presupuesto con el P del nicho elegido, o explicar por qué se compra a un porcentaje mayor (lotes con piezas no vendibles, por ejemplo) y añadirlo al modelo |
| 5 | §1.3a: «unos 10.400 € de compras al año… Eso supera los recursos supuestos (< 10.000 €)»; `modelo_inventario.py` | Salto lógico / modelo incompleto | Media | (i) 10.400 € es el flujo anual de compras, no el capital: con rotación, el capital inmovilizado es menor, aunque las piezas no vendidas (el 40 %, unas 1.040 al año) se acumulan. La conclusión sobre el capital no se sigue tal cual. La de las horas (1.120 h, frente a unas 800 a tiempo parcial según A3 §6.3) sí se sostiene. (ii) El modelo no incluye almacenaje, roturas, devoluciones, el valor residual del stock no vendido, el REBU ni el IVA, ni la cuota de autónomos. Además, da por hecho que el envío lo paga el comprador. (iii) El 16 % de compra no tiene ninguna fuente, ni siquiera un proxy | Separar flujo y capital (capital ≈ compras de un periodo de rotación más el stock muerto). Añadir al menos roturas y stock no vendido. Marcar el 16 % como [S] sin proxy y dar su sensibilidad (10 %, 16 %, 30 %) |
| 6 | §1.4, fila B2B: «Choca menos con la LSSI porque el destinatario es profesional [D, a verificar]» | Afirmación legal probablemente errónea | Media | El art. 21 de la LSSI no distingue entre destinatarios particulares y empresas. Lo que cambia en B2B es el RGPD, que no protege a las personas jurídicas, aunque sí al empleado identificado. A6 §2.2 no recoge ninguna excepción B2B. (Esta lectura es del revisor; sin acceso al BOE, también es V-ext/D) | Cambiar a «choca menos con el RGPD si el destinatario es una persona jurídica; la LSSI art. 21 se aplica igual [a verificar]» |
| 7 | §5, paso 0: «se puede hacer ya, dentro de los límites de esta fase», con «búsquedas guardadas» en Wallapop, eBay y Todocoleccion | Contradicción con los límites del estudio | Media | `00-plan.md` §6: «Sin contactar personas, publicar, **crear cuentas**, gastar **ni tratar datos personales**». Las búsquedas guardadas y las alertas de Wallapop y eBay exigen tener cuenta. Registrar durante cuatro semanas anuncios con su vendedor y su fecha de venta es tratar datos personales si se guarda el usuario | Precisar el paso 0: búsqueda manual sin cuenta, registrando solo la referencia, el precio y las fechas, sin datos del vendedor. O decir que requiere una decisión del promotor (cuenta propia) |
| 8 | §1.1.2, §1.3b, §1.4, §2, §3 y §6.2: Pactum, ZenMarket/Buyee, la reproducción de piezas Derbi por Repliclasic, el cierre de Zaarly en 2021 y la cita de richmond-news | Trazabilidad | Baja | La línea 11 de v2 dice que las referencias remiten a `agentes/`. Estas afirmaciones solo están en `revision-adversarial-v1.md` y no figuran en `registro/hallazgos.md` (que solo recoge O-01 a O-04). La de Derbi contradice F3c-20 («sin proveedor de reproducción para Derbi») sin decirlo | Registrar O-05 y siguientes con URL y fecha. En §6.2, señalar la discrepancia con F3c-20 |
| 9 | §1.1, título («de fondo, no depende de cómo se ejecute»), puntos 1 y 2 | Marca que infla la certeza | Baja | El punto 1 se apoya en un «punto dudoso que A6 remite a un abogado». El punto 2 incluye «cuántas horas… no se ha medido [S]», que es justo la variable de ejecución. Llamar «de fondo» a algo que es dudoso o supuesto repite en menor grado el hallazgo 1 de v1 | Pasar la línea de horas a §1.2. En el punto 1, decir «restringido según la lectura de A6, pendiente de consulta» |
| 10 | §1.1.1: entre los mecanismos disponibles figura «el "se busca" del propio comprador» | Omisión | Baja | F3d-03 [V-ext]: eBay prohíbe los anuncios «want ads» (política de anuncios sin artículo). Meta no admite publicaciones «in search of» en Marketplace (F3d, según dos guías). Al quitar Wallapop (no verificado) se quitó también lo que sí está documentado | Añadir que el «se busca» está vetado en eBay y en Marketplace, y que en Wallapop no está verificado |
| 11 | §1.1.2: «no hay ninguna fiabilidad independiente publicada… [V-ext]» | Marca | Baja | Es una ausencia en la búsqueda (A5: «no hallé evaluación independiente»), no algo visto en un extracto | Marcar [D, ausencia en la búsqueda] |
| 12 | §2 y §3: «11,2 % (ago. 2025) y 1,4 % (nov. 2025)… Ha bajado» | Comparación no homogénea / cifra desfasada | Baja | El 1,4 % se midió frente a un atacante adaptativo de 100 intentos; el 11,2 %, con otro método. Según el extracto, hay cifras posteriores (0,5 %, Opus 4.8), tampoco comparables | Advertir que los métodos difieren. La regla de diseño no cambia |
| 13 | §1.4: «ZenMarket y Buyee en Japón: 300–800 ¥ por artículo» | Imprecisión | Baja | El rango es de ZenMarket. Buyee cobra 300 ¥, o 500 ¥ por pedido según un tercero (§1 de esta revisión) | «ZenMarket 300–800 ¥ por artículo; Buyee 300–500 ¥ por pedido» |
| 14 | §3, fila «Negociar»: «el LLM dentro de límites fijos… Con límites funciona en B2B (Pactum)» | Extrapolación | Baja | Pactum negoció suministros no comerciales (carritos) con proveedores, con cifras de 2023 de Walmart y del proveedor. No consta que fuera un LLM | «Un sistema de negociación automatizada (no necesariamente LLM) funcionó en compras B2B de suministros estandarizados (2021–2023)» |
| 15 | §1.3a, condición 4: «ticket que cubra la manipulación» | Cita incompleta | Baja | F3c §7.1.4 dice «manipulación **y envío**» y advierte de que el cristal y la porcelana pesan y se rompen. El modelo supone que el envío lo paga el comprador | Restituir «y envío» y hacer explícito en el modelo quién paga el envío |
| 16 | §1.2: fila de T1 automatizado | Selección | Baja | Solo da la variante con recompensa fija (26,2). A3 §6.3 da también la variante con comisión del 20 % y ticket de 200 €, casi automatizada: 24,9 €/h. Muestra que lo que decide es la automatización, no la recompensa fija | Añadir la fila o mencionarla |
| 17 | §5, paso 0: «unas 10 h [S]» | Supuesto poco plausible | Baja | Seguir 30–50 referencias en tres plataformas durante cuatro semanas, anotando las altas, los precios y las ventas, difícilmente baja de 20–30 h | Rehacer la estimación o acotar a menos referencias o plataformas |
| 18 | §2: una lista titulada «todo V-ext» incluye «Anthropic (páginas leídas, [V])» | Incoherencia de marcas | Baja | Esa entrada es [V] (A4-04) y no V-ext | Sacarla de la lista o cambiar el título |

Recuento: **alta 2** (n.º 1–2) · **media 5** (n.º 3–7) · **baja 11** (n.º 8–18). Total: 18.

---

## 4. ¿Se derivan las conclusiones y el «qué construir primero»?

**§1, conclusión principal.** «La tesis amplia no se sostiene» se deriva de la evidencia:
- el canal hacia la oferta dormida está restringido;
- eBay prohíbe la automatización;
- los mercados inversos tienen precedentes adversos;
- en T1, el encargo da cifras que solo mejoran con supuestos no medidos.

La separación entre lo «de fondo» y lo «dependiente de supuestos» es una mejora real, con el resto señalado en el n.º 9.

**§1.3 y §7, lo que podría sostenerse.** Aquí v2 se pasa de optimista en un punto. Califica T2 y T3 como «viable» o «sí» donde A3 dice «marginal» y «no para este fundador» (n.º 2). En cambio, (a) y (b) están bien presentadas como hipótesis.

**§5, qué construir primero.** La lógica general se deriva: medir primero las cuatro incertidumbres, sin software y con criterios fijados antes. Pero el diseño concreto tiene tres fallos que hay que corregir antes de gastar dinero:
- el brazo A se ejecuta en el tramo donde el propio informe predice el fracaso (n.º 1);
- s no se puede medir en el plazo de la prueba (n.º 3);
- el presupuesto de inventario no cuadra con el modelo (n.º 4).

**Límites legales.**
- **Lo que respeta:** el contacto solo a anuncios activos, por el canal de la plataforma; nada de dinero de terceros en cuenta propia; la consulta legal antes del paso 1; no hacerse pasar por otro.
- **Lo que choca:**
  - El paso 0 se presenta como compatible con los límites de la fase, pero exige cuentas y puede tratar datos personales (n.º 7).
  - La fila B2B atribuye a la LSSI una excepción que no tiene (n.º 6).
  - El brazo B convierte al promotor en vendedor profesional. Lo menciona, pero no dice que exige darse de alta como autónomo antes de la prueba. Ese coste no figura en el presupuesto ni en los €/h, y es justo el que el informe no ha estimado.

---

## 5. Veredicto

**Todavía no se puede dar por bueno, aunque está cerca.** v2 resuelve 26 de los 30 hallazgos de v1 y deja 4 a medias. Todas las cifras de §1.2 coinciden con A3 §6.3, y la tabla de §1.3a coincide con el script. Las cuatro afirmaciones externas nuevas se confirman en extractos, con matices menores.

Afirmaciones sin sustento suficiente que impiden aprobarlo:
1. **«Sí en el tramo medio/alto con pericia»** (§7), **«viable»** (§1.4, §1.2) y **«plausible»** (§1.3): contradicen el «marginal» y el «no para este fundador» de A3 §7, y comparan cifras brutas con un criterio neto que no se ha estimado (n.º 2).
2. **El diseño del brazo A** prueba el encargo en nichos de T1, donde §1.2 ya predice entre 1,8 y 5,8 €/h. La recomendación no se deriva del análisis (n.º 1).
3. **«Supera los recursos supuestos» por 10.400 € de compras al año**: confunde el flujo con el capital, en un modelo al que le faltan costes relevantes (n.º 5). La conclusión sobre las horas sí se sostiene.
4. **«Se puede hacer ya, dentro de los límites de esta fase»** (paso 0): incompatible con `00-plan.md` §6 si requiere cuentas (n.º 7).
5. **La ventaja LSSI del modelo B2B** probablemente es errónea (n.º 6).
6. **La métrica s y el presupuesto de inventario** del paso 2 no son medibles ni coherentes con el modelo (n.º 3 y 4).

Los hallazgos de gravedad baja (n.º 8–18) no impiden aprobarlo, pero deberían corregirse en la misma pasada. Sobre todo, hay que registrar las fuentes nuevas en `registro/hallazgos.md` y señalar la discrepancia con F3c-20 sobre Derbi.
