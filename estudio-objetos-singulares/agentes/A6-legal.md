# A6 · Línea L7: límites legales, contractuales y éticos (España y UE)

Fecha de consulta de todas las fuentes: 2026-12-20. No es asesoramiento jurídico.

**Advertencia de método (léase antes que nada).** En esta sesión no se pudo abrir directamente BOE, EUR-Lex, CURIA, AEPD, CEPD, SEPBLAC ni AEAT (la red del entorno bloqueó esos dominios) y el cupo de búsquedas se agotó a mitad del trabajo. Por eso:
- [V] significa aquí: confirmado en el extracto que el buscador devolvió de la página oficial o de una fuente secundaria identificada, no tras leer el texto consolidado completo. Cuando la fuente es secundaria (despacho, prensa, blog jurídico) se indica «(sec.)».
- Los puntos 7 (patrimonio y CITES), 8 (fiscalidad), 9 (mediación y consumo) y parte del 11 no pudieron verificarse. Se dan como [S] o [D] con el artículo que hay que comprobar. No deben usarse para decidir sin pasar por el BOE.

---

## 1. Resumen

Los cinco límites que más condicionan el negocio:

1. **Condiciones de uso de las plataformas.** Meta prohíbe el acceso automatizado sin permiso previo. Desde febrero de 2026, eBay prohíbe también los agentes y bots de IA sin permiso expreso y solo deja usar el contacto de otro usuario para una transacción de eBay. En la UE el TJUE (Ryanair, C‑30/14) admite que estas cláusulas sean exigibles por contrato. El riesgo real es que cierren la cuenta, demanden por incumplimiento contractual o expulsen al usuario. Esto afecta al núcleo del modelo, que es buscar y contactar con agentes. [V]
2. **Contactar a particulares.** Escribir por mensajería para *proponer un negocio propio* puede ser «comunicación comercial» no solicitada (art. 21 LSSI). Además, es un tratamiento de datos que exige ponderar el interés legítimo e informar conforme al art. 14 RGPD. Que el dato sea público no saca el tratamiento del RGPD. [V]/[D]
3. **Manejar dinero de terceros.** Cobrar al comprador y pagar al vendedor es, en principio, un servicio de pago que exige licencia. La exclusión de agente comercial solo vale si el intermediario tiene margen real para negociar o cerrar en nombre de *una sola* parte. La vía segura es usar una pasarela autorizada con *escrow* o cuentas segregadas. [V]/[D]
4. **Blanqueo en T3.** Quien comercia de forma profesional con objetos de arte o antigüedades, o hace de intermediario, es sujeto obligado de la Ley 10/2010 (art. 2.1.r, tras el RDL 7/2021), con todo el régimen de diligencia debida. Desde el 10‑07‑2027 se aplica el AMLR (UE 2024/1624). Los pagos en efectivo de 1.000 € o más están prohibidos si interviene un empresario. [V]
5. **Patrimonio histórico, CITES y responsabilidad por autenticidad en T3.** Exportar bienes antiguos exige permiso. El marfil y otras especies protegidas exigen certificados. Si se compra para revender, el promotor responde como vendedor ante consumidores. [S]/[D]: no verificado en esta sesión.

Consecuencia práctica [D]: en T1 el modelo choca sobre todo con el punto 1. En T2 encaja como mediador que no toca el dinero. T3 exige estructura de sujeto obligado AML, una pasarela regulada y asesoría de patrimonio.

---

## 2. Análisis por punto

### 2.1 Datos personales al buscar y contactar a particulares

- **Que los datos sean públicos no saca el tratamiento del RGPD.** En un criterio jurídico de noviembre de 2025 sobre una herramienta de *data scraping* que analizaba comentarios en redes, la AEPD consideró que recopilar datos personales es tratamiento aunque estén en abierto. La resolución era recurrible. [V] https://www.aepd.es/informes-y-resoluciones/criterios-juridicos-aepd/herramientas-data-scraping-para-evaluacion-de-tendencias (extracto del buscador; no se pudo leer el número de procedimiento ni la sanción).
- **Base jurídica.** La única viable para una empresa que localiza vendedores es el interés legítimo (art. 6.1.f RGPD), con la prueba de tres pasos: interés legítimo, necesidad y ponderación. El CEPD, en su Dictamen 28/2024 de 17‑12‑2024, admite el interés legítimo en contextos de *scraping* y propone medidas atenuantes: limitar categorías, no recoger de sitios cuyas condiciones se oponen al *scraping* y respetar robots.txt. También anuncia directrices específicas sobre *scraping*, que no se ha confirmado que estén publicadas. [V] https://edpb.europa.eu/system/files/2024-12/edpb_opinion_202428_ai-models_en.pdf
- La CNIL publicó en enero de 2026 una ficha sobre *scraping* con base en el interés legítimo. Es otra autoridad y sirve solo como apoyo. [V] (sec.) https://www.cnil.fr/en/legal-basis-legitimate-interests-focus-sheet-open-source-models
- **Aplicación al caso** [D]: buscar un objeto concreto y guardar solo el anuncio, el seudónimo y el canal de contacto de la plataforma (recogida selectiva) pondera mucho mejor que rastrear perfiles en masa. El CEPD distingue entre la recogida masiva indiscriminada, que no es razonable, y la selectiva. Hay que hacer y documentar una evaluación del interés legítimo, minimizar datos, fijar plazos cortos de conservación y no hacer perfiles.
- **Deber de informar (art. 14 RGPD)** [D]: si los datos no se obtienen del interesado, hay que informarle a más tardar en la primera comunicación (art. 14.3.b). El primer mensaje debe identificar al responsable, explicar la finalidad y la base jurídica, y remitir a una política con los derechos, incluido el de oposición (art. 21 RGPD). LOPDGDD art. 11: información por capas. Todo esto es [S] en cuanto al texto literal, que no se pudo releer.
- **Decisiones automatizadas** [D]: si el agente decide solo a quién contactar o qué ofrecer, no hay en principio efectos jurídicos significativos en el sentido del art. 22 RGPD. Sí los habría si el sistema perfila al vendedor para explotar su desconocimiento (véase el punto 11).

### 2.2 Comunicaciones comerciales no solicitadas (LSSI art. 21)

- El art. 21.1 LSSI prohíbe enviar comunicaciones publicitarias o promocionales por correo electrónico u otro medio de comunicación electrónica equivalente sin solicitud o autorización expresa previa. La excepción del 21.2 cubre a clientes con relación contractual previa y productos similares. La AEPD lo aplica a WhatsApp y a WhatsApp Business dirigido a clientes potenciales. Es infracción leve (art. 38.4.d LSSI). Consta una multa de 5.000 € por envíos reiterados. [V] https://www.aepd.es/documento/a-00008-2019.pdf y otras resoluciones A/2014‑2019 listadas por el buscador; la multa de 5.000 € es (sec.) economistjurist.es.
- Definición de «comunicación comercial» (Anexo, letra f, LSSI): toda comunicación destinada a promocionar, directa o indirectamente, la imagen o los bienes o servicios de quien ejerce una actividad comercial o profesional. [V] (sec.: vlex y otros que la citan; no leído en el BOE).
- **¿Es comunicación comercial escribir a un particular para proponerle vender?** No se encontró ninguna resolución de la AEPD sobre un mensaje individual que ofrece *comprar* algo. [D]:
  - Si el mensaje lo envía el propio comprador final, es un particular y responde a un anuncio de venta, se acerca más a una respuesta a una oferta pública que a publicidad. Hay solicitud implícita: el anunciante invita a que le escriban.
  - Si el mensaje lo envía una empresa intermediaria que se presenta y ofrece su servicio («le busco comprador», «cobro comisión»), promociona los servicios de quien ejerce una actividad, así que entra en la definición y el art. 21 aplica.
  - Si se escribe a alguien que **no** ha anunciado nada (por ejemplo, se detectó en una foto de una red social que tiene el objeto), el riesgo es máximo: no hay invitación y es un tratamiento con una expectativa razonable baja.
  - Recomendación [D]: en T1 y T2, contactar solo a quien tiene un anuncio activo de ese objeto, por el canal de la plataforma, con un mensaje centrado en la compra concreta y sin promoción del servicio. Cuando el mensaje no se dirige a un anuncio, conviene pasar por la plataforma o por un contacto que el propio interesado haya puesto a disposición. **Punto dudoso: abogado.**

### 2.3 Condiciones de uso de las plataformas y jurisprudencia sobre *scraping*

| Plataforma | Qué dicen (lo verificado) | Versión o fecha | Marca |
|---|---|---|---|
| Meta (Facebook/Instagram) | «Automated Data Collection Terms»: prohíben acceder o extraer por medios automatizados sin permiso previo por escrito; las API de la plataforma son la única vía permitida; aplican aunque la conducta no sea intencionada o no tenga éxito | Página vigente para desarrolladores (sin fecha visible en el extracto) | [V] https://developers.facebook.com/docs/development/terms-and-policies/automated-data-collection/ |
| eBay | Actualización de febrero de 2026: prohíbe agentes de compra, bots de IA y *checkout* automatizado sin permiso expreso previo. El contacto de otros usuarios solo puede usarse para una transacción concreta en eBay y nunca para marketing sin consentimiento. Llevar la venta fuera de eBay puede generar comisión | Acuerdo de usuario, actualización de feb. 2026 (versión UK/global) | [V] (sec.) https://www.valueaddedresource.net/ebay-bans-ai-agents-updates-arbitration-user-agreement-feb-2026/ ; https://www.ebay.com/help/policies/member-behaviour-policies/user-agreement?id=5414 |
| Vinted | Condiciones de vinted.es en vigor desde el 30‑09‑2024. La versión de EE. UU. prohíbe bots, *scraping* y arañas. No se pudo leer la cláusula equivalente de la versión española | 30‑09‑2024 | [V] parcial: https://www.vinted.es/ ; https://www.vinted.com/old-terms-and-conditions |
| Wallapop | No se encontró la cláusula. Condiciones en about.wallapop.com/condiciones-de-uso/ | n/d | No encontrado |
| Todocoleccion | No se encontró | n/d | No encontrado |
| Milanuncios | No se encontró la cláusula. Página legal: milanuncios.com/legal/condiciones-uso/. Publica llms.txt, que conviene revisar | n/d | No encontrado |

[D] Es razonable suponer que todas prohíben extraer datos de forma automatizada y usar la mensajería para fines comerciales ajenos, pero **es [S] hasta leer cada texto**.

**Jurisprudencia**
- **TJUE, Ryanair Ltd c. PR Aviation BV (C‑30/14):** un comparador extraía tarifas con *screen scraping*. El TJUE declaró que, si la base de datos no está protegida por la Directiva 96/9 (ni por derechos de autor ni por el derecho *sui generis*), sus disposiciones no impiden que el titular limite su uso por contrato (condiciones de uso), sin perjuicio del derecho nacional. Las condiciones de uso son, por tanto, una vía contractual válida contra el *scraping* en la UE. [V] (sec.: Kluwer Copyright Blog, Gowling WLG). Fecha de la sentencia, 15‑01‑2015: [S], no confirmada en el extracto.
- **hiQ Labs c. LinkedIn (EE. UU.):** la Corte Suprema anuló en junio de 2021 la decisión del Noveno Circuito, que en abril de 2022 volvió a confirmar la medida cautelar a favor de hiQ al razonar que extraer datos públicos probablemente no infringe la CFAA. En noviembre de 2022 el tribunal de distrito declaró que hiQ **incumplió el acuerdo de usuario** (*scraping* y perfiles falsos). En diciembre de 2022 se dictó una sentencia de conformidad con condena de 500.000 $ y prohibición permanente. Lección: aunque la ley penal informática no lo impida, el contrato sí. [V] (sec.) https://www.proskauer.com/blog/hiq-and-linkedin-reach-proposed-settlement-in-landmark-scraping-case
- **Meta Platforms c. Bright Data (N.D. Cal., 3:23‑cv‑00077‑EMC):** el 23‑01‑2024 el juez Chen dio la razón a Bright Data: las condiciones de Facebook e Instagram no prohíben extraer datos públicos **sin iniciar sesión**, porque eso no es «usar» los servicios, y tras cerrar sus cuentas la cláusula de supervivencia no la vinculaba. El 23‑02‑2024 Meta retiró lo que quedaba de la demanda y renunció a apelar. [V] (sec.) https://techcrunch.com/2024/01/24/court-rules-in-favor-of-a-web-scraper-bright-data-which-meta-had-used-and-then-sued ; https://techcrunch.com/2024/02/26/meta-drops-lawsuit-against-web-scraping-firm-bright-data-that-sold-millions-of-instagram-records/
- **X c. Bright Data:** la demanda fue desestimada en mayo de 2024. [V] (sec.) https://www.cnbc.com/2024/05/10/elon-musks-x-loses-lawsuit-against-bright-data-over-data-scraping.html
- **España:** consta una STS de 7‑05‑2014 (Ryanair c. Atrápalo/LastMinute) sobre *screen scraping* desde la competencia desleal. [V] (sec., mencionada en el buscador; no leída).

**Conclusión** [D]: lo que se aprende en EE. UU. (extraer sin sesión iniciada y sin aceptar condiciones) no es trasladable sin más. En la UE, Ryanair permite exigir las condiciones por contrato si hay aceptación, y el modelo **necesita** cuentas para contactar por mensajería, lo que implica aceptar las condiciones. Además, el RGPD se aplica con independencia del contrato. Usar cuentas para contactar de forma automatizada es la actividad con más riesgo contractual.

### 2.4 Intermediarios y plataformas: DSA y DAC7

- **DSA (Reglamento UE 2022/2065).** Para plataformas en línea, el art. 19 excluye a microempresas y pequeñas empresas de las obligaciones de la sección 3 (salvo que sean de muy gran tamaño). [V] (sec.) https://www.springlex.eu/en/packages/dsa/dsa-regulation/article-19/. El art. 30 (trazabilidad de comerciantes) está en la sección de plataformas que permiten contratos a distancia; que esté exento para pymes por otro artículo (art. 29) es [S] y debe verificarse en EUR-Lex.
- [D] Un servicio que busca y media *por encargo* sin alojar anuncios de terceros probablemente **no es un «prestador de servicios intermediarios»** en el sentido de la DSA (mera transmisión, memoria caché o alojamiento de datos). Solo lo sería si alojara un catálogo público de ofertas de terceros, y entonces le aplicarían las obligaciones de alojamiento: punto de contacto, condiciones, notificación y acción (arts. 11‑16 y 17), que son [S] en su texto literal.
- **DAC7 en España.** Ley 13/2023, desarrollada por el RD 117/2024, y Orden con el modelo 238 (BOE 5‑02‑2024). Obligan a los *operadores de plataforma* a informar a la AEAT de los vendedores. Es «vendedor excluido» quien hizo menos de 30 ventas de bienes **y** cobró no más de 2.000 € en el periodo. El modelo 238 se presenta en enero del año siguiente. [V] https://sede.agenciatributaria.gob.es/Sede/todas-gestiones/impuestos-tasas/declaraciones-informativas/modelo-238-decl_____informacion-parte-operadores-plataformas/preguntas-frecuentes/dac-7-informacion-vendedores.html ; https://www.boe.es/boe/dias/2024/02/05/pdfs/BOE-A-2024-2092.pdf
- ¿Aplicaría? [D]: solo si el servicio es una «plataforma» que permite a vendedores conectarse con compradores mediante software y el promotor actúa como operador. Una mediación caso a caso, con contacto activo y sin aplicación donde se registren vendedores, encaja peor. Si se construye un portal donde los vendedores se dan de alta, probablemente sí aplicaría, igual que la obligación de comunicar que no hay vendedores sujetos. **Abogado o asesor fiscal.**

### 2.5 Dinero de terceros: PSD2, RDL 19/2018 y PSD3/PSR

- España transpuso la PSD2 mediante el RDL 19/2018, de 23 de noviembre (BOE‑A‑2018‑16036), desarrollado por el RD 736/2019. El art. 4 recoge las exclusiones. Hay que notificar al Banco de España las actividades amparadas en las letras k) y l). [V] https://boe.es/buscar/pdf/2018/BOE-A-2018-16036-consolidado.pdf (índice); INAP.
- **Exclusión de agente comercial** (art. 3.b PSD2, que corresponde a la letra b del art. 4 del RDL, [S] en cuanto a la letra exacta). Según la EBA, una plataforma B2C puede quedar excluida si, como agente comercial, el beneficiario la autoriza a negociar o celebrar la venta. Que la plataforma reciba el pago como liquidación de la deuda del comprador no basta para excluirla. El considerando de la PSD2 deja fuera a las plataformas que actúan por cuenta de comprador y vendedor sin posibilidad real de negociar. La práctica de la FCA y de BaFin exige un margen real de negociación que se use de verdad. [V] https://www.eba.europa.eu/single-rule-book-qa/qna/view/publicId/2020_5355 ; (sec.) Addleshaw Goddard, CMS.
- [D] Aplicación al caso:
  - Si el promotor es agente **del comprador** (le busca y negocia por él) y recibe el dinero del comprador para pagar al vendedor, podría encajar en la exclusión respecto del comprador. Si a la vez cobra comisión al vendedor o actúa por ambos, la pierde.
  - La opción robusta es no tocar los fondos: usar un proveedor autorizado (entidad de pago o de dinero electrónico con *escrow* o cuentas segregadas, en el modelo de pagos de marketplace) o, en T3, un depósito notarial o una cuenta *escrow* bancaria.
  - Comprar y revender en nombre propio no es un servicio de pago, porque el dinero es del promotor. Cambia el riesgo, que pasa a ser fiscal, de consumo y de existencias.
- **PSD3/PSR.** Acuerdo provisional el 27‑11‑2025. Textos finales de compromiso publicados por el Consejo el 23‑04‑2026. Según una sola fuente, el Parlamento Europeo los aprobó el 15‑12‑2026 y están pendientes de publicarse en el DOUE. Entrada en vigor a los 20 días de la publicación; 21 meses para transponer la directiva. Aplicación probable en 2028. El PSR endurece la exclusión de agente comercial y exige de forma expresa el margen real. [V] (sec.) https://finreg360.com/alerta/el-parlamento-europeo-aprueba-la-reforma-de-la-normativa-de-servicios-de-pago/ ; https://www.vixio.com/insights/pc-eus-psr-last-sweep-commercial-agent-exclusion

### 2.6 Prevención del blanqueo

- **Ley 10/2010, art. 2.1.r)** (redacción tras el RDL 7/2021, que transpuso la 5.ª Directiva): son sujetos obligados las personas que comercien profesionalmente con objetos de arte o antigüedades **o actúen como intermediarios** en ese comercio, y quienes los almacenen o comercien en puertos francos. [V] https://www.sepblac.es/wp-content/uploads/2024/10/sujetos_obligados_ley_10_2010.pdf ; (sec.) iberley.
- **Umbral de 10.000 €.** La 5.ª Directiva lo fija para el arte, pero los extractos de la letra r) española **no muestran umbral**. [D]: España habría incluido a estos comerciantes sin importe mínimo, lo que supone el régimen completo desde la primera operación profesional. **Verificar en el BOE; es crítico.**
- **Art. 2.1.w) y art. 38**: quien comercia profesionalmente con *cualquier* bien es sujeto obligado solo en las operaciones con cobros o pagos en efectivo (u otros medios del art. 34.2) superiores a 10.000 €, y con obligaciones tasadas (identificación del art. 3, examen especial del art. 17 y comunicación del art. 18, entre otras). [V] (SEPBLAC citado en el extracto; sec. economistjurist).
- **Obligaciones del sujeto obligado** [S]: identificación formal y del titular real, propósito de la relación, seguimiento, examen especial, comunicación por indicio al SEPBLAC, conservación diez años, manual de procedimientos, análisis de riesgo y formación. Los sujetos con menos de 10 empleados y volumen reducido tienen un régimen simplificado (RD 304/2014). No hay registro general en el SEPBLAC: se comunica un representante o se presenta la comunicación cuando corresponde. Todo esto es [S] y está por verificar.
- **AMLR, Reglamento (UE) 2024/1624:** se aplica desde el 10‑07‑2027 (clubes y agentes de fútbol, desde el 10‑07‑2029). El art. 80 prohíbe aceptar o hacer pagos en efectivo de 10.000 € o más, en una o varias operaciones vinculadas. Los límites nacionales más bajos se mantienen. [V] (sec.) https://eucrim.eu/news/the-eu-new-aml-single-rulebook-regulation/ ; https://www.dlapiper.com/en-sg/insights/publications/global-anti-corruption-perspective/new-eu-anti-money-laundering-rules-what-to-know. Que el art. 3 incluya a comerciantes e intermediarios de arte por operaciones de 10.000 € o más es [S].
- **Efectivo en España** (Ley 7/2012, art. 7, en la redacción de la Ley 11/2021): no se pueden pagar en efectivo operaciones de 1.000 € o más si una de las partes actúa como empresario o profesional. El límite es de 10.000 € si el pagador es una persona física sin domicilio fiscal en España que no actúa como empresario. Sanción del 25 % del importe pagado. Fraccionar el pago no evita el límite. [V] https://clientebancario.bde.es/pcb/es/blog/limite-a-los-pagos-en-efectivo.html ; https://sede.agenciatributaria.gob.es/Sede/colaborar-agencia-tributaria/denuncias/denuncia-pagos-efectivo/infracciones-sanciones-incumplimiento.html
- [D] Si el promotor interviene como empresario, desde T2 todo el dinero debe moverse por medios trazables.

### 2.7 Patrimonio histórico, bienes culturales y CITES (NO VERIFICADO)

Cupo de búsqueda agotado. Lo siguiente es [S] y hay que contrastarlo:
- **Ley 16/1985:** los comerciantes de bienes muebles del patrimonio histórico deben llevar un libro registro de transmisiones (art. 26.4) [S]. Las enajenaciones de bienes declarados de interés cultural o inventariados se comunican a la Administración, que tiene derecho de tanteo y retracto (art. 38) [S]. Exportar bienes de más de 100 años o inventariados requiere permiso, y los BIC son inexportables (art. 5) [S]. Las subastas se notifican [S].
- **Illes Balears:** Ley 12/1998 de Patrimonio Histórico, con competencias de los Consells Insulars [S]. Habrá obligaciones paralelas de comunicación y registro.
- **Reglamento (UE) 2019/880**, sobre la introducción e importación de bienes culturales: licencia de importación o declaración del importador, según la categoría y la antigüedad (200 o 250 años) y los umbrales de valor, mediante el sistema electrónico ICG. Las obligaciones de licencia y declaración se aplican desde el 28‑06‑2025 [S].
- **Exportación fuera de la UE:** Reglamento (CE) 116/2009 [S].
- **CITES:** Reglamento (CE) 338/97 y Reglamento (CE) 865/2006. Este último, modificado en 2021, endurece el comercio de marfil: el marfil trabajado anterior a 1947 necesita certificado para venderse en la UE [S]. El carey y otras especies del anexo A requieren certificado de comercio intraUE [S]. En España, la autoridad administrativa CITES depende de Comercio [S].
- [D] Para el modelo, en T3 son frecuentes las antigüedades, el marfil, el carey y los instrumentos con palisandro de Brasil. Sin un filtro de procedencia y de especie, el riesgo penal (contrabando, delitos contra el patrimonio, art. 332 y ss. CP sobre especies) es real.

### 2.8 Fiscalidad (NO VERIFICADO)

- **IVA.** Un comisionista que actúa **en nombre propio** se considera que compra y entrega él mismo el bien (art. 8.Dos.6.º y 11.Dos.15.º LIVA) [S]. Si actúa **en nombre ajeno**, presta un servicio de mediación gravado al 21 % sobre la comisión [S].
- **REBU** (arts. 135‑139 LIVA): el revendedor de bienes usados, de arte o de antigüedades que los compró a particulares puede tributar solo por el margen [S]. Encaja en el modelo de compra y reventa [D].
- **Particular vendedor.** La venta ocasional de un bien propio genera una ganancia o pérdida patrimonial en el IRPF (diferencia entre valor de transmisión y de adquisición). Las pérdidas en bienes de consumo no se computan [S]. Si la venta es habitual, puede considerarse actividad económica [S]. El ITP (4 % en Baleares para bienes muebles [S]) grava al *comprador* en ventas entre particulares; no aplica si compra un empresario sujeto a IVA o REBU [S].
- **DAC7:** véase el punto 2.4.

### 2.9 Mediación, agencia, responsabilidad y consumo (NO VERIFICADO)

- **Corretaje o mediación:** contrato atípico, construido por la jurisprudencia del Tribunal Supremo. La comisión solo se devenga si el negocio se perfecciona gracias a la mediación, y el mediador no se obliga a concluir el contrato [S]. Debe pactarse por escrito a quién representa, la comisión, la exclusiva, la duración y la obligación de confidencialidad.
- **Agencia:** Ley 12/1992, del Contrato de Agencia, para agentes estables que actúan por cuenta del principal [S]. Si se usa la exclusión de pagos del punto 2.5, conviene que el contrato encaje aquí y que el agente tenga facultad real de negociar [D].
- **Vicios y falsificaciones.** Si el promotor *media*, en principio no responde de los vicios de la cosa, salvo culpa propia, como afirmar una autenticidad que no verificó [D]. Si *compra y revende*, responde como vendedor: arts. 1484 y ss. CC (vicios ocultos, plazo de seis meses) y error o dolo en el consentimiento (arts. 1265‑1270 CC) [S].
- **Consumo** (TRLGDCU, RDL 1/2007): si el promotor actúa como empresario y el comprador es consumidor, rigen la información precontractual, el desistimiento de 14 días en contratos a distancia (art. 102 y ss.) y la garantía de conformidad (art. 114 y ss.). Para bienes de segunda mano puede pactarse un plazo menor, nunca inferior a un año [S]. Plazos generales tras el RDL 7/2021: tres años para bienes nuevos [S].
- [D] El mediador que actúa por cuenta del consumidor comprador presta un *servicio* al consumidor: le aplican la información precontractual y el desistimiento del servicio.

### 2.10 Reglamento de IA (UE 2024/1689)

- **Art. 50 (transparencia):** aplicable desde el **2‑08‑2026**. El Reglamento (UE) 2026/1744 («Ómnibus digital sobre IA», DOUE de 24‑07‑2026, en vigor el 27‑07‑2026) no lo aplazó en general. Solo da plazo hasta el **2‑12‑2026** para el marcado técnico del art. 50.2 a los sistemas generativos comercializados antes del 2‑08‑2026. Las obligaciones de alto riesgo del anexo III se aplazan al 2‑12‑2027 y las del anexo I al 2‑08‑2028. [V] (sec.) https://www.economistjurist.es/articulos-juridicos-destacados/europa-reescribe-el-ai-act-el-omnibus-de-ia-ya-es-ley-y-la-transparencia-no-espera/ ; https://www.cuatrecasas.com/en/global/intellectual-property/art/digital-omnibus-ai-has-been-published
- [D] El art. 50.1 obliga a los *proveedores* de sistemas que interactúan con personas a diseñarlos de modo que estas sepan que hablan con una IA, salvo que resulte evidente. Si el promotor construye su propio agente que escribe a vendedores, es proveedor (o lo es junto con el modelo base) y **debe decir que el mensaje lo genera o envía una IA**. Usar el agente para que se haga pasar por un humano infringe el art. 50 y es además una práctica engañosa.
- **Alto riesgo** [D]: ninguno de los usos del modelo (búsqueda de objetos, negociación de precios entre particulares) está en el anexo III (empleo, crédito, servicios esenciales, biometría, etc.). Excepción posible: perfilar la vulnerabilidad del vendedor para explotarla podría acercarse a la práctica prohibida del art. 5.1.b (explotar vulnerabilidades por edad, discapacidad o situación socioeconómica). [S] en cuanto al texto literal.

### 2.11 Ética, más allá de la ley

- **Presión.** Mensajes reiterados a quien no respondió, urgencia artificial o mensajes desde varias cuentas: además de la LSSI, el art. 21 RGPD (oposición) y las condiciones de la plataforma, son prácticas que una autoridad o un tribunal leería como acoso comercial. [D] Regla propuesta: un solo contacto y, como mucho, un recordatorio. Respetar el «no» de forma inmediata y registrarlo.
- **Asimetría de información** (comprar barato a quien no sabe lo que tiene):
  - Derecho civil español [S]: no existe la rescisión por lesión con carácter general. El art. 1293 CC solo la admite en casos tasados (lesión de más de la cuarta parte en particiones y para tutelados o ausentes). En Cataluña la «rescisión por lesión en más de la mitad» se reconoce para inmuebles. No afecta a Baleares [S].
  - **Dolo** (arts. 1269‑1270 CC): anula el contrato si hay maquinaciones insidiosas, *incluida la reticencia* cuando existe deber de informar según la buena fe (art. 1258 CC; jurisprudencia del TS sobre dolo omisivo) [S].
  - [D] Callar el valor de un objeto ante un particular no suele ser dolo si no hay deber de informar ni engaño activo. Pero si el comprador es un profesional que contacta activamente, usa IA para tasar y afirma algo falso («es una reproducción», «no vale nada»), es dolo y anulable. Si además es empresario frente a un consumidor vendedor, podría constituir una práctica comercial desleal (Ley 3/1991, arts. 4‑7) [S].
  - Riesgo reputacional [D]: el modelo de compra y reventa con margen oculto es el que peor se defiende en público. Conviene transparencia: decir que se es profesional, que se revende, y no hacer afirmaciones sobre el valor.

---

## 3. Matriz actividad × tramo

Leyenda: ✅ permitido · ⚠️ con requisitos · ⛔ prohibido o desaconsejado.

| Actividad | T1 (< 500 €) | T2 (500 € a 10.000 €) | T3 (> 10.000 €) |
|---|---|---|---|
| **Buscar** (consulta manual o API oficial) | ✅ Uso normal de la plataforma | ✅ Igual | ✅ Igual |
| **Extraer datos** (*scraping* automatizado) | ⛔/⚠️ Prohibido por las condiciones de Meta y eBay (2026); exigible en la UE según Ryanair C‑30/14; RGPD art. 6.1.f con evaluación del interés legítimo y minimización (CEPD 28/2024) | Igual que T1 | Igual que T1 (mejor usar fuentes profesionales: casas de subastas y marchantes) |
| **Contactar** | ⚠️ Solo a anuncios activos, por el canal de la plataforma, un mensaje, información del art. 14 RGPD, aviso de IA (art. 50 RIA). ⛔ Envío masivo o automatizado (art. 21 LSSI; condiciones de uso) | ⚠️ Igual | ⚠️ Igual, preferiblemente con contacto humano |
| **Negociar** (agente de IA) | ⚠️ Aviso de que es una IA (art. 50.1 RIA, desde el 2‑08‑2026); sin afirmaciones falsas (arts. 1269 CC y Ley 3/1991) | ⚠️ Igual, con contrato de mediación escrito | ⚠️ Igual, con un humano que valide |
| **Cobrar o pagar por terceros** | ⚠️ Solo mediante una entidad de pago autorizada; ⛔ en cuentas propias sin licencia (RDL 19/2018; PSD2) | ⚠️ Igual; nada de efectivo si interviene un empresario (≥ 1.000 €, art. 7 Ley 7/2012) | ⚠️ *Escrow* regulado o notarial; diligencia debida AML (Ley 10/2010 art. 2.1.r si es arte o antigüedades; AMLR desde el 10‑07‑2027); ⛔ efectivo |
| **Custodiar** el objeto | ⚠️ Depósito (contrato) y seguro | ⚠️ Igual | ⚠️ Libro registro y comunicaciones si es patrimonio histórico [S]; seguro |
| **Enviar** | ✅ Mensajería ordinaria; CITES si contiene especies [S] | ⚠️ CITES; seguro | ⚠️ Permiso de exportación si tiene más de 100 años o está inventariado (art. 5 Ley 16/1985) [S]; Reg. 2019/880 en importaciones [S]; CITES |
| **Revender** (compra en nombre propio) | ⚠️ IVA o REBU; TRLGDCU con garantía mínima de un año para segunda mano [S]; DAC7 si se usan plataformas | ⚠️ Igual + vicios ocultos (CC) | ⚠️ Igual + AML de sujeto obligado + verificación de autenticidad y procedencia; ⛔ sin procedencia documentada |

---

## 4. Tabla de hallazgos

| ID | Afirmación | Marca | Fuente | Fecha de la norma o documento | Fecha de consulta |
|---|---|---|---|---|---|
| A6-01 | Recopilar datos personales publicados en abierto mediante *scraping* es tratamiento sujeto al RGPD | V | aepd.es, criterio «herramientas de data scraping para evaluación de tendencias» | nov. 2025 | 2026-12-20 |
| A6-02 | El CEPD admite el interés legítimo con medidas como respetar robots.txt y no recoger de sitios cuyas condiciones se oponen | V | edpb.europa.eu, Dictamen 28/2024 | 17-12-2024 | 2026-12-20 |
| A6-03 | Las directrices del CEPD específicas sobre *scraping* estaban anunciadas; no se confirmó su publicación | V | Ídem | 17-12-2024 | 2026-12-20 |
| A6-04 | El art. 21.1 LSSI prohíbe las comunicaciones comerciales electrónicas no solicitadas; la AEPD lo aplica a WhatsApp; infracción leve del art. 38.4.d | V | aepd.es, resoluciones A/2014-2019 | Varias | 2026-12-20 |
| A6-05 | «Comunicación comercial» incluye la promoción directa o indirecta de bienes o servicios de quien ejerce una actividad (Anexo f LSSI) | V (sec.) | vlex y otros | Ley 34/2002 | 2026-12-20 |
| A6-06 | No hay ninguna resolución de la AEPD sobre un mensaje individual para proponer una compra | D | Búsqueda sin resultados | — | 2026-12-20 |
| A6-07 | Meta prohíbe la recogida automatizada sin permiso previo por escrito | V | developers.facebook.com, Automated Data Collection | Vigente | 2026-12-20 |
| A6-08 | eBay prohíbe agentes y bots de IA sin permiso expreso; el contacto con usuarios solo puede usarse para transacciones de eBay | V (sec.) | valueaddedresource.net; ebay.com, acuerdo de usuario | feb. 2026 | 2026-12-20 |
| A6-09 | Las condiciones de Vinted ES están en vigor desde el 30-09-2024; la versión de EE. UU. prohíbe bots y *scraping* | V parcial | vinted.es; vinted.com | 30-09-2024 | 2026-12-20 |
| A6-10 | TJUE C-30/14: una base de datos no protegida puede limitarse por contrato | V (sec.) | Kluwer Copyright Blog; Gowling | 2015 (día por confirmar) | 2026-12-20 |
| A6-11 | hiQ c. LinkedIn: incumplimiento del acuerdo de usuario declarado en nov. 2022; sentencia de conformidad de 500.000 $ en dic. 2022 | V (sec.) | proskauer.com | 6-8/12/2022 | 2026-12-20 |
| A6-12 | Meta c. Bright Data: el *scraping* sin sesión de datos públicos no infringe las condiciones; Meta desistió y renunció a apelar | V (sec.) | techcrunch.com | 23-01-2024; 23-02-2024 | 2026-12-20 |
| A6-13 | Para DAC7 es «vendedor excluido» quien hace menos de 30 ventas y cobra no más de 2.000 €; modelo 238 en enero | V | sede.agenciatributaria.gob.es; BOE-A-2024-2092 | RD 117/2024; OM 5-02-2024 | 2026-12-20 |
| A6-14 | Art. 19 DSA: las micro y pequeñas empresas quedan exentas de la sección 3 para plataformas | V (sec.) | springlex.eu | Reg. 2022/2065 | 2026-12-20 |
| A6-15 | Un buscador o mediador por encargo sin alojar anuncios probablemente no es intermediario según la DSA | D | Razonamiento sobre los arts. 3 y 4-6 DSA | — | 2026-12-20 |
| A6-16 | EBA: una plataforma B2C puede acogerse a la exclusión de agente comercial solo si está autorizada a negociar o celebrar; liquidar la deuda no basta | V | eba.europa.eu, Q&A 2020_5355 | 2020-2021 | 2026-12-20 |
| A6-17 | El RDL 19/2018 (art. 4) regula las exclusiones; las letras k) y l) se notifican al Banco de España | V | boe.es, BOE-A-2018-16036; INAP | 23-11-2018 | 2026-12-20 |
| A6-18 | PSD3/PSR: acuerdo el 27-11-2025; textos el 23-04-2026; aprobación del PE el 15-12-2026 (una sola fuente); pendiente de DOUE | V (sec.) | finreg360; Hogan Lovells | 2025-2026 | 2026-12-20 |
| A6-19 | Ley 10/2010 art. 2.1.r: el comercio profesional e intermediación de arte y antigüedades es sujeto obligado | V | sepblac.es, listado de sujetos obligados | Redacción del RDL 7/2021 | 2026-12-20 |
| A6-20 | La letra r) española no parece tener umbral de 10.000 € | D | Extractos sin umbral; por verificar | — | 2026-12-20 |
| A6-21 | Art. 38 Ley 10/2010: comercio de bienes con efectivo > 10.000 € implica obligaciones tasadas | V | SEPBLAC (extracto); economistjurist (sec.) | — | 2026-12-20 |
| A6-22 | El AMLR 2024/1624 se aplica desde el 10-07-2027; art. 80 con límite de efectivo de 10.000 €; se mantienen los límites nacionales más bajos | V (sec.) | eucrim; DLA Piper | Reg. 2024/1624 | 2026-12-20 |
| A6-23 | España: prohibido el efectivo en operaciones ≥ 1.000 € con un empresario; 10.000 € para no residentes particulares; multa del 25 % | V | clientebancario.bde.es; sede.agenciatributaria.gob.es | Ley 7/2012 art. 7 (Ley 11/2021) | 2026-12-20 |
| A6-24 | Art. 50 del RIA aplicable desde el 2-08-2026; Ómnibus (Reg. 2026/1744) solo da hasta el 2-12-2026 al marcado del 50.2; anexo III de alto riesgo al 2-12-2027 | V (sec.) | economistjurist; cuatrecasas | DOUE 24-07-2026 | 2026-12-20 |
| A6-25 | Un agente de IA que contacta a vendedores debe identificarse como IA | D | Art. 50.1 RIA aplicado al caso | — | 2026-12-20 |
| A6-26 | Patrimonio (Ley 16/1985 arts. 5, 26, 38), Ley balear 12/1998, Reg. 2019/880 (28-06-2025), CITES y marfil | S | No verificado (cupo agotado) | — | 2026-12-20 |
| A6-27 | IVA (comisionista, REBU), IRPF del vendedor, ITP en Baleares | S | No verificado | — | 2026-12-20 |
| A6-28 | Corretaje, agencia (Ley 12/1992), vicios ocultos, TRLGDCU, garantía de segunda mano ≥ 1 año | S | No verificado | — | 2026-12-20 |
| A6-29 | No hay lesión general en el CC (art. 1293); dolo por reticencia según la buena fe | S | No verificado | — | 2026-12-20 |

---

## 5. Puntos dudosos que requieren abogado

1. Si un mensaje individual que propone comprar o intermediar, enviado a quien publicó un anuncio, es «comunicación comercial» del art. 21 LSSI. No hay resolución de la AEPD localizada.
2. La evaluación del interés legítimo para localizar vendedores, y el contenido y momento de la información del art. 14 RGPD dentro de la mensajería de una plataforma.
3. Si un contrato de mediación con el comprador permite cobrar y pagar sin licencia (exclusión de agente comercial del art. 4 RDL 19/2018), sobre todo si también se cobra al vendedor. Y cómo cambia con el PSR.
4. Si la letra r) del art. 2.1 de la Ley 10/2010 tiene o no umbral, y desde cuándo el promotor sería sujeto obligado (¿basta una operación de arte?). Cómo encaja con el AMLR a partir de 2027.
5. Si un servicio con portal donde se den de alta vendedores sería «operador de plataforma» a efectos de DAC7 o intermediario según la DSA.
6. Responsabilidad por autenticidad y procedencia en la mediación frente a la reventa. Cláusulas de exoneración válidas ante consumidores.
7. Obligaciones de libro registro y comunicación a la Comunitat Autònoma o al Consell Insular por comerciar con bienes del patrimonio histórico en Baleares.
8. Exigibilidad en España de las condiciones de uso de cada plataforma contra un usuario que automatiza mensajes, y si puede alegarse competencia desleal (STS de 2014, Ryanair c. Atrápalo).
9. Tratamiento en el IVA de cada modelo (mediación en nombre ajeno, comisión en nombre propio o reventa en REBU).

---

## 6. Lo que no se encontró

- El texto actual de las cláusulas sobre automatización y contacto comercial de **Wallapop, Todocoleccion y Milanuncios**, y de la versión **española** de Vinted.
- Resoluciones de la AEPD sobre un mensaje individual para proponer una compra a un particular.
- El número de procedimiento y la sanción del criterio de la AEPD sobre *scraping* de noviembre de 2025 (no se pudo abrir aepd.es).
- Si el CEPD ha publicado ya directrices específicas sobre *scraping*.
- El texto literal de la letra r) del art. 2.1 de la Ley 10/2010 (umbral) y del art. 3 del AMLR sobre arte.
- La publicación en el DOUE de PSD3/PSR.
- El día exacto de la sentencia C‑30/14 (se cree que es el 15‑01‑2015, por confirmar en CURIA).
- Todo el bloque de **patrimonio y CITES, fiscalidad, mediación y consumo** (puntos 7, 8 y 9 y parte del 11): no verificado por falta de acceso al BOE y EUR-Lex y por haberse agotado el cupo de búsquedas. Para completarlo, hay que permitir boe.es, eur-lex.europa.eu, curia.europa.eu, aepd.es, sepblac.es y agenciatributaria.gob.es en la red de la sesión y repetir la consulta.
