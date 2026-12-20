# Objetos singulares: ¿hay negocio? · Informe v3 (2026-12-20)

Estado: **versión final**. Ha pasado por tres revisiones adversariales independientes: v1 con 30 hallazgos, v2 con 18 y la verificación final con 7. La verificación final dio «APTO CON CORRECCIONES MENORES» y las siete correcciones se han aplicado (`informe/revision-final-v3.md`). Los mapas de correcciones están en `informe/correcciones-*.md`.

Marcas:
- [V] fuente leída, con su fecha;
- [V-ext] visto solo en el extracto del buscador, sin abrir la página; la red de esta sesión bloqueó casi todas las fuentes primarias (ver §8);
- [D] deducido, con el razonamiento;
- [S] supuesto.

Las referencias entre corchetes (A3 §6, F3d-01…) remiten a los informes de `agentes/`, donde están la URL y las fechas.

---

## 1. Conclusión

**La tesis amplia no se sostiene con la evidencia reunida.** La tesis amplia es: cualquier objeto, a cualquier escala de valor, encontrado por agentes de IA, cobrando por cerrar el hueco. Hay que distinguir qué parte del «no» es de fondo y qué parte depende de supuestos sin medir.

### 1.1 Lo que no depende de las cifras supuestas

1. **El canal que despertaría la oferta dormida está restringido, según la lectura de A6, pendiente de consulta legal.**
   - Escribir a particulares que no han anunciado nada es el uso de más riesgo: LSSI art. 21 si escribe una empresa que promociona su servicio, y RGPD arts. 6.1.f y 14 [V-ext/D, A6 §2.1–2.2; A6 lo deja como punto dudoso para un abogado].
   - Meta prohíbe la recogida automatizada sin permiso escrito [V-ext, A6 §2.3].
   - Queda que la oferta venga a la demanda, pero los mecanismos tienen límites:
     - las alertas solo detectan lo ya publicado;
     - el anuncio de «se busca» del comprador lo veta eBay en su política de anuncios sin artículo [V-ext, F3d-03], también Facebook Marketplace según dos guías de terceros [V-ext, F3d], y en Wallapop no está verificado (solo consta en una versión antigua de sus reglas, F3d-01);
     - las tiendas, rastros y empresas de vaciado no ofrecen un servicio de encargos documentado [D, ausencia en la búsqueda, F3d].
   - Ninguno tiene una tasa de éxito medida.
2. **La IA abarata la búsqueda, pero no la confianza ni la responsabilidad.**
   - Buscar con agentes cuesta unos 5 $ en el caso típico, entre 1 y 25 $ según los días de vigilancia [D sobre tarifas V, A3 §6, A5 §4].
   - En verificación y autenticación no se encontró ninguna evaluación independiente; solo hay cifras del fabricante [D, ausencia en la búsqueda, A5, A7].
   - Un sistema de negociación automatizada, que no consta que fuera un LLM, funcionó en compras B2B de suministros estandarizados: Walmart con Pactum, 2021–2023, cifras de Walmart y del proveedor [V-ext, O-05]. En negociación abierta entre particulares no está demostrado; hay preprints que documentan concesiones excesivas de LLM [V-ext, A5].
3. **eBay prohíbe la automatización externa.** Desde el 20-02-2026 prohíbe los agentes «buy-for-me», los bots con LLM y la extracción automatizada sin permiso expreso [V-ext, O-02; versión UK/global, su aplicación a eBay.es no se ha comprobado]. No impide que una persona busque y compre.
4. **Los precedentes van en contra del formato «mercado inverso».**
   - Zaarly cerró su modelo de peticiones en 2013 (su cofundador citó la «certeza de oferta») y la empresa cerró en 2021.
   - CarWoo cerró en 2014 por falta de capital.
   - Etsy Alchemy, una función dentro de Etsy, se retiró [V-ext, A2, O-06].
   - Las listas de deseos que sobreviven están dentro de mercados con catálogo y cobran la transacción: Discogs, 9 % que también se aplica al envío; Cardmarket, 5 % a particulares [V-ext, A2].

### 1.2 Lo que depende de supuestos sin medir

Las cifras salen del modelo de A3, donde **las horas por intento y la tasa de éxito son supuestos** [S, A3 §6]. Las horas de cierre solo cuentan si hay éxito, de modo que las horas esperadas por intento son H_a + p·H_c. El envío lo paga el comprador: el coste externo de 1,71 € en T1 no incluye el envío de 17,10 € (A3-36).

| Tramo | Variante | €/h brutos (A3) | Qué lo decide |
|---|---|---|---|
| < 500 € | Comisión del 20 %, ticket de 80 €, H_a = 1,5 h, H_c = 1 h, p = 0,3 | 1,8 | Horas por caso |
| < 500 € | Comisión del 20 %, ticket de 400 €, mismas horas | 11,7 | Ticket |
| < 500 € | Casi automatizado (H_a = 0,25 h, H_c = 0,5 h), comisión del 20 %, ticket de 200 € | 24,9 | Automatización y volumen |
| < 500 € | Casi automatizado, recompensa fija de 40 € pagada por el comprador | 26,2 | **Volumen**: unos 1.900 intentos al año para 20.000 €; no está medido |
| 500–10.000 € | Comisión del 10 %, ticket de 2.000 € | 5,6 | Ticket |
| 500–10.000 € | Comisión del 10 %, ticket de 5.000 € | 25,0 | Ticket y pericia |
| 500–10.000 € | Mixto: 75 € previos + 8 % al éxito, ticket de 2.000 € | ≈ 17 | Pago por adelantado |
| > 10.000 € | Comisión del 8 %, ticket de 50.000 €, p = 0,25 | 34 | 38 encargos serios al año, reputación y pericia |

[D sobre S, A3 §6.2–6.3]

**De bruto a neto** [D, `calculos/modelo_inventario.py`]. La cuota de autónomos en 2026 es de unos 200 €/mes como mínimo, y de 80 €/mes más el MEI (≈ 88,64 €) con tarifa plana el primer año [V-ext, Wolters Kluwer 2026-05-22 y Bankinter, O-07]. Aplicada a la fila mixta, con el IVA del 21 % incluido en lo que se cobra al consumidor [S: tipo general, sin verificar en el BOE] y 800 h al año, la fila pasa de ≈ 17 €/h brutos a **9–12 €/h netos**. Queda por debajo del criterio orientativo de 15 €/h.

**Lectura** [D]:
- **Menos de 500 €:** el encargo con trabajo humano no cubre las horas. Solo podría hacerlo una variante casi automatizada con volumen alto, cuya demanda no está medida.
- **500 a 10.000 €:** **marginal** [A3 §7]. Con cobro previo y un ticket de 2.000 € no llega a 15 €/h netos. Solo se acerca con tickets de unos 5.000 € y pericia en un nicho.
- **Más de 10.000 €:** la cuenta sale sobre el papel, pero **no para este fundador** [A3 §7]. El hueco ya lo cubren asesores de arte (5–15 %), brókeres de coches (1–5 %) y ventas privadas de casas de subastas, con tarifa negociada y no publicada [V-ext, A2 #15–17], y hay obligaciones de prevención del blanqueo (§2).
- La prima de reventa de la mayoría de juguetes retirados es baja [V-ext, A1-16/18]. Eso mide el precio de mercado, no lo que pagaría quien busca por encontrar el objeto, que no está medido (A3 §9).

### 1.3 Lo que podría sostenerse (hipótesis, no conclusiones)

**(a) Compraventa con inventario en un nicho con catálogo.** Las características, según F3c §7.1 [D]:
1. referencia identificable;
2. necesidad funcional y repetida;
3. oferta que se recupera de forma recurrente;
4. un ticket que cubra la manipulación **y el envío** (el cristal y la porcelana pesan y se rompen);
5. ningún fabricante que sirva la pieza;
6. **escala o comisión baja**: Replacements opera con inventario propio y escala industrial.

El precedente es Replacements, Ltd. (80 M$ según Wikipedia; 147 M$ de volumen bruto en 2025 según ECDB; cifras no conciliadas) [V-ext, O-01]. Según F3c, el nicho funcional se monetiza con inventario y escala o con plataformas, no con un fundador solo que busca por encargo.

**Modelo propio** [D sobre S, `calculos/modelo_inventario.py`]. Supuestos:
- compra al k % de P, **sin proxy**: se da la sensibilidad para 10, 16 y 30 %;
- un 5 % de roturas o merma;
- un 10 % de comisión;
- 3 € de embalaje no repercutido;
- el envío lo paga el comprador;
- 0,25 h por pieza adquirida y 0,3 h por venta;
- s = probabilidad de vender la pieza en 12 meses.

No incluye almacenaje, devoluciones, IVA (REBU) ni la cuota de autónomos.

€/h brutos con compra al 16 %:

| P \ s | 0,2 | 0,4 | 0,6 | 0,8 |
|---|---|---|---|---|
| 15 € | −1,4 | 4,5 | 8,8 | 12,0 |
| 25 € | −1,0 | 9,7 | 17,4 | 23,3 |
| 40 € | −0,4 | 17,5 | 30,4 | 40,2 |
| 80 € | 1,2 | 38,3 | 65,0 | 85,2 |

Comprando al 30 %, con P = 25 € y s = 0,6, baja a 8,9 €/h. Comprando al 10 %, sube a 21,1 €/h (tablas completas en el script).

Escala: con P = 25 €, s = 0,6 y compra al 16 %, ganar 20.000 € brutos al año exige:
- unas 2.670 piezas compradas y 1.600 ventas;
- **unas 1.150 h**, más que las unas 800 h a tiempo parcial (A3 §6.3);
- 11.200 € de compras al año, con unos 5.600 € inmovilizados si la rotación es de unos 6 meses [S];
- unos 4.500 € al año de coste en piezas que no se venden y se acumulan.

[D] Horas al año necesarias para 20.000 € brutos (script; compra al 16 % / al 30 %), frente a unas 800 h a tiempo parcial:

| P \ s | 0,4 | 0,6 | 0,8 |
|---|---|---|---|
| 25 € | 2.056 / no rentable | 1.147 / 2.248 | 860 / 1.269 |
| 40 € | 1.142 / 12.333 | 657 / 1.194 | 498 / 710 |
| 80 € | 523 / 3.083 | 308 / 531 | 235 / 327 |

Con un fundador solo a tiempo parcial y compra al 16 %, el nicho solo cabe en unas 800 h con combinaciones como **P ≥ 40 € y s ≥ 0,6 (≈ 660 h)** o **P ≥ 80 € y s ≥ 0,4 (≈ 520 h)**. Si la compra sale al 30 %, el umbral sube mucho. Son cifras brutas, antes del REBU y de la cuota de autónomos.

Lo que decide es cuántos compradores hay en lista de espera por referencia (que determina s) y a qué precio se compra (k). **Ninguna de las dos variables está medida.** No se encontró un equivalente español de Replacements [D, ausencia en la búsqueda, F3c]. Si las piezas son antigüedades, entra el riesgo de prevención del blanqueo (§2).

**(b) Agrupar demanda nostálgica para reediciones con licencia.**
- Para el peluche concreto es un proyecto puntual: hay que localizar al titular de los derechos y fabricar un mínimo de unas 200–300 unidades [V-ext, F3d].
- Como negocio hay un precedente que escala, **Makeship**: tiradas limitadas de peluches con pedido mínimo por campaña y sin coste para el creador [V-ext, O-03]. Según la revisión, vía Wikipedia, suma 3.200 campañas y 20 M CAD pagados a creadores, sin verificar en origen.
- Makeship trabaja con creadores y propiedad intelectual viva. Aplicarlo a marcas descatalogadas depende de licencias, y eso no se ha estudiado.

**(c) Alternativas no estudiadas** (§1.4).

**Con las dos varas:**
- **Empresa pequeña rentable:** ninguna vía está demostrada. Las menos lejanas son (a) con ticket alto y lista de espera profunda, y el tramo medio con tickets de unos 5.000 € y pericia en un nicho. Las dos dependen de variables sin medir.
- **Empresa escalable:** la evidencia no la respalda para un servicio de búsqueda. (b) y (c) tienen precedentes escalables, pero no se han examinado lo suficiente.

**Qué haría fracasar cualquier vía:**
- que la oferta no aparezca a ritmo suficiente;
- que las horas superen el margen;
- que comprador y vendedor se salten al intermediario en transacciones únicas [D, A3 §4];
- que una plataforma cierre el canal;
- una falsificación en el tramo medio o alto [A7].

### 1.4 Alternativas: estado de la evidencia

| Modelo | Precedente | Estado |
|---|---|---|
| Búsqueda por encargo para particulares | Asesores y brókeres en el tramo medio y alto (A2) | Estudiado: marginal en el tramo medio y fuera del alcance de este fundador en el alto (§1.2) |
| Lista de deseos o mercado con catálogo | Discogs, Cardmarket, BrickLink (A2) | Estudiado: las categorías con catálogo ya tienen agregador dominante (F3c §4) |
| Compraventa con inventario | Replacements (F3c) | Modelado de forma paramétrica (§1.3a), sin datos de demanda |
| Reedición por demanda agrupada | Makeship, Boglins, LEGO Ideas | Examinado por encima (§1.3b) |
| Intermediación transfronteriza (idioma, pago o envío como barrera) | ZenMarket, 300–800 ¥ por artículo; Buyee, 300–500 ¥ por pedido [V-ext, O-08] | **No estudiado.** Muestra que se paga por intermediar objetos baratos cuando hay una barrera real |
| B2B: vender a tiendas, anticuarios o desguaces los contactos de compradores que buscan una referencia | Pago por contacto tipo Thumbtack (A3-24) | **No estudiado.** Choca menos con el RGPD si el destinatario es una persona jurídica; el art. 21 de la LSSI no distingue entre particulares y empresas [D, a verificar] |
| Datos de demanda como producto | — | **No estudiado** |
| Suscripción para profesionales | — | **No estudiado** |

---

## 2. Verificado y supuesto

**Lo que resiste la comprobación externa de las revisiones** (V-ext salvo que se indique, con varias fuentes coincidentes):
- **eBay:** prohibición de agentes publicada el 20-01-2026 y en vigor el 20-02-2026. Una fuente cita una versión de junio de 2026 con la misma cláusula.
- **Reglamento de IA, art. 50:** se aplica desde el 02-08-2026. El reglamento Ómnibus solo aplaza el marcado del 50.2 hasta el 02-12-2026 para sistemas ya comercializados.
- **Comisiones:** Discogs 9 % y Cardmarket 5 % para particulares.
- **Zaarly:** pivote en 2013 por la «certeza de oferta» y cierre en 2021.
- **tau-bench:** con GPT-4o en 2024, la tasa de éxito baja del 61 % en un intento a menos del 25 % si debe acertar 8 veces seguidas. El benchmark ya lo ha sustituido tau²-bench.
- **Replacements, Ltd.:** confirmado el orden de magnitud.
- **Anthropic ([V], páginas leídas; no es V-ext):** definición de agente frente a workflow y la recomendación de empezar por lo simple (19-12-2024); un agente gasta unas 4 veces los tokens de un chat y un multiagente unas 15 veces (13-06-2025).
- **Inyección de instrucciones contra agentes de navegador:** 11,2 % con mitigaciones (ago. 2025) y 1,4 % con salvaguardas mejoradas frente a un atacante adaptativo (nov. 2025, Opus 4.5) [V-ext, O-04]. Los métodos de medida difieren, así que las cifras no son comparables entre sí. Lo que sí muestran es que sigue sin ser cero.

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
| Buscar en la cola larga de webs | **Agente, solo lectura** | Tarea abierta. En búsqueda difícil (BrowseComp) los agentes rondan el 85–93 %, según cifras casi todas autodeclaradas y recogidas en tablas de terceros que no coinciden entre sí. En benchmarks de compra (ShoppingComp) dan el 11–18 %, y en compras sencillas reales (estudio de Visa) el 57 % de media [V-ext, A5]. Son tareas distintas |
| Vigilancia continua | **Software determinista**: alertas nativas revisadas por una persona, o una API oficial donde la haya, más un clasificador barato | Un agente diario costaría unos 30 € al mes por petición, frente a céntimos [D, A4 §4.6]. Las condiciones de uso prohíben la extracción no autorizada [A6] |
| Deduplicar y emparejar anuncios | Flujo con LLM y reglas | F1 ≈ 87 en un benchmark de productos (2024) [V-ext, A5] |
| Evaluar candidatos | LLM propone, **una persona decide** | Coste alto del error; sin autenticación con IA de fiabilidad independiente [A5, A7] |
| Estimar precio | LLM con comparables, **una persona valida** | Sin evaluación de LLM en coleccionables [A5] |
| Contactar con terceros | **Persona**, o borradores del LLM aprobados uno a uno; solo a quien tiene un anuncio activo, por el canal de la plataforma, indicando que se usa IA si escribe la IA | LSSI, RGPD, condiciones de uso y art. 50 del Reglamento de IA [A6] |
| Negociar | **Persona**, o un sistema automatizado dentro de límites fijos en operaciones estandarizadas | Un sistema de negociación automatizada (no consta que fuera un LLM) funcionó en compras B2B de suministros estandarizados, 2021–2023 (Pactum, O-05); entre particulares no está demostrado [V-ext] |
| Cobro, pago y custodia | **Software determinista sobre una pasarela autorizada**; la empresa nunca tiene el dinero de terceros | PSD2 y RDL 19/2018 [V-ext, A6 §2.5] |
| Incidencias | **Persona** | Responsabilidad y reputación |

**Regla de diseño** [D, A4; «trifecta letal» de Willison]: lo que lee anuncios de terceros no envía mensajes ni mueve dinero, y toda acción hacia fuera pasa por un punto de control humano. Aunque la cifra más reciente registrada sea del 1,4 % (nov. 2025, O-04), sigue sin ser cero, y aquí hay dinero de por medio.

---

## 4. Mejores prácticas que aplican y por qué

| Disciplina | Práctica | Fuente | Por qué aplica | Qué la contradice |
|---|---|---|---|---|
| Ingeniería de agentes | Workflow antes que agente; empezar por lo simple | Anthropic 2024 [V] | La mayoría de pasos son repetibles (§3) | Los agentes rinden más en tareas abiertas: se usan solo en los dos pasos de lectura |
| Seguridad | Separar la lectura de contenido no confiable de la acción; punto de control humano antes de lo irreversible | Willison [V-ext]; guía de OpenAI 2025 [V-ext]; Anthropic 2025 [V-ext] | Los anuncios son un vector de inyección | Las cifras publicadas son bajas, pero no comparables entre sí y no nulas |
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

**Lo más incierto no es la tecnología.** Son cuatro preguntas, y ninguna exige software:
1. ¿Hay suficientes compradores por referencia en algún nicho?
2. ¿Aparece la oferta por canales legales a ritmo suficiente?
3. ¿Cuántas horas cuesta cada caso o cada pieza?
4. ¿El comprador paga por adelantado?

**Paso 0. Sin cuenta, sin contactar con nadie y sin datos personales: cabe dentro de los límites de esta fase.**
- Elegir un nicho candidato (§6.2) y 15–20 referencias.
- Durante 4 semanas, buscar a mano en las webs públicas de 2 plataformas sin iniciar sesión. Anotar solo la referencia, el precio, la fecha de alta y la fecha en que el anuncio desaparece; nada del vendedor.
- Así se mide el flujo de oferta ya publicada y qué fracción de búsquedas resolverían gratis las alertas.
- Coste: unas 20–30 h [S].
- Si se quiere usar alertas, hace falta una cuenta propia: eso lo decide el promotor.

**Paso 1. Requiere contactar con personas: lo decide el promotor y conviene una consulta legal previa.**
- Entrevistas sin cobro a 10–15 personas que buscan objetos, por canales donde lo hayan publicado ellas mismas.
- Se mide la disposición a pagar por encontrar, el plazo y el tramo.

**Paso 2. Prueba de campo en un solo nicho, solo si el paso 0 muestra flujo de oferta y el paso 1 muestra disposición a pagar.**
- **Brazo B, lista de espera más compraventa: es el principal**, porque es la vía (a).
  - Una lista pública de referencias buscadas.
  - Compra en nombre propio de piezas para revender a esa lista.
  - Métricas: **venta a 60 días** (no s a 12 meses, que no se puede observar en la prueba) con su intervalo de confianza, margen real por pieza y horas registradas. Con 30 piezas, una tasa de venta del 40 % tiene un margen de unos ±18 puntos [D, según la revisión v2]. Para estimar s hay que mantener el seguimiento hasta 6–12 meses.
- **Brazo A, encargo: solo si el promotor tiene pericia en un nicho del tramo medio** (tickets de unos 3.000–10.000 €).
  - Cobro mixto, todo él cobrado **antes** de revelar el vendedor o el anuncio, por una pasarela autorizada.
  - En nichos de menos de 500 € no se hace: el modelo ya predice que no cubre las horas (§1.2).
- **Criterios de abandono: los fija el promotor antes de empezar.** Orientativos [S]:
  - venta a 60 días < 20 % en el brazo B;
  - menos de 1 de cada 3 interesados paga la cuota previa en el brazo A;
  - menos de 15 €/h netos de la cuota de autónomos.
- **Presupuesto orientativo** [S]:
  - inventario: 30–40 piezas o lotes al precio de compra que dé el paso 0. Si P es unos 40 € y se compra al 16–30 %, son unos 200–500 €;
  - consulta legal: 200–500 €;
  - cuota de autónomos: unos 89 €/mes con tarifa plana [V-ext, O-07];
  - pasarela: un porcentaje por cobro;
  - total del orden de 600–1.300 € más la pasarela, para 2–3 meses.

**Riesgo legal de la prueba: acotado, no nulo, pendiente de consulta** [D, A6]:
- En el brazo B, quien compra en nombre propio y revende es un **vendedor profesional**. Exige darse de alta como autónomo antes de empezar y responder ante los consumidores por la garantía. Además se aplican el REBU y, si hay antigüedades, posiblemente la prevención del blanqueo [sin verificar, A6 §7–9].
- La lista de espera del brazo B trata datos de los compradores. Se aplica el RGPD: base jurídica (consentimiento o contrato), información del art. 13 y conservación mínima. Conviene incluirlo en la consulta legal.
- En el brazo A, si quien escribe promociona un servicio propio, se aplica el art. 21 de la LSSI.
- Nunca se escribe haciéndose pasar por otro.

**Por qué esto y no una plataforma ni agentes.** Prueba las incertidumbres que deciden por poco dinero y empieza por lo que no exige contactar con nadie. Automatizar antes sería optimizar la parte barata. Solo si se superan los criterios tiene sentido construir:
1. fichas de búsqueda indexables;
2. vigilancia con fuentes autorizadas;
3. el agente de identificación de solo lectura.

---

## 6. Decisiones que corresponden al promotor

1. **Ambición** (sin respuesta): con la vara «escalable», el servicio de búsqueda no la cumple. Las vías (b) y (c) habría que estudiarlas aparte.
2. **Nicho y ventaja propia** (sin respuesta). Candidatos de F3c §7.2, todos sin probar:
   - recambios de motos clásicas españolas. F3c-20 no encontró proveedor de reproducción para Derbi, pero la revisión v1 halló uno (Repliclasic, O-09): el hueco es, como mucho, parcial;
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
| Alguien podría cobrar por cerrar el hueco | No demostrado. En el tramo bajo no cubre horas con trabajo humano. En el medio es marginal (≈ 9–12 €/h netos en el caso modelado). En el alto, la cuenta sale solo sobre el papel y no para este fundador. Las vías con más opciones son el inventario con lista de espera y la reedición, ambas sin medir |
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
