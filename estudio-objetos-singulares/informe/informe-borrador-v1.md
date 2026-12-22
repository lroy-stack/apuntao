# Objetos singulares: ¿hay negocio? · Informe (borrador v1, 2026-12-20)

Estado: **BORRADOR PENDIENTE DE REVISIÓN ADVERSARIAL**. No da por bueno nada hasta pasar la fase 5.

Marcas:
- [V] fuente leída, con fecha;
- [V-ext] visto solo en el extracto del buscador, sin abrir la página. La red de esta sesión bloqueó casi todas las fuentes primarias (ver §7);
- [D] deducido, con el razonamiento;
- [S] supuesto.

Las referencias entre corchetes, como A3 §6 o F3d-01, remiten a los informes de `agentes/`, donde están la URL y las fechas.

---

## 1. Conclusión

**Tal como está planteada, la idea no se sostiene como negocio.** La idea es: cualquier objeto, a cualquier escala de valor, encontrado por agentes de IA, cobrando por cerrar el hueco. Hay cinco razones estructurales, no de ejecución:

1. **En objetos baratos (< 500 €), lo que se gana por caso no paga las horas.**
   - Con una comisión del 20 % sobre un ticket de 80 € unas 1,8 h de trabajo humano por intento y un 30 % de éxito, salen unos 1,8 €/h [D, A3 §6; horas y tasa de éxito son S].
   - Solo mejora con casi todo automatizado y una tarifa fija pagada por el comprador. Ganar 20.000 €/año exigiría unos 1.900 intentos al año [D, A3 §6], un volumen de demanda que no se ha podido medir [A1].
   - Además, la prima alta por nostalgia es la excepción: la mayoría de los juguetes retirados se revende por poco [V-ext, A1-16, A1-18].
2. **En piezas caras (> 10.000 €), el hueco ya está cubierto y exige lo que no se tiene.** Hay asesores de arte (5–15 %), ventas privadas de casas de subastas y brókeres de coches (1–5 %) [V-ext, A2 #15–17]. Para entrar hacen falta pericia, reputación y cumplir la prevención de blanqueo [V-ext, A6 §1.4]. Sobre el papel la cuenta sale (unos 34 €/h con un ticket de 50.000 €, comisión del 8 % y éxito del 25 %), pero solo con un flujo de encargos que un recién llegado no tiene [D, A3].
3. **El canal que despertaría la oferta dormida está cerrado o restringido.**
   - Escribir a particulares que no han anunciado nada es el uso de más riesgo, por la LSSI art. 21 y el RGPD arts. 6.1.f y 14 [V-ext/D, A6 §2.1–2.2].
   - eBay prohíbe desde el 20-02-2026 los agentes «buy-for-me», los bots con LLM y la extracción automatizada sin permiso expreso. Lo confirman varias fuentes de prensa sectorial [V-ext: ecommercebytes 2026-01-21; theregister 2026-01-22; valueaddedresource].
   - Meta prohíbe la recogida automatizada sin permiso escrito [V-ext, A6 §2.3].
   - Wallapop prohibía, al menos en una versión anterior de sus reglas, los anuncios cuya única finalidad es buscar («compro, busco»). La versión vigente no se ha verificado [V-ext, F3d-01].
4. **La IA abarata la parte que ya era barata.**
   - Buscar con agentes cuesta del orden de 1 a 6 $ por caso [D sobre tarifas V, A3 §6 y A5 §4].
   - Las horas se van en verificar, negociar, gestionar la logística y generar confianza, donde la IA no tiene fiabilidad demostrada. Su autenticación solo tiene cifras del propio fabricante, y en negociación hace concesiones excesivas [V-ext, A5].
5. **Los precedentes apuntan en contra del formato.**
   - Los mercados inversos independientes murieron: Zaarly (su cofundador atribuyó el problema a la «certeza de oferta»), CarWoo y Etsy Alchemy [V-ext, A2].
   - Las listas de deseos que sobreviven lo hacen dentro de mercados con catálogo estandarizado, cobrando la transacción y no la búsqueda: Discogs (9 %), Cardmarket (5 %), BrickLink, AbeBooks [V-ext, A2].

**Lo que podría sostenerse, con condiciones.** Es un negocio mucho más estrecho que el de partida.

- **(a) Un nicho con estas seis características** [D, F3c §7.1]:
  1. referencia identificable (patrón, número de pieza);
  2. demanda funcional y repetida (completar, reparar), no nostálgica y única;
  3. oferta que se puede recuperar una y otra vez (herencias, desguaces, remanentes);
  4. un ticket por pieza que cubra la manipulación;
  5. ningún fabricante que sirva ya la pieza;
  6. ningún agregador dominante.

  El precedente es Replacements, Ltd. (vajilla descatalogada, EE. UU.): decenas de millones de dólares de ingresos según agregadores no conciliados, con inventario propio y décadas de acumulación [V-ext, O-01, F3c §2]. No se ha encontrado ningún nicho en España que cumpla las seis condiciones de forma verificada. Los candidatos son hipótesis (§6).
- **(b) Para el caso concreto del peluche, la salida más plausible no es buscar originales, sino agrupar demanda para una reedición con licencia.** Hay precedentes: Boglins reunió 1.714 mecenas en Kickstarter y LEGO Ideas exige 10.000 apoyos [V-ext, F3d]. Exige localizar al titular de los derechos y fabricar un mínimo de unas 200–300 unidades [V-ext, F3d]. Es un proyecto puntual, no un negocio que escale [D].

**Con las dos varas de medida:**
- **Empresa pequeña rentable:** posible solo en (a), con pericia propia en el nicho y con un modelo de cuota previa más éxito, o comprando para revender [D, A3 §8].
- **Empresa escalable:** no hay evidencia que la sostenga. La única forma escalable es un mercado de listas de deseos con catálogo, que compite con Wallapop, eBay, Todocoleccion y los agregadores verticales ya existentes [D, A3, A2].

**Qué la haría fracasar incluso en el nicho:**
- que la oferta no aparezca a un ritmo suficiente, que es lo más incierto y no está medido;
- que las horas por caso superen el margen;
- que las partes se salten al intermediario en transacciones únicas [D, A3 §4];
- una plataforma que cierre el canal;
- una falsificación que destruya la confianza en el tramo medio o alto [A7].

---

## 2. Verificado y supuesto

### Lo más sólido (aun con la salvedad V-ext)
- Definiciones de agente y workflow, y la recomendación de empezar por lo más simple: Anthropic, «Building effective agents», 19-12-2024 [V, página leída].
- Un agente consume unas 4 veces los tokens de un chat y un sistema multiagente unas 15 veces: Anthropic, 13-06-2025 [V].
- La inyección de instrucciones contra un agente de navegador sigue teniendo éxito en el 11,2 % de los casos con mitigaciones [V, A4 §3].
- Prohibición de agentes de IA en eBay desde el 20-02-2026 [V-ext, varias fuentes coincidentes].
- La Ley 10/2010 art. 2.1.r incluye a quien comercia profesionalmente con arte o antigüedades y a sus intermediarios [V-ext, BOE consolidado y SEPBLAC vía buscador]. **El umbral de 10.000 € por operación solo aparece en una fuente secundaria (Economist & Jurist): está sin verificar.**
- El Reglamento de IA art. 50 (transparencia) se aplica desde el 02-08-2026 [V-ext, fuentes secundarias, A6 §2.10].
- Los mercados inversos independientes cerraron o pivotaron (Zaarly 2013, CarWoo 2014) [V-ext, A2].

### Lo que sigue siendo supuesto
- Frecuencia real de búsquedas de objetos concretos, en cualquier tramo: **no existe dato** [A1].
- Tasa de éxito al localizar un objeto concreto y poco conocido: **no existe dato**. El único proxy, 484 de 1.000 en r/tipofmytongue, mide identificar, no localizar, y no tiene fecha ni método [V-ext, A1-04].
- Qué parte de los hogares guarda objetos sin saber lo que valen: **no existe dato**. Solo hay encuestas de plataformas sobre objetos sin uso [V-ext, A1-22].
- Horas humanas por caso: supuestas en todo el modelo económico [S, A3 §6].
- Demanda española en los nichos candidatos: **no medida** [F3c].
- Ingresos y rentabilidad de Replacements, Ltd. a escala pequeña: **no verificados** [F3c §2.2].

---

## 3. Qué es «agéntico» aquí y qué hace cada parte

**Definición operativa** [D, a partir de Anthropic 2024 V y Google 2024 V-ext]. Un paso es agéntico si se cumplen tres condiciones:
1. el número y el orden de las llamadas a herramientas no se conocen de antemano;
2. el modelo decide la siguiente acción según lo que observa;
3. el modelo decide cuándo ha terminado.

Si falta alguna de las dos primeras, es un flujo con LLM. Si no hace falta lenguaje ni juicio, es software determinista.

**Veredicto** [D, A4]. Este problema es sobre todo un flujo automatizado con dos pasos agénticos, y los dos solo leen. Llamarlo «sistema agéntico» exagera su naturaleza y su coste.

| Paso | Quién | Por qué |
|---|---|---|
| Aclarar la petición | Flujo con LLM y confirmación del cliente | Variabilidad moderada; el error es barato si el cliente confirma |
| Identificar el objeto exacto (fabricante, año, variante) | **Agente, solo lectura** | El número de búsquedas es impredecible. No hay benchmark para objetos descatalogados; con foto limpia, la identificación general supera el 95 % y con fotos malas baja al 69–75 % [V-ext, A5] |
| Buscar en la cola larga de webs | **Agente, solo lectura** | Tarea abierta. Los benchmarks de búsqueda difícil rondan el 85–93 %, pero en compra real bajan al 11–18 % (ShoppingComp) [V-ext, A5] |
| Vigilancia continua | **Software determinista**: alertas nativas o API oficial (eBay Browse API) y un clasificador barato | Repetitivo; un agente diario cuesta unos 30 $/mes por petición frente a céntimos [D, A4]. Extraer datos saltándose las condiciones de uso está prohibido [A6] |
| Deduplicar y emparejar anuncios | Flujo con LLM y reglas | F1 ≈ 87 en un benchmark de productos (2024) [V-ext, A5] |
| Evaluar candidatos (¿es el mismo objeto?, ¿estado?, ¿autenticidad?) | LLM propone, **persona decide** | Coste alto del error; no hay autenticación con IA de fiabilidad independiente [A5, A7] |
| Estimar precio | LLM con comparables, **persona valida** | Sin evaluación de LLM en tasación de coleccionables [A5] |
| Contactar con terceros | **Persona**, o mensajes redactados por el LLM y aprobados uno a uno, solo a quien tiene un anuncio activo y por el canal de la plataforma | LSSI, RGPD y condiciones de uso; art. 50 del Reglamento de IA si escribe la IA [A6] |
| Negociar | **Persona** | Los LLM conceden de más y cierran tratos con pérdida [V-ext, A5]; Project Vend [V, A4] |
| Cobro, pago y custodia | **Software determinista sobre una pasarela autorizada**; la empresa nunca toca el dinero | PSD2 y el RDL 19/2018 exigen licencia salvo excepciones estrechas [V-ext, A6 §2.5] |
| Incidencias y disputas | **Persona** | Responsabilidad y reputación |

**Regla de diseño que sale de esto** [D, A4, la «trifecta letal» de Willison]. Los componentes que leen anuncios de terceros (contenido no confiable) no pueden enviar mensajes ni mover dinero. Toda acción hacia fuera pasa por un punto de control humano.

---

## 4. Mejores prácticas que aplican y por qué

| Disciplina | Práctica | Fuente | Por qué aplica aquí | Qué la contradice |
|---|---|---|---|---|
| Ingeniería de agentes | Empezar por lo más simple: workflow antes que agente | Anthropic 2024 [V] | La mayoría de pasos son repetibles (§3) | Los agentes rinden más en tareas abiertas: se usan solo en los dos pasos de lectura |
| Seguridad | Separar lectura de contenido no confiable y acción; punto de control humano antes de acciones irreversibles | Willison [V-ext]; OpenAI guía 2025 [V-ext]; Anthropic 11,2 % [V] | Los anuncios de terceros son un vector de inyección | — |
| Evaluación | Medir la fiabilidad repetida (pass^k) sobre casos propios antes de automatizar | tau-bench [V-ext] | El éxito de una vez se desploma al repetir (61 % → < 25 %) | No hay cifras recientes de pass^k [A4] |
| Validación de empresa | Hipótesis explícitas con **criterios de abandono fijados antes** | Camuffo et al. 2020; réplica SMJ 2024 [V-ext] | El efecto probado es abandonar a tiempo, que es lo que necesita un fundador con < 10.000 € | Felin et al., y Boddington y Kavadias: sirve poco para generar ideas y depende de señales observables [V-ext] |
| Producto | Concierge manual **anotando horas por caso** desde el primer encargo | Savoia; casos concierge [V-ext, A8] | Este negocio ya es un concierge; sin medir horas, el test engaña | No hay costes documentados de concierge que dejaron de escalar [A8] |
| Mercados de dos caras | Cobrar al lado poco elástico (comprador) y subvencionar al elástico (vendedor dormido) | Rochet y Tirole 2003 [V-ext] | El comprador emocional paga; el poseedor no sabe que tiene valor | — |
| Desintermediación | Cobrar antes de revelar el contacto, cláusula de cola o comprar y revender | Gu y Zhu 2021; Thumbtack; búsqueda de directivos [V-ext, A3] | En transacciones únicas el incentivo a saltarse al intermediario es máximo | Evidencia empírica mezclada [A3] |
| Pagos | Pasarela autorizada con custodia (escrow); nunca dinero de terceros en cuenta propia | A6 §2.5; escrow 0,6–3,3 % [V-ext, A7] | Evita la licencia de entidad de pago y el fraude de pago | — |
| Datos personales | Recoger solo lo necesario, evaluación documentada del interés legítimo, informar en el primer contacto, sin perfiles | CEPD Dictamen 28/2024 [V-ext]; AEPD [V-ext] | Cualquier contacto con particulares | — |
| Confianza (tramo medio y alto) | Custodia del pago, autenticación y comprobación de procedencia (Art Loss Register, unos 100 € por búsqueda; ID-Art de Interpol, gratis) | A7 [V-ext] | La reputación sola da un efecto modesto (8,1 %) e inflado (≈ 99 % positivas) | — |
| Impacto | No usar el ahorro ambiental como argumento | A8 | La sustitución de una compra nueva por un coleccionable es ≈ 0 [D] | Vinted mide un 39–76 % de sustitución, pero en ropa [V-ext] |

---

## 5. Qué construir primero

**Lo más incierto que decide todo** no es la tecnología, sino tres cosas:
- si en un nicho concreto aparece oferta a ritmo suficiente por canales legales;
- cuántas horas cuesta cada caso;
- si el comprador paga **por adelantado**.

**Unidad mínima recomendada** [D]: una prueba manual (concierge) de 6–8 semanas, en un solo nicho, con 10–20 encargos reales.

- **Sin software nuevo**: una hoja de cálculo, alertas nativas de Wallapop y eBay revisadas por una persona, y un LLM de uso general para identificar y redactar.
- **Cobro**: una cuota previa pequeña y no reembolsable, más un éxito fijo, pagados por el comprador. Mide la disposición real a pagar, no la declarada.
- **Sin custodia de dinero**: el comprador paga al vendedor por los envíos protegidos de la plataforma o en mano.
- **Sin contacto en frío**: solo se escribe a quien tiene un anuncio activo, por el canal de la plataforma, como comprador identificado. Además, acuerdos con 2–3 tiendas de segunda mano, rastreros o empresas de vaciado de Mallorca, que no tienen hoy un servicio de encargos documentado [V-ext, F3d].
- **Métricas fijadas antes**: tasa de éxito a 60 días, horas por caso (registradas), margen por hora y porcentaje de compradores que pagan la cuota previa.
- **Criterios de abandono, a fijar por el promotor antes de empezar**. Propuesta orientativa [S]: éxito < 25 % a 60 días, margen < 15 €/h, o menos de 1 de cada 3 interesados paga la cuota previa.

**Por qué esto y no una plataforma o agentes:**
- prueba la incertidumbre principal por < 500 € y sin riesgo legal relevante, si se respetan los límites anteriores;
- automatizar antes de saber si la oferta aparece optimiza la parte barata.

Solo si los criterios se superan tiene sentido construir:
1. fichas de búsqueda indexables;
2. vigilancia con API oficial;
3. el agente de identificación de solo lectura.

**Importante:** esta prueba implica contactar con personas y cobrar dinero, así que queda **fuera de los límites de esta fase** y es una decisión del promotor (§6). Antes de cobrar conviene una consulta breve con un abogado sobre la LSSI, el RGPD y la fiscalidad de la actividad.

**Paso previo sin contacto con nadie** (posible ya): elegir el nicho y medir durante 4 semanas, solo con búsquedas guardadas y conteo manual, cuántos anuncios aparecen por referencia en Wallapop, eBay y Todocoleccion. Es una señal barata del flujo de oferta ya publicada.

---

## 6. Decisiones que corresponden al promotor

1. **Ambición** (P1, sin respuesta): con la vara «escalable» la conclusión es «no»; con la vara «pequeña rentable» es «quizá, en un nicho».
2. **Nicho y ventaja propia** (P4, sin respuesta). Candidatos sin probar, sacados de F3c §7.2:
   - recambios de motos clásicas españolas (con un posible hueco en Derbi);
   - piezas sueltas de vajilla y cristalería descatalogadas en España y la UE (no se encontró equivalente español de Replacements);
   - recambios usados de electrodomésticos antiguos;
   - piezas de juguete y modelismo;
   - repuestos de relojes para talleres.

   Elegir uno donde el promotor tenga conocimiento o contactos pesa más que la tecnología.
3. Si se pasa a la prueba de campo (§5), que implica contactar con personas y cobrar, con qué presupuesto, en qué plazo y con qué criterios de abandono.
4. Si se explora la reedición del peluche como proyecto aparte, empezando por localizar al titular de los derechos.
5. Si se habilitan los dominios de fuentes primarias para reverificar lo marcado V-ext antes de decidir con dinero (lista en `registro/fase2-reevaluacion.md` §4).
6. Una consulta legal antes de cualquier contacto con terceros o de cobrar.

---

## 7. Limitaciones del estudio

- La red de la sesión bloqueó BOE, EUR-Lex, AEPD, INE, Reddit, arXiv, OpenAI, eBay, Wallapop y otras. La mayoría de la evidencia es V-ext. Se pidió habilitar los dominios; el servicio rechazó crear el entorno y el promotor no los ha habilitado a mano.
- Varios subagentes agotaron el cupo de búsquedas.
- No se pudo muestrear r/HelpMeFind.
- No se conoce el caso de partida (isla y objeto), así que no se ha podido medir.
- Los puntos de patrimonio histórico, CITES, fiscalidad (REBU) y contrato de mediación quedaron sin verificar (A6 §7–9).
