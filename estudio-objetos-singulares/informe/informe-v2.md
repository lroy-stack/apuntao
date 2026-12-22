# Objetos singulares: ¿hay negocio? · Informe v2 (2026-12-20)

Estado: v2 corrige el borrador v1 tras la revisión adversarial (`revision-adversarial-v1.md`, 30 hallazgos). La correspondencia hallazgo → cambio está en `correcciones-v1-v2.md`. Pendiente de una segunda revisión.

Marcas:
- [V] fuente leída, con su fecha;
- [V-ext] visto solo en el extracto del buscador, sin abrir la página; la red de esta sesión bloqueó casi todas las fuentes primarias (ver §8);
- [D] deducido, con el razonamiento;
- [S] supuesto.

Las referencias entre corchetes (A3 §6, F3d-01…) remiten a los informes de `agentes/`, donde están la URL y las fechas.

---

## 1. Conclusión

**La tesis amplia no se sostiene con la evidencia reunida.** La tesis amplia es: cualquier objeto, a cualquier escala de valor, encontrado por agentes de IA, cobrando por cerrar el hueco. Hay que distinguir qué parte del «no» es de fondo y qué parte depende de supuestos sin medir.

### 1.1 Lo que es de fondo (no depende de cómo se ejecute)

1. **El canal que despertaría la oferta dormida está restringido.**
   - Escribir a particulares que no han anunciado nada es el uso de más riesgo legal: LSSI art. 21 si quien escribe es una empresa que promociona su servicio, y RGPD arts. 6.1.f y 14 por tratar sus datos [V-ext/D, A6 §2.1–2.2; punto dudoso que A6 remite a un abogado].
   - Meta prohíbe la recogida automatizada de datos sin permiso escrito [V-ext, A6 §2.3].
   - Lo que queda es que la oferta venga a la demanda. Los mecanismos disponibles (alertas, tiendas, rastros, el «se busca» del propio comprador) detectan la oferta ya publicada o dependen de terceros, y no tienen tasa de éxito medida [V-ext/D, F3d].
2. **La IA abarata la búsqueda, pero no la confianza ni la responsabilidad.**
   - Buscar con agentes cuesta unos 5 $ en el caso típico, con un rango de 1 a 25 $ según cuántos días se vigile [D sobre tarifas V, A3 §6, A5 §4].
   - En verificación y autenticación no hay ninguna fiabilidad independiente publicada; las únicas cifras son del fabricante [V-ext, A5, A7].
   - La negociación con IA funciona en compras entre empresas estructuradas y con límites fijados por personas: Walmart con Pactum, con cifras del proveedor [V-ext, revisión adversarial n.º 11]. En negociación abierta entre particulares no está demostrada, y hay preprints que documentan concesiones excesivas [V-ext, A5].
   - Cuántas horas se van en cada paso no se ha medido [S].
3. **Además, eBay prohíbe la automatización externa.** Desde el 20-02-2026, su acuerdo de usuario prohíbe los agentes «buy-for-me», los bots con LLM y la extracción automatizada sin permiso expreso [V-ext, varias fuentes coincidentes; versión UK/global, su aplicación a eBay.es no se ha comprobado]. Esto no impide que una persona busque y compre, pero cierra la vía de automatizar sobre esa plataforma.
4. **Los precedentes van en contra del formato «mercado inverso».**
   - Zaarly cerró su modelo de peticiones en 2013; su cofundador lo atribuyó a la «certeza de oferta», y la empresa cerró en 2021.
   - CarWoo cerró en 2014 por falta de capital.
   - Etsy Alchemy, una función dentro de Etsy, fue retirada [V-ext, A2; confirmado por la revisión].
   - Las listas de deseos que sobreviven están dentro de mercados con catálogo y cobran la transacción, no la búsqueda: Discogs 9 % (también sobre el envío) y Cardmarket 5 % para particulares [V-ext, A2; confirmado].

### 1.2 Lo que depende de supuestos sin medir

Las cifras de rentabilidad salen de un modelo de A3 en el que **las horas por intento y la tasa de éxito son supuestos** [S, A3 §6]. El propio modelo indica que las horas pesan más que la tasa de éxito. Resultados por tramo:

| Tramo | Variante | €/h (supuestos de A3) | Qué lo decide |
|---|---|---|---|
| < 500 € | Comisión del 20 % sobre 80 €, 1,5 h por intento + 1 h al cerrar, éxito 30 % | 1,8 | Horas por caso |
| < 500 € | Comisión del 20 % sobre 400 €, mismas horas | 11,7 | Ticket |
| < 500 € | Casi automatizado (0,25 h + 0,5 h), recompensa fija de 40 € pagada por el comprador, éxito 30 % | **26,2** | **Volumen**: unos 1.900 intentos y 570 éxitos al año para 20.000 €. No se ha medido si existe esa demanda |
| 500–10.000 € | Comisión del 10 %, ticket de 2.000 € | 5,6 | Ticket |
| 500–10.000 € | Comisión del 10 %, ticket de 5.000 € | 25,0 | Ticket y pericia |
| 500–10.000 € | Mixto: 75 € por adelantado + 8 % al éxito, ticket de 2.000 € | ≈ 17, casi con independencia del éxito | Que el comprador acepte pagar por adelantado |
| > 10.000 € | Comisión del 8 %, ticket de 50.000 €, éxito 25 % | 34 | 38 encargos serios al año, reputación y pericia |

Fuente de toda la tabla: A3 §6.2–6.3 [D sobre S]. Estas cifras son brutas: no descuentan la cuota de autónomos ni el IVA, que no se buscaron (A3 §10).

**Lectura** [D]:
- En el tramo bajo, buscar por encargo con trabajo humano no cubre las horas. Solo podría hacerlo una variante casi automatizada con volumen alto, cuya demanda no está medida.
- En el tramo medio, el servicio es viable si el ticket ronda los 5.000 € o si el comprador paga por adelantado, y además se necesita pericia en un nicho.
- En el tramo alto, la cuenta sale sobre el papel, pero el hueco ya lo cubren asesores (5–15 %), ventas privadas de casas de subastas y brókeres (1–5 %) [V-ext, A2 #15–17]. A eso se añaden obligaciones de prevención del blanqueo (ver §2).
- La prima de reventa de la mayoría de juguetes retirados es baja [V-ext, A1-16/18]. Pero eso mide el precio de mercado, **no lo que pagaría quien busca por encontrarlo**, que no se ha medido (A3 §9). El caso de partida es justo de este tipo.

### 1.3 Lo que podría sostenerse (hipótesis, no conclusiones)

**(a) Compraventa con inventario en un nicho con catálogo.** F3c §7.1 da estas características [D]:
1. referencia identificable;
2. necesidad funcional y repetida;
3. oferta que se recupera de forma recurrente;
4. ticket que cubra la manipulación;
5. ningún fabricante que sirva ya la pieza;
6. **escala o comisión baja**: Replacements opera con inventario propio y escala industrial.

El precedente es Replacements, Ltd. (EE. UU.): ingresos de 80 M$ según Wikipedia y 147 M$ de volumen bruto en 2025 según ECDB, cifras no conciliadas [V-ext, O-01, F3c §2]. No es un servicio de búsqueda por encargo: F3c concluye que el nicho funcional se monetiza con inventario y escala o con plataformas, **no con un fundador solo que busca por encargo**.

Para comprobar si encaja con los recursos supuestos he hecho un **modelo propio**: `calculos/modelo_inventario.py` [D sobre S]. Supuestos:
- precio por pieza P;
- compra al 16 % de P, en lotes;
- comisión del 10 %;
- 3 € de embalaje no repercutido;
- 0,25 h por pieza adquirida y 0,3 h por venta;
- s = probabilidad de vender la pieza en 12 meses.

| P \ s | 0,2 | 0,4 | 0,6 | 0,8 |
|---|---|---|---|---|
| 15 € | −1,0 | 4,9 | 9,1 | 12,2 |
| 25 € | −0,3 | 10,3 | 17,9 | 23,7 |
| 40 € | 0,6 | 18,4 | 31,2 | 40,8 |
| 80 € | 3,2 | 40,0 | 66,5 | 86,5 |

(€/h brutos.)

Con P = 25 € y s = 0,6, ganar 20.000 € al año exige unas **1.560 ventas, unas 2.600 piezas compradas, unos 10.400 € de compras al año y unas 1.120 h**. Eso supera los recursos supuestos (tiempo parcial, < 10.000 €).

[D] El nicho solo encaja con un fundador solo si el ticket por pieza es alto (≥ 40 €) o si la venta es casi segura. Eso depende de cuántos compradores hay en lista de espera por referencia. **Esa es la variable que decide, y no está medida.**

En España no se encontró ningún equivalente de Replacements [V-ext, ausencia en la búsqueda, F3c]. Si las piezas son antigüedades, entran además las obligaciones de prevención del blanqueo (§2).

**(b) Agrupar demanda nostálgica para reediciones con licencia.**
- Para el peluche concreto, es un proyecto puntual: hace falta localizar al titular de los derechos y fabricar un mínimo de unas 200–300 unidades [V-ext, F3d].
- Como negocio sí hay un precedente que escala: **Makeship**, que convierte la demanda agrupada en tiradas limitadas de peluches con un pedido mínimo por campaña, sin coste para el creador [V-ext, toybook, richmond-news, blog de Makeship; 3.200 campañas y 20 M CAD pagados a creadores según la revisión, vía Wikipedia, sin verificar en origen].
- Makeship trabaja con creadores y propiedad intelectual viva. Aplicarlo a marcas descatalogadas depende de conseguir licencias, y eso no se ha estudiado.

**(c) Alternativas no estudiadas a fondo** (§1.4).

**Con las dos varas:**
- **Empresa pequeña rentable:** plausible en el tramo medio con pericia y cobro previo (A3), o en (a) con ticket alto y lista de espera profunda. Ninguna de las dos está medida.
- **Empresa escalable:** la evidencia no la respalda para el servicio de búsqueda. (b) y (c) son vías con precedente escalable que no se han examinado lo suficiente para afirmar nada.

**Qué haría fracasar cualquiera de las vías:**
- que la oferta no aparezca a ritmo suficiente;
- que las horas por caso superen el margen;
- que comprador y vendedor se salten al intermediario en transacciones únicas [D, A3 §4];
- que una plataforma cierre el canal;
- una falsificación en el tramo medio o alto [A7].

### 1.4 Alternativas: estado de la evidencia

| Modelo | Precedente | Estado en este estudio |
|---|---|---|
| Búsqueda por encargo para particulares | Asesores y brókeres en tramo medio/alto (A2) | Estudiado: viable solo en tramo medio/alto con pericia (§1.2) |
| Lista de deseos o mercado con catálogo | Discogs, Cardmarket, BrickLink (A2) | Estudiado: las categorías con catálogo ya tienen agregador dominante (F3c §4) |
| Compraventa con inventario | Replacements (F3c) | Modelado de forma paramétrica (§1.3a); sin datos de demanda |
| Reedición por demanda agrupada | Makeship, Boglins, LEGO Ideas | Examinado por encima (§1.3b) |
| Intermediación transfronteriza (el idioma, el pago o el envío como barrera) | ZenMarket y Buyee en Japón: 300–800 ¥ por artículo [V-ext, revisión n.º 13] | **No estudiado.** Muestra que se paga por intermediar objetos baratos cuando hay una barrera real |
| B2B: vender a tiendas, anticuarios o desguaces los contactos de compradores que buscan una referencia | Pago por contacto tipo Thumbtack (A3-24) | **No estudiado.** Choca menos con la LSSI porque el destinatario es profesional [D, a verificar] |
| Datos de demanda como producto | — | **No estudiado** |
| Suscripción para profesionales | — | **No estudiado** |

---

## 2. Verificado y supuesto

**Lo que resiste la comprobación externa de la revisión** (todo V-ext, varias fuentes coincidentes):
- **eBay:** prohibición de agentes publicada el 20-01-2026 y en vigor el 20-02-2026. Una fuente cita una versión de junio de 2026 con la misma cláusula.
- **Reglamento de IA, art. 50:** se aplica desde el 02-08-2026. El reglamento Ómnibus solo aplaza el marcado del 50.2 hasta el 02-12-2026 para sistemas ya comercializados.
- **Comisiones:** Discogs 9 % y Cardmarket 5 % para particulares.
- **Zaarly:** pivote en 2013 por la «certeza de oferta» y cierre en 2021.
- **tau-bench:** con GPT-4o en 2024, la tasa de éxito baja del 61 % en un intento a menos del 25 % si debe acertar 8 veces seguidas. El benchmark ya lo ha sustituido tau²-bench.
- **Replacements, Ltd.:** confirmado el orden de magnitud.
- **Anthropic (páginas leídas, [V]):** definición de agente frente a workflow y la recomendación de empezar por lo simple (19-12-2024); un agente gasta unas 4 veces los tokens de un chat y un multiagente unas 15 veces (13-06-2025).
- **Inyección de instrucciones contra agentes de navegador:** 11,2 % con mitigaciones (ago. 2025) y 1,4 % con salvaguardas mejoradas (nov. 2025, Opus 4.5) [V-ext, https://www.anthropic.com/research/prompt-injection-defenses]. Ha bajado, pero no es cero.

**No resuelto: el umbral de la Ley 10/2010, art. 2.1.r** (comercio e intermediación de arte y antigüedades). Hay tres lecturas:
- A6 deduce que no hay umbral;
- Economist & Jurist da 10.000 € por operación;
- la guía Chambers 2026 da 1.000 €.

Sin el BOE no se puede decidir. Afecta al tramo alto y a (a) si las piezas son antigüedades.

**No verificado:**
- que Wallapop prohíba hoy los anuncios de «busco o compro»: solo consta en una versión antigua [F3d-01];
- patrimonio histórico, CITES, fiscalidad (REBU) y contrato de mediación (A6 §7–9).

**Supuestos sin dato:**
- frecuencia de búsquedas de objetos concretos;
- tasa de éxito al localizarlos: el único proxy, 484 de 1.000 en r/tipofmytongue, mide identificar, no localizar, y no tiene fecha ni método [A1-04];
- qué parte de los hogares no sabe lo que tiene;
- horas por caso;
- disposición a pagar por encontrar, frente al precio de mercado;
- compradores por referencia en un nicho;
- qué fracción de búsquedas ya resuelven gratis las alertas;
- demanda española en los nichos candidatos.

---

## 3. Qué es «agéntico» aquí y qué hace cada parte

**Definición operativa** [D, a partir de Anthropic 2024 V y Google 2024 V-ext]. Un paso es agéntico si cumple tres condiciones:
1. el número y el orden de las llamadas a herramientas no se conocen de antemano;
2. el modelo decide la siguiente acción según lo que observa;
3. el modelo decide cuándo terminar.

Si falta alguna de las dos primeras, es un flujo con LLM. Si no hace falta lenguaje ni juicio, es software determinista.

**Veredicto** [D, A4]. Es sobre todo un flujo automatizado con dos pasos agénticos de solo lectura. Llamarlo «sistema agéntico» exagera su naturaleza y su coste.

| Paso | Quién | Por qué |
|---|---|---|
| Aclarar la petición | Flujo con LLM y confirmación del cliente | Variabilidad moderada; el error es barato si el cliente confirma |
| Identificar el objeto exacto | **Agente, solo lectura** | Número de búsquedas impredecible. No hay benchmark para objetos descatalogados. En productos corrientes, en otro dominio, la identificación supera el 95 % con foto limpia y baja al 69–75 % con fotos defectuosas [V-ext, A5] |
| Buscar en la cola larga de webs | **Agente, solo lectura** | Tarea abierta. En búsqueda difícil (BrowseComp) los agentes rondan el 85–93 %. En benchmarks de compra (ShoppingComp) dan el 11–18 %, y en compras sencillas reales (estudio de Visa) el 57 % de media [V-ext, A5]. Son tareas distintas |
| Vigilancia continua | **Software determinista**: alertas nativas revisadas por una persona, o una API oficial donde la haya, más un clasificador barato | Un agente diario costaría unos 30 € al mes por petición, frente a céntimos [D, A4 §4.6]. Las condiciones de uso prohíben la extracción no autorizada [A6] |
| Deduplicar y emparejar anuncios | Flujo con LLM y reglas | F1 ≈ 87 en un benchmark de productos (2024) [V-ext, A5] |
| Evaluar candidatos | LLM propone, **una persona decide** | Coste alto del error; sin autenticación con IA de fiabilidad independiente [A5, A7] |
| Estimar precio | LLM con comparables, **una persona valida** | Sin evaluación de LLM en coleccionables [A5] |
| Contactar con terceros | **Persona**, o borradores del LLM aprobados uno a uno; solo a quien tiene un anuncio activo, por el canal de la plataforma, indicando que se usa IA si escribe la IA | LSSI, RGPD, condiciones de uso y art. 50 del Reglamento de IA [A6] |
| Negociar | **Persona**, o el LLM dentro de límites fijos en operaciones estandarizadas | Con límites funciona en B2B (Pactum); en negociación abierta entre particulares no está demostrado [V-ext] |
| Cobro, pago y custodia | **Software determinista sobre una pasarela autorizada**; la empresa nunca tiene el dinero de terceros | PSD2 y RDL 19/2018 [V-ext, A6 §2.5] |
| Incidencias | **Persona** | Responsabilidad y reputación |

**Regla de diseño** [D, A4; «trifecta letal» de Willison]: lo que lee anuncios de terceros no envía mensajes ni mueve dinero, y toda acción hacia fuera pasa por un punto de control humano. Aunque la inyección haya bajado al 1–1,4 %, sigue siendo un riesgo real con dinero de por medio.

---

## 4. Mejores prácticas que aplican y por qué

| Disciplina | Práctica | Fuente | Por qué aplica | Qué la contradice |
|---|---|---|---|---|
| Ingeniería de agentes | Workflow antes que agente; empezar por lo simple | Anthropic 2024 [V] | La mayoría de pasos son repetibles (§3) | Los agentes rinden más en tareas abiertas: se usan solo en los dos pasos de lectura |
| Seguridad | Separar la lectura de contenido no confiable de la acción; punto de control humano antes de lo irreversible | Willison [V-ext]; guía de OpenAI 2025 [V-ext]; Anthropic 2025 [V-ext] | Los anuncios son un vector de inyección | La tasa de inyección baja con cada modelo, pero no a cero |
| Evaluación | Medir la fiabilidad repetida sobre casos propios antes de automatizar | tau-bench 2024 [V-ext] | El éxito de un intento se desploma al repetir | No hay cifras recientes de fiabilidad repetida [A4] |
| Validación | Hipótesis explícitas con **criterios de abandono fijados antes** | Camuffo et al. 2020 y réplica SMJ 2024 [V-ext] | El efecto probado es abandonar a tiempo | Felin et al.; Boddington y Kavadias [V-ext] |
| Producto | Prueba manual **anotando horas por caso** | Savoia; casos concierge [V-ext, A8] | Sin horas medidas, la prueba engaña | Sin costes de concierge documentados [A8] |
| Mercados de dos caras | Cobrar al lado poco elástico (comprador) y subvencionar al elástico (vendedor) | Rochet y Tirole 2003 [V-ext] | El comprador emocional paga; el poseedor no sabe lo que vale | — |
| Desintermediación | Cobrar **antes** de revelar el contacto, cláusula de cola, o comprar y revender | Gu y Zhu 2021, Thumbtack, búsqueda de directivos [V-ext, A3] | En una transacción única la tentación de saltarse al intermediario es máxima | Evidencia mezclada [A3] |
| Pagos | Pasarela autorizada con custodia; nunca dinero de terceros en cuenta propia | A6 §2.5; custodia 0,6–3,3 % [V-ext, A7] | Licencia de pago y fraude | — |
| Datos personales | Recoger solo lo necesario, evaluación de interés legítimo documentada, informar en el primer contacto | CEPD 28/2024 [V-ext]; AEPD [V-ext] | Cualquier contacto con particulares | — |
| Confianza (tramo medio/alto) | Custodia, autenticación y procedencia (Art Loss Register ≈ 100 € por búsqueda; ID-Art de Interpol gratis) | A7 [V-ext] | La reputación sola da un efecto modesto (8,1 %) e inflado | — |
| Impacto ambiental | No usarlo como argumento para coleccionables | A8 | Sustitución ≈ 0 en coleccionables [D]; en piezas funcionales (recambios, vajilla) podría haber ahorro medible, sin medir [A8] | Vinted mide 39–76 % de sustitución en ropa [V-ext] |

---

## 5. Qué construir primero

**Lo más incierto** no es la tecnología. Son cuatro preguntas:
1. ¿Hay suficientes compradores por referencia en algún nicho?
2. ¿Aparece la oferta por canales legales a ritmo suficiente?
3. ¿Cuántas horas cuesta cada caso?
4. ¿El comprador paga por adelantado?

Las cuatro deciden cualquiera de las vías (§1.2–1.3) y ninguna exige software.

**Paso 0. Sin contactar con nadie: se puede hacer ya, dentro de los límites de esta fase.**
- Elegir 1–2 nichos candidatos (§6.2) y 30–50 referencias.
- Durante 4 semanas, con búsquedas guardadas manuales en Wallapop, eBay y Todocoleccion, contar los anuncios nuevos por referencia, su precio y cuánto tardan en venderse.
- Así se mide el flujo de oferta ya publicada y qué fracción de búsquedas resolverían gratis las alertas.
- Coste: tiempo, unas 10 h [S].

**Paso 1. Requiere contactar con personas: decide el promotor y conviene pasar antes por un abogado.**
Entrevistas sin cobrar a 10–15 personas que buscan objetos, por canales donde lo hayan publicado ellas mismas. Se mide la disposición a pagar por encontrar (no el precio de mercado), el plazo y el tramo.

**Paso 2. Prueba de campo de 6–8 semanas en un solo nicho**, con dos brazos medidos por separado:
- **Brazo A, encargo.** 10–15 encargos. **Todo el cobro se hace antes de revelar al comprador el vendedor o el anuncio**: cuota previa y éxito, por una pasarela autorizada. Si no, la comisión de éxito queda expuesta a que se salten al intermediario.
- **Brazo B, lista de espera más compraventa.** Lista pública de referencias buscadas en el nicho y compra en nombre propio de 20–40 piezas o lotes para revender a la lista. Se mide la tasa de venta s y el margen real.
- **Métricas fijadas antes de empezar:**
  - tasa de éxito a 60 días;
  - horas registradas por caso o pieza;
  - €/h netos de cuota de autónomos;
  - porcentaje de interesados que pagan la cuota previa;
  - s en el brazo B.
- **Criterios de abandono: los fija el promotor antes de empezar.** Orientativos [S]:
  - éxito < 25 % a 60 días en el brazo A;
  - menos de 1 de cada 3 interesados paga la cuota previa;
  - s < 0,4 en el brazo B;
  - menos de 15 €/h netos.
- **Presupuesto orientativo** [S]:
  - compra de inventario, 600–1.500 €;
  - consulta legal, 200–500 €;
  - pasarela, un porcentaje por cobro;
  - total < 2.500 €.

**Riesgo legal de la prueba: acotado, pero no nulo, y pendiente de consulta** [D, A6]:
- en el brazo A, quien escribe actúa por cuenta del comprador; si promociona un servicio propio, se aplica el art. 21 de la LSSI;
- en el brazo B, quien compra en nombre propio es vendedor profesional ante consumidores: garantía, REBU y posiblemente prevención del blanqueo si hay antigüedades (sin verificar, A6 §7–9);
- nunca se escribe haciéndose pasar por otro.

**Por qué esto y no una plataforma o agentes.** Prueba las cuatro incertidumbres por menos de 2.500 € [S] y separa las dos vías plausibles. Automatizar antes optimizaría la parte barata. Solo si se superan los criterios tiene sentido construir:
1. fichas de búsqueda indexables;
2. la vigilancia con fuentes autorizadas;
3. el agente de identificación de solo lectura.

---

## 6. Decisiones que corresponden al promotor

1. **Ambición** (sin respuesta): con la vara «escalable», el servicio de búsqueda no la cumple. Las vías (b) y (c) habría que estudiarlas aparte.
2. **Nicho y ventaja propia** (sin respuesta). Candidatos de F3c §7.2, todos sin probar:
   - recambios de motos clásicas españolas: hay proveedores de reproducción, incluso de Derbi (Repliclasic), así que el hueco es como mucho parcial;
   - piezas sueltas de vajilla y cristalería descatalogadas en España y la UE;
   - recambios usados de electrodomésticos antiguos;
   - piezas de juguete y modelismo;
   - repuestos de relojes para talleres.

   El conocimiento propio del nicho pesa más que la tecnología.
3. Si se hace el paso 0, que no requiere contactar con nadie.
4. Si se pasa a los pasos 1–2, con presupuesto, plazo, criterios de abandono y una consulta legal previa.
5. Si se estudian a fondo las alternativas no examinadas (§1.4): reedición con licencia, intermediación transfronteriza y B2B.
6. Si se habilitan los dominios de fuentes primarias para reverificar lo marcado V-ext antes de comprometer dinero (`registro/fase2-reevaluacion.md` §4).

---

## 7. Respuesta a las hipótesis de partida

| Hipótesis del promotor | Veredicto |
|---|---|
| Hay demanda con dinero detrás a cualquier escala | Hay demanda, pero falta medir cuánto se paga por encontrar; en el tramo alto ya está servida |
| Alguien podría cobrar por cerrar el hueco | Sí en el tramo medio/alto con pericia; en el bajo solo con volumen alto sin medir o con inventario y lista de espera |
| La IA puede hacer buena parte de encontrar y conectar | Puede encontrar e identificar, que es la parte barata; conectar, verificar y negociar siguen siendo humanos o supervisados |
| Daría segunda vida a objetos y ahorraría recursos | Segunda vida sí; ahorro medible no en coleccionables, posible en piezas funcionales, sin medir |
| No sería un marketplace corriente | Los mercados inversos fracasaron; lo que funciona se parece a un mercado con catálogo, a un inventario o a la agrupación de demanda |

---

## 8. Limitaciones

- La red de la sesión bloqueó BOE, EUR-Lex, AEPD, INE, Reddit, arXiv, OpenAI, eBay, Wallapop y otras fuentes. La mayoría de la evidencia es V-ext.
- Varios subagentes agotaron el cupo de búsquedas.
- No se pudo muestrear r/HelpMeFind.
- Se desconoce el caso de partida.
- Patrimonio histórico, CITES, fiscalidad y contrato de mediación quedaron sin verificar.
- Las alternativas de §1.4 marcadas «no estudiado» no se han investigado.
