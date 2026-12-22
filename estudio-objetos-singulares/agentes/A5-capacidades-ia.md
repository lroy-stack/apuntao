# A5 · L6 — Qué puede hacer la IA hoy con fiabilidad demostrada y cuánto cuesta

Fecha de consulta: 2026-12-20. Ámbito: España/UE. Autor: subagente A5.

## 0. Nota metodológica y limitaciones de acceso (leer primero)

- Solo `platform.claude.com` se pudo leer en directo (WebFetch). OpenAI, Google (ai.google.dev), eBay Developers, Brave, arXiv y otros dominios dieron error de resolución de red en esta sesión. Para esos temas solo dispongo de **resúmenes del buscador web** que enlazan a las páginas, no de la lectura de la página.
- Marcas usadas:
  - **[V]** = leído directamente en la fuente primaria.
  - **[V-b]** = verificado solo mediante resumen del buscador sobre la URL indicada, sin leer la página. Es más débil que [V].
  - **[D]** = deducido, con razonamiento. **[S]** = supuesto.
- Los nombres de modelo (Claude Fable 5.x, Opus 5.5, GPT-5.5, Gemini 3.5 Flash) son los que aparecen en las fuentes; no los he contrastado con memoria.
- No he encontrado ningún benchmark que mida **identificación de objetos singulares/descatalogados** de extremo a extremo. Todo lo que sigue son proxies.

## 1. Resumen (10 líneas)

1. Pocas tareas tienen fiabilidad demostrada para este caso. Ninguna se ha medido sobre objetos singulares o descatalogados; todas son proxies.
2. Búsqueda web profunda: los LLM con herramientas rozan el 85-93 % en BrowseComp según tablas de terceros [V-b]. Son cifras casi todas autodeclaradas. En compra real, ShoppingComp da 11-18 % de acierto a los mejores modelos [V-b], y un estudio de Visa recogido por Fortune (nov. 2026) da 57 % de éxito medio en compras sencillas [V-b].
3. Identificación por foto: ≥95 % con foto limpia y ~69-75 % con fotos defectuosas (estudio CHI 2026, otro dominio) [V-b]. No hay medida para variante/año exacto.
4. Emparejado de anuncios: F1 ≈ 87 en WDC Products con GPT-4o ajustado (2024) [V-b]. Sin cifra de 2025-26 encontrada.
5. Vigilancia: eBay Browse API existe (5.000 llamadas/día por defecto, ampliable con "growth check") [V-b]. Wallapop, Vinted y Facebook Marketplace no tienen API pública de búsqueda; Todocolección: no encontré nada. Lo no oficial es scraping.
6. Tasación: modelos de ML específicos logran ~8 % de error mediano en coches y mejoran a la regresión clásica en arte, pero no hay estudio de relojes ni coleccionables [V-b]. Los LLM no cuentan con evaluación.
7. Autenticación: la única cifra (Entrupy 99,86 %) es del fabricante; no hallé evaluación independiente [V-b]. Más de un tercio de la ropa no pudo autenticarse según el propio informe.
8. Negociación: la evidencia independiente (2025-26) muestra concesiones excesivas, tratos con pérdida y bucles [V-b]. Conviene no dar autonomía de cierre.
9. Coste IA de un caso típico: ~6 USD (rango 3-25 USD) con 30 días de vigilancia, claramente inferior al coste humano de cualquier verificación [D, supuestos en §4]. La IA no es el factor limitante del coste; lo son la verificación humana y el acceso a datos.
10. Ventaja real frente a alertas por palabra clave: normalización de descripciones vagas, multilingüe y triaje. No hay medición de esa ventaja; es deducida.

## 2. Tabla principal

| Tarea | Fiabilidad con fuente | ¿Fabricante o independiente? | Supervisión necesaria | Coste | Ventaja frente a no usar IA |
|---|---|---|---|---|---|
| 1. Identificar objeto por foto/descripción | ≥95 % foto limpia, 69-75 % con defectos (CHI 2026, otro dominio) [V-b]; los VLM quedan por detrás de modelos específicos en tareas de grano fino (FG-BMK) [V-b] | Mixto: estudios académicos independientes, pero sin objetos singulares | Alta: confirmar marca/modelo/variante/año con una persona o con comparación documental | ~0,02-0,06 USD por identificación [D] | Convierte descripción vaga en hipótesis buscables; no sustituye al experto en variantes |
| 2. Emparejar/deduplicar anuncios | F1 87,07 con GPT-4o ajustado en WDC Products (2024) [V-b] | Independiente (académico) | Media-alta: revisión de pares dudosos | Centavos por cientos de pares [D] | Mejor que palabra clave para títulos heterogéneos; sin medición frente a humano |
| 3. Vigilancia de marketplaces | Tarea técnica, no de "precisión". eBay: API oficial con 5.000 llamadas/día [V-b]; resto sin API pública | Documentación del operador | Baja para ejecución; media para triaje | eBay API gratuita (con condiciones); scraping de terceros de pago [V-b] | Cobertura continua frente a búsqueda manual; frente a alertas nativas del marketplace, la ventaja es solo el triaje |
| 4. Estimar precio | MdAPE 7,86 % en coches (LightGBM) [V-b]; arte: mejora sobre hedónico [V-b]; relojes/coleccionables: sin dato | Académico independiente | Alta para piezas raras; el modelo no ve condición, procedencia | Marginal [D] | Rango orientativo rápido a partir de comparables; no sustituye a un tasador en piezas altas |
| 5. Autenticar/detectar falsificación | Entrupy 99,86 % [V-b], >1/3 de ropa no autenticable [V-b]; sin evaluación independiente | **Fabricante** | Muy alta: certificado de experto en piezas de valor | No encontrado | Primer filtro; no es prueba. Cubre sobre todo bolsos, zapatillas y similares, no coleccionismo general |
| 6. Comunicaciones y negociación | Traducción: fuerte pero sin cifra ES↔X independiente reciente; negociación: fallos sistemáticos [V-b] | Independiente (arXiv, no revisado por pares) | Redacción: revisión ligera. Negociación: humano decide y cierra | Despreciable [D] | Velocidad y multilingüe; en negociación, riesgo neto si se automatiza |
| 7. Agentes de búsqueda web | BrowseComp ~85-93 % (tablas de terceros, autodeclarado) [V-b]; ShoppingComp 11-18 % [V-b]; Visa 57 % [V-b] | Mayoría fabricante; ShoppingComp y Visa independientes | Alta: verificar cada hallazgo y enlace | ~0,4 USD por búsqueda profunda de 40 consultas con Sonnet 5.5 [D] | Amplía alcance y ritmo; no garantiza exhaustividad ni ausencia de alucinación |
| 8. Coste de API | Ver §4 | Páginas de precios | n/a | n/a | n/a |

## 3. Detalle por tarea

### 3.1 Identificación de objeto por foto o descripción

- Estudio CHI 2026 (accesibilidad, no coleccionismo): mejor VLM 98 % con imágenes sin problemas, ~75 % con problemas de calidad; GPT cae a 69 % con varios problemas; GPT y Gemini ≥95 % con fotos claras [V-b: https://ics.uci.edu/~sudderth/papers/chi26captioning.pdf]. Es identificación de productos de consumo corriente, no de variantes.
- FG-BMK (arXiv 2504.14988, actualizado abril 2026): 1,01 millones de preguntas; los modelos de visión-lenguaje grandes siguen por detrás de modelos específicos de grano fino [V-b].
- STRESS-FG (EMNLP Findings 2026) advierte de que las precisiones de benchmark pueden sobrestimar la capacidad de anclar atributos finos en la imagen [V-b].
- Búsqueda visual: no encontré ningún estudio independiente de precisión de Google Lens ni de búsqueda inversa de imagen para identificar objetos concretos. Existe un testimonio anecdótico en un foro de Hugging Face de que Gemini y Lens no distinguían un jarrón japonés auténtico de una falsificación [V-b, anécdota].
- **Dónde falla [D]**: variantes que difieren en detalles mínimos (año, taller, pintura, sello), objetos con pocas imágenes en la web, y fotos malas. El efecto del texto previo es grande: en una prueba informal de arte, el modelo se apoyaba en la etiqueta de texto más que en la imagen [V-b, blog, muestra pequeña].
- **Supervisión**: confirmar por un humano o por documentación (catálogo, número de serie) antes de lanzar una búsqueda costosa o aceptar un precio.
- **Ventaja**: convierte una descripción vaga en varias hipótesis buscables. Frente a una persona buscando a mano, ahorra tiempo en la fase de hipótesis; no hay medición.

### 3.2 Emparejamiento y deduplicación de anuncios

- WDC Products es el benchmark específico de emparejamiento de productos. Steiner y Peeters (arXiv 2409.08185, 2024): GPT-4o ajustado en WDC alcanza F1 87,07 (+5,43 sobre sin ajustar); GPT-4o-mini mejora de media 11,72 puntos al ajustarse [V-b].
- Peeters, Steiner y Bizer (arXiv 2310.11244): los mejores LLM, sin ejemplos o con pocos, rinden como modelos preentrenados ajustados con miles de ejemplos [V-b].
- No encontré resultados de WDC Products de 2025-26 con modelos actuales.
- **Dónde falla [D]**: WDC mide productos de catálogo con identificadores; los anuncios de segunda mano con fotos propias y descripciones libres son más ruidosos. F1 ≈ 87 implica ~1 de cada 8 decisiones dudosas.
- **Supervisión**: revisión humana de los pares con confianza baja; nunca fusionar automáticamente anuncios de alto valor.
- **Ventaja**: frente a alertas por palabra clave, toleran sinónimos, idiomas y títulos desordenados [D].

### 3.3 Vigilancia continua (técnico)

- **eBay Browse API**: API oficial para buscar y recuperar artículos con filtros. Límite por defecto 5.000 llamadas/día en los métodos de búsqueda; las Buy APIs requieren licencia adicional; el "Application Growth Check" es gratuito y obligatorio para APIs restringidas en producción o para subir el límite [V-b: https://developer.ebay.com/develop/api/buy/api_call_limits y https://developer.ebay.com/develop/get-started/get-started-on-a-buying-application]. Las Buy APIs se conceden a socios aprobados según el modelo de negocio. Un desarrollador reporta 12 días sin aplicar una subida aprobada de 5.000 a 50.000/día (anécdota, foro eBay) [V-b]. Existe un hilo de la comunidad sobre si una app comprador "buscador de ofertas" encaja en las cláusulas 9.5/8.1.2 de la licencia, sin respuesta localizada [V-b]. La licencia dice que las claves son propiedad de eBay y pueden revocarse [V-b]. No he podido leer el texto de la licencia ni comprobar disponibilidad en eBay.es (cuestión legal, para otro agente).
- **Wallapop**: existe "Wallapop Connect API" oficial, pero es para vendedores profesionales e integradores; exige `client_id` entregado por Wallapop y OAuth 2.0; sirve para publicar, gestionar ventas y webhooks, no para búsqueda pública [V-b: https://developers.wallapop.com/]. Hay clientes y actores de Apify que usan endpoints no documentados [V-b]; su uso lo debe valorar el agente legal.
- **Vinted**: integración Pro solo para vendedores Pro seleccionados, con 4-6 semanas de puesta en marcha [V-b: https://vinted.co.uk/pro/integrations]. Para lectura de anuncios solo hay scrapers de terceros.
- **Facebook Marketplace**: no hay endpoint público de contenido de Marketplace en la Graph API según guías de proveedores de scraping (fuente interesada) [V-b].
- **Todocolección**: no encontré ninguna API pública ni documentación de desarrollador. No puedo afirmar que no exista una privada.
- **Alternativas**: scrapers gestionados (Apify, ScrapingBee, Bright Data) [V-b]; alertas nativas de cada plataforma; acuerdos de socio con la plataforma [D]. Estas rutas tienen riesgo contractual y de estabilidad (fuera de mi alcance).
- **Supervisión**: monitorizar cambios de estructura/bloqueos; revisar los candidatos antes de contactar.
- **Ventaja [D]**: frente a persona a mano, cobertura 24 h y multi-plataforma. Frente a alertas nativas, solo aporta triaje y búsqueda cruzada; las alertas nativas ya cubren la detección básica.

### 3.4 Estimación de precio

- Arte: Aubry, Kräussl, Manso y Spaenjers entrenan una red neuronal con ~1,2 millones de subastas de pintura; sus valoraciones fuera de muestra superan claramente a la regresión hedónica [V-b: Machines and Masterpieces, HAL hal-02896049]. Un artículo posterior (arXiv 2512.23078) encuentra que el error de la estimación de la casa de subastas es difícil de predecir (R² < 0,15, MAE 0,30-0,35 en logaritmos) [V-b].
- Coches usados: mercado polaco con LightGBM, MdAPE 7,86 % y 58,38 % de predicciones en zona objetivo [V-b]. Coches de lujo: error medio ~5 % con CatBoost (métrica distinta) [V-b].
- Relojes y coleccionables: no encontré ningún estudio de precisión. Una fuente periodística (Insurance Journal, feb. 2026) indica que condición, rareza y procedencia siguen valorándose mejor por humanos [V-b].
- **Dónde falla [D]**: piezas con pocas ventas comparables (justo el caso singular), cambios de moda y estado no visible. El error mediano de un mercado líquido (coches) no es extrapolable a piezas únicas.
- **Supervisión**: alta; el sistema debe dar rangos con comparables citados, no cifras únicas.
- **Ventaja [D]**: rapidez de obtener comparables frente a hacerlo a mano.

### 3.5 Autenticación y falsificaciones

- Entrupy: informe 2026 "State of the Fake": 99,86 % de precisión, menos de 60 segundos de media, garantía financiera de un año [V-b: https://www.entrupy.com/report/state-of-the-fake-report-2026/]. Procesó 3.700 millones de USD en bienes en 2025; el 34,85 % de la ropa no pudo autenticarse [V-b: Retail Brew 2026-04-29]. CBS cita 98,86 % (fabricante) [V-b]. El CEO dijo en 2024 que no publican una marca hasta tener >90 % de precisión [V-b: Dell]. Un cofundador dijo en 2021 que los mejores modelos tendrían "80 % o así" [V-b: ACM]. Hay quejas de falsos negativos en Trustpilot (anécdota) [V-b].
- **No encontré evaluación independiente de Entrupy** ni de otros servicios con falsos positivos/negativos medidos.
- **Dónde falla [D]**: cobertura limitada a categorías y marcas concretas (bolsos, calzado, relojes de lujo). No cubre coleccionismo general (cartas, juguetes, arte), que es parte del alcance del estudio. La garantía financiera es un compromiso de pago, no una medida de precisión.
- **Supervisión**: certificado de experto humano para piezas de valor alto.
- **Ventaja**: primer filtro rápido en categorías cubiertas.

### 3.6 Comunicaciones multilingües y negociación

- Traducción: WMT25 no incluyó español en la evaluación humana general; solo en pista de terminología; la clasificación automática y la humana divergen (hunyuan-MT primero en automática, mucho peor en humana) [V-b: https://arxiv.org/html/2508.14909v2]. Un estudio EAMT 2026 de modismos ES→EN muestra que las métricas automáticas no correlacionan con expertos [V-b]. No encontré cifra independiente reciente de calidad ES↔otros idiomas para correspondencia comercial. La capacidad práctica de redacción multilingüe probablemente sea alta [D], pero no tiene medición citable aquí.
- Negociación: preprint arXiv 2604.16472 (abr. 2026; 15.000 negociaciones entre cinco modelos de frontera): aceptan tratos con utilidad negativa, no se retiran cuando no hay ganancia posible y las estrategias complacientes dan menor excedente [V-b]. arXiv 2506.00073 (2025): agentes vendedores aceptan precios por debajo del coste y entran en bucles sin acuerdo [V-b]. TERMS-Bench (2605.13909), AgoraBench (2602.10467) y AgenticPay (2602.06008) señalan que la tasa de cierre oculta los fallos y que la fluidez no basta [V-b]. Ninguno está revisado por pares según los resultados.
- **Supervisión**: redacción, revisión ligera; negociación, que decida y cierre un humano.
- **Ventaja**: frente a no usar IA, tiempo y multilingüe; en negociación, la IA puede perjudicar al cliente si concede.

### 3.7 Agentes que navegan para encontrar cosas

- BrowseComp (OpenAI, 1.266 problemas) fue publicado en abril 2025; el sistema "deep research" de OpenAI marcó 51,5 % en el lanzamiento y estaba entrenado con datos que enseñan este tipo de tareas [V-b: https://arxiv.org/html/2504.12516, https://openai.com/index/browsecomp/].
- Cifras posteriores, todas de agregadores y casi todas autodeclaradas, con inconsistencias entre páginas: GPT-5.5 Pro 90,1 %; GPT-5.4 Pro 89,3 %; Claude Mythos Preview 86,9 %; Gemini 3.1 Pro 85,9 % (cifra de Google DeepMind); Claude Sonnet 5 Thinking 84,7 % (30-jun-2026); Claude Opus 4.8 84,3 % (28-may-2026); una página lista Claude Opus 5 a 93,6 % y otra a 89,0 % con arnés de Perplexity (11-ago-2026) [V-b: llm-stats.com, benchlm.ai, openrouter.ai/benchmarks/browsecomp, datalearner.com, leaderboard.steel.dev]. Las puntuaciones dependen de herramientas, presupuesto de cómputo y arnés [V-b].
- ShoppingComp (arXiv 2511.22978): v1 GPT-5 11,22 %, Gemini 2.5 Flash 3,92 %; v2 (feb. 2026, 145 instancias, 558 escenarios, 35 expertos) GPT-5.2 17,76 %, Gemini-3-Pro 15,82 %; fallo dominante: inferir requisitos implícitos [V-b]. No hallé resultado de Claude ni la cifra humana verificada (un resumen secundario habla de F1 humano ~26 %).
- Estudio Visa (Fortune, 2026-11-05): 22 agentes, 3 productos corrientes; éxito medio ~57 %, mejor 82 %; fallos por comprar el producto equivocado o no proponer nada adecuado [V-b: https://fortune.com/2026/11/05/ai-agents-shopping-ranking-best-agent/]. Los nombres de modelo del artículo no me resultaron fiables.
- **Lectura [D]**: BrowseComp son preguntas con respuesta única y verificable. Encontrar un objeto concreto que quizá no está publicado es otra cosa: no hay garantía de existencia y el agente puede devolver un sustituto plausible.
- **Supervisión**: alta; cada candidato debe verificarse con el enlace y las fotos.
- **Ventaja**: barrido amplio, varios idiomas, ritmo. Para una búsqueda puntual, una persona experta con buenas herramientas puede igualar o superar el resultado en calidad, aunque no en tiempo [D].

### 3.8 Precios (ver §4 para el cálculo)

Detalle en la tabla de hallazgos. Resumen:

- Anthropic (leído en directo, página sin fecha visible, consultada 2026-12-20) [V]: Claude Haiku 5.5 0,10/0,50 USD por millón de tokens (entrada/salida; sube a 0,50/2,50 con prompts >100k); Sonnet 5.5 2/10; Opus 5.5 4/20; Fable 5.2 8/40. Batch −50 %. Lecturas de caché 0,05-0,1× (Sonnet 5.5: 0,10 USD/M). Búsqueda web 10 USD por 1.000 búsquedas más tokens. Web fetch sin coste adicional. Los modelos 4.7 y posteriores generan ~30 % más tokens con el mismo texto.
- OpenAI [V-b]: GPT-5.5 5/30 USD por millón (caché 0,50; batch 2,50/15); GPT-5.5 Pro 30/180; herramienta de búsqueda web 10 USD/1.000 llamadas más tokens. Cifras de agregadores (Developers Digest, The Register); no leí la página oficial.
- Google [V-b]: Gemini 3.5 Flash 1,50/9 USD por millón (agregadores, 9-dic-2026); Gemini 3.1 Pro 2/12 hasta 200k de contexto (Vertex, preview); grounding con Google Search 14 USD/1.000 tras 5.000 gratis al mes. Hay discrepancias entre páginas.
- APIs de búsqueda para agentes [V-b, comparativas de terceros, no oficiales]: Brave ~5 USD/1.000; Exa 7 USD/1.000 (Lite 4, Deep 12); Tavily ~8 USD/1.000 efectivo; Parallel 1-5 USD/1.000.
- Búsqueda visual [V-b]: Google Vision Product Search 4,50 USD/1.000 consultas (primeras 1.000 gratis al mes; página oficial vía buscador); SerpApi Google Lens ~25 USD/1.000 en plan de entrada (de un competidor, no confirmado); TinEye desde 50-200 USD/mes (fuentes contradictorias).

## 4. Estimación de coste de IA por caso

**Caso típico [S]**: un cliente busca una pieza singular; se identifica, se busca activamente, se vigila 30 días y se redactan mensajes. Precios en USD, sin IVA; no convierto a euros por no haber verificado el tipo de cambio.

Supuestos [S]:

| Paso | Supuesto | Cálculo con Sonnet 5.5 (2 / 10 USD por M) |
|---|---|---|
| A. Identificación | 3 llamadas multimodales; 5.000 tokens de entrada y 1.000 de salida cada una | 15.000×2/1e6 = 0,030; 3.000×10/1e6 = 0,030 → **0,06** |
| B. Búsqueda profunda | 40 búsquedas web; 300.000 tokens de entrada acumulada y 30.000 de salida | Búsquedas 40×10/1000 = 0,40; entrada 0,30M×2 = 0,60; salida 0,03M×10 = 0,30 → **1,30** |
| C. Vigilancia 30 días | 4 ejecuciones/día = 120; 5 consultas a API de búsqueda por ejecución (Brave, 5 USD/1.000) = 600 consultas; triaje con Haiku 5.5 de 50 candidatos × 300 tokens = 15.000 tokens/ejecución; 10 % escala a Sonnet | API 600×5/1000 = 3,00; Haiku entrada 1,8M×0,10 = 0,18, salida 0,12M×0,50 = 0,06; Sonnet 0,18M×2 = 0,36 + salida ~0,05 → **~3,65** |
| D. Búsqueda visual | 5 consultas Lens a 25 USD/1.000 | → **0,13** (con Google Vision a 4,50: 0,02) |
| E. Tasación con comparables | 100.000 tokens entrada, 5.000 salida | 0,20 + 0,05 → **0,25** |
| F. Mensajes | 10 mensajes, 2.000 entrada y 500 salida cada uno | 0,04 + 0,05 → **~0,09** |
| **Total** | | **≈ 5,5 USD** |

Sensibilidad:

- **Con Opus 5.5** (4/20) en B y E: B pasa a 0,40 + 1,20 + 0,60 = 2,20 y E a 0,40 + 0,10 = 0,50; total ≈ 7 USD.
- **Caso difícil [S]**: 10× búsquedas profundas (400), 4× tokens, vigilancia con 12 ejecuciones/día y Opus 5.5: B = 400×10/1000 = 4,0 + entrada 1,2M×4 = 4,8 + salida 0,12M×20 = 2,4 → 11,2 USD; vigilancia 360 ejecuciones: API 1.800×5/1000 = 9,0 + LLM ~1,0 → ~10 USD; resto ~1 USD; total ≈ 22-25 USD.
- **Coste no incluido**: acceso a datos de pago (scrapers de terceros), autenticación (Entrupy u otros, precio no encontrado) y, sobre todo, el tiempo humano de verificación, que supera con mucho el coste de IA [D].
- **Lectura [D]**: con estos supuestos el coste de tokens y búsquedas es de unos euros por caso. Aun con un caso difícil queda por debajo de lo que cuesta una hora de persona. La viabilidad del servicio no depende del precio de la IA.
- **Riesgo de precio**: Gemini 3.5 Flash triplica el precio de su antecesor (0,50/3,00 → 1,50/9,00) [V-b: The Decoder] y The Register dice lo mismo de GPT-5.5 respecto a GPT-5.4. La tendencia reciente en estos tres proveedores es al alza, aunque Sonnet 5 quedó en 2/10 en lugar de subir a 3/15 [V].

## 5. Tabla de hallazgos

Fecha de consulta de todos: 2026-12-20. "n/c" = fecha de la fuente no consta en lo recuperado.

| ID | Afirmación | Marca | Fuente | Fecha fuente |
|---|---|---|---|---|
| A5-01 | Anthropic: Haiku 5.5 0,10/0,50; Sonnet 5.5 2/10; Opus 5.5 4/20; Fable 5.2 8/40 USD por M tokens | [V] | https://platform.claude.com/docs/en/about-claude/pricing | n/c (vigente a la consulta) |
| A5-02 | Búsqueda web en API de Claude: 10 USD por 1.000 búsquedas más tokens; web fetch sin coste adicional | [V] | misma | n/c |
| A5-03 | Batch −50 %; lectura de caché 0,025-0,1× según modelo | [V] | misma | n/c |
| A5-04 | Modelos 4.7+ usan tokenizador que produce ~30 % más tokens | [V] | misma | n/c |
| A5-05 | Sonnet 5 se queda en 2/10 (no sube a 3/15 el 1-sep-2026) | [V] | misma | n/c |
| A5-06 | GPT-5.5: 5/30 USD por M; caché 0,50; batch 2,50/15; Pro 30/180 | [V-b] | developers.openai.com/api/docs/pricing; developersdigest.tech; theregister.com (2026-05-08) | 2026-05 |
| A5-07 | Búsqueda web de OpenAI: 10 USD/1.000 llamadas más tokens | [V-b] | https://openai.com/api/pricing/ (fragmento del buscador) | n/c |
| A5-08 | Gemini 3.5 Flash 1,50/9 USD por M (agregadores); 3 Flash era 0,50/3 | [V-b] | anotherwrapper.com; the-decoder.com; simonwillison.net/2026/may/19/gemini-35-flash/ | 2026-05 a 2026-12-09 |
| A5-09 | Gemini grounding con Google Search: 5.000 consultas gratis/mes y luego 14 USD/1.000 | [V-b] | https://ai.google.dev/gemini-api/docs/pricing (fragmento) | n/c |
| A5-10 | Brave ~5 USD/1.000; Exa 7 (Lite 4, Deep 12); Tavily ~8; Parallel 1-5 | [V-b] | resources.rework.com; dupple.com; leanopstech.com (comparativas de terceros; discrepantes) | 2026 |
| A5-11 | Google Vision Product Search: 4,50 USD/1.000 consultas tras 1.000 gratis | [V-b] | https://cloud.google.com/vision/product-search/pricing | n/c |
| A5-12 | SerpApi Lens ~25 USD/1.000 en plan de entrada (cifra de un competidor); TinEye 50-200 USD/mes (fuentes contradictorias) | [V-b] | apiserpent.com; blog.tineye.com | 2026 |
| A5-13 | eBay Browse API: 5.000 llamadas/día; Buy APIs con licencia adicional; Growth Check gratuito y necesario para subir límite | [V-b] | https://developer.ebay.com/develop/api/buy/api_call_limits | n/c |
| A5-14 | Subida eBay 5.000→50.000/día aprobada pero sin aplicar tras 12 días (anécdota) | [V-b] | community.ebay.com (foro) | n/c |
| A5-15 | Wallapop Connect API oficial solo para vendedores profesionales/integradores con client_id | [V-b] | https://developers.wallapop.com/ | n/c |
| A5-16 | Vinted: integración Pro solo para vendedores seleccionados, 4-6 semanas | [V-b] | https://vinted.co.uk/pro/integrations | n/c |
| A5-17 | Facebook Marketplace: sin API pública de contenido según guías de proveedores | [V-b] | mrscraper.com/blog/facebook-marketplace-api-guide | 2026 |
| A5-18 | Todocolección: no se halló API pública | [V-b] (ausencia) | búsqueda sin resultados | n/a |
| A5-19 | WDC Products: GPT-4o ajustado F1 87,07 (+5,43) | [V-b] | https://arxiv.org/html/2409.08185v2 | 2024-09 |
| A5-20 | Mejores LLM en emparejamiento rinden sin o con pocos ejemplos como modelos ajustados con miles | [V-b] | https://arxiv.org/pdf/2310.11244 | 2023-10 |
| A5-21 | Identificación de producto: ≥95 % con foto limpia; 69-75 % con defectos | [V-b] | https://ics.uci.edu/~sudderth/papers/chi26captioning.pdf | 2026 |
| A5-22 | VLM grandes por detrás de modelos específicos en grano fino (FG-BMK) | [V-b] | https://arxiv.org/pdf/2504.14988 | actualizado 2026-04 |
| A5-23 | Precisión de benchmarks de grano fino puede sobrestimar el anclaje a la imagen (STRESS-FG) | [V-b] | https://aclanthology.org/2026.findings-emnlp.2223.pdf | 2026 |
| A5-24 | Coches usados LightGBM MdAPE 7,86 %; lujo CatBoost ~5 % (métrica distinta) | [V-b] | epublications.vu.lt; cris.unibo.it | n/c |
| A5-25 | Arte: red neuronal supera a hedónico; error de estimación de casa difícil de predecir (R² < 0,15) | [V-b] | https://hal-hec.archives-ouvertes.fr/hal-02896049; https://arxiv.org/pdf/2512.23078 | 2020; 2025-12 |
| A5-26 | Entrupy 99,86 %, <60 s, garantía 1 año; 34,85 % de ropa no autenticable | [V-b] (fabricante) | https://www.entrupy.com/report/state-of-the-fake-report-2026/; https://www.retailbrew.com/stories/2026/04/29/up-to-96-of-some-brands-items-fail-authentication-checks | 2026 |
| A5-27 | CEO de Entrupy: no publican marca hasta superar 90 % de precisión; cofundador 2021: "80 % o así" | [V-b] | dell.com/en-ie/perspectives; cacm.acm.org/magazines/2021/5/252167 | 2024; 2021-05 |
| A5-28 | No hay evaluación independiente de Entrupy localizada | [V-b] (ausencia) | búsqueda web | n/a |
| A5-29 | Negociación: modelos de frontera aceptan tratos con pérdida y no se retiran (15.000 negociaciones) | [V-b] | https://arxiv.org/pdf/2604.16472 | 2026-04 |
| A5-30 | Agentes vendedores aceptan precios bajo coste y entran en bucles | [V-b] | https://arxiv.org/html/2506.00073v3 | 2025-05 |
| A5-31 | La tasa de cierre oculta fallos de negociación (TERMS-Bench, AgenticPay) | [V-b] | arxiv.org/pdf/2605.13909; arxiv.org/pdf/2602.06008 | 2026 |
| A5-32 | WMT25: clasificación automática y humana divergen; ES solo en pista de terminología | [V-b] | https://arxiv.org/html/2508.14909v2 | 2025-08 |
| A5-33 | BrowseComp: 1.266 problemas; Deep Research 51,5 % en el lanzamiento | [V-b] | https://openai.com/index/browsecomp/; https://arxiv.org/html/2504.12516 | 2025-04 |
| A5-34 | BrowseComp 2026: GPT-5.5 Pro 90,1 %, Gemini 3.1 Pro 85,9 %, Sonnet 5 84,7 %; tablas inconsistentes | [V-b] (autodeclarado) | https://llm-stats.com/benchmarks/browsecomp; https://benchlm.ai/; https://openrouter.ai/benchmarks/browsecomp | 2026-05 a 2026-10 |
| A5-35 | ShoppingComp: GPT-5 11,22 % (v1); GPT-5.2 17,76 %, Gemini-3-Pro 15,82 % (v2) | [V-b] | https://arxiv.org/abs/2511.22978 | 2025-11; v2 2026-02 |
| A5-36 | Estudio Visa: éxito medio ~57 %, mejor 82 %, en compras sencillas | [V-b] | https://fortune.com/2026/11/05/ai-agents-shopping-ranking-best-agent/ | 2026-11-05 |
| A5-37 | Coste por caso ≈ 5,5 USD (3-25 según supuestos) | [D]/[S] | cálculo §4 | n/a |
| A5-38 | Precio de modelos nuevos al alza (Gemini 3.5 Flash ×3; GPT-5.5 ×2 sobre 5.4) | [V-b] | the-decoder.com; theregister.com | 2026-05 |

## 6. Evidencia contraria (a que la IA cierre el hueco)

- Los benchmarks de navegación alta (BrowseComp 85-93 %) contrastan con ShoppingComp (11-18 %) y Visa (57 %) [A5-34, 35, 36]. Lo primero mide preguntas con respuesta única; lo segundo, encontrar productos reales.
- La autenticación con IA no tiene validación independiente y su propio informe admite que un tercio de la ropa no se puede autenticar [A5-26, 28].
- La negociación autónoma tiende a perder dinero para quien delega [A5-29, 30].
- Los modelos de tasación fiables son específicos de mercados líquidos; la rareza es justo lo que no tienen [A5-24, 25] [D].
- La API oficial utilizable sin permiso especial es solo eBay; el resto exige acuerdo de socio o scraping [A5-13 a 17].
- Los precios de los modelos van al alza [A5-38]; un cambio de precio del ×3 sigue siendo pequeño en nuestro caso (§4) [D].

## 7. Lo que no se encontró

- Cualquier benchmark de identificación de objetos singulares, descatalogados o coleccionables a partir de foto, o de precisión de Google Lens/búsqueda inversa para ello.
- Resultados de WDC Products de 2025-26 con modelos actuales.
- Estudios de tasación automática de relojes, juguetes, cartas o coleccionables; ninguna evaluación de LLM como tasadores.
- Evaluación independiente de Entrupy u otro servicio de autenticación; precio de Entrupy.
- API pública de Todocolección; condiciones actuales de Wallapop para accesos de lectura.
- Texto de la licencia de la API de eBay (límites de uso comercial, intermediación) y disponibilidad en eBay.es.
- Páginas oficiales de precios de OpenAI, Google, Brave, Exa, Tavily, SerpApi y TinEye (no accesibles en esta sesión).
- Cifra independiente reciente de calidad de traducción/redacción ES↔otros idiomas en correspondencia comercial.
- Medición de la ventaja real de la IA frente a alertas por palabra clave o una persona buscando.
- Datos de BrowseComp primarios para 2026: solo agregadores.

## 8. Preguntas abiertas

1. ¿Qué parte de los objetos que se piden existe realmente en anuncios públicos? Si es baja, la tasa de acierto de los agentes importa menos que la de "no existe". Se podría medir con un piloto de 30-50 casos reales.
2. ¿Se concede a un tercero (no vendedor) el acceso a la Browse API de eBay, y con qué límites? Requiere leer la licencia y hacer el Growth Check (cuestión para el agente legal).
3. ¿Se acepta scraping de Wallapop, Vinted y Todocolección, o solo acuerdos de socio?
4. ¿Qué categoría de piezas (peluche vs. 10.000-500.000 €) soporta la autenticación asistida? Para valores altos, el filtro IA no sustituye al peritaje.
5. ¿Qué tasa de error en identificación es tolerable antes de que un humano intervenga? Hace falta definir umbrales y medir en un piloto propio.
6. ¿Cuál es el coste humano por caso (verificación, contacto, peritaje)? Es el verdadero determinante del modelo económico (otros agentes).
7. Con modelos ×2-×3 más caros cada generación, ¿conviene fijar tarifas por caso o repercutir el coste de IA?
