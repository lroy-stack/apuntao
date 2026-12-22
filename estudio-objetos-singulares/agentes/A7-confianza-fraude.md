# A7 · L8 Confianza y fraude

Fecha de consulta de todas las fuentes: 2026-12-20. Agente A7.

**Limitación de método (leer primero).** `WebFetch` no pudo abrir ningún dominio (lamoncloa.gob.es, oecd.org, vinted.es y otros fallaron con `ENOTFOUND`: hosts no permitidos en la red de la sesión). Todo lo «verificado» procede de resultados de `WebSearch` (título, URL y extracto resumido), no de la lectura de la página primaria. Por eso `[V]` significa aquí «visto en resultado de búsqueda con URL; página primaria no abierta». Donde la cifra procede de un blog o comparador lo indico como «fuente secundaria». Las cifras críticas para decidir (comisiones, umbrales) deben reconfirmarse en la fuente oficial antes de usarlas. Para abrir las páginas primarias habría que permitir esos hosts en la red de la sesión.

Marcas: [V] verificado (con las salvedades anteriores) · [D] deducido · [S] supuesto.

---

## 1. Resumen

1. España registró en 2025 unos 488.426 ciberdelitos (19,8 % de la criminalidad total); las estafas informáticas son unas 429.677 a 430.493, cerca del 88 % [V]. No hay desglose público hallado de compraventa entre particulares.
2. Las modalidades dominantes en Wallapop/Vinted (pagos o envíos fuera de la plataforma, falsa pasarela con enlace por WhatsApp, «Bizum inverso») dañan sobre todo a tickets bajos; el aviso oficial de INCIBE hallado es de 2022 [V].
3. Falsificaciones: 467.000 M USD en 2021 (2,3 % del comercio mundial; en la UE hasta 4,7 % de las importaciones); es un límite superior basado en incautaciones aduaneras, centrado en ropa, calzado y cuero [V]. No hay cifra fiable de falsificación en arte; el «50 %» carece de metodología [V].
4. Procedencia: ALR cuesta 85 £/100 €/110 $ por búsqueda; la app ID-Art de Interpol es gratuita (unos 57.000 objetos); la Policía Nacional (Dulcinea) y la Guardia Civil tienen bases cuyo acceso público actual no pude confirmar [V/D].
5. Reputación: efecto real pero modesto (8,1 % de sobreprecio en Resnick et al.) y valoraciones inflacionadas (media ~99 % positivas) [V]; sirve como filtro de tickets bajos, no como garantía en T2/T3.
6. Depósito en garantía y protección de pago: comisiones de 0,625-0,975 % por parte (Trustshare, UK) a 0,89-3,25 % (Escrow.com, fuente secundaria); las protecciones de plataforma no están hechas para objetos de decenas de miles de euros [V/D].
7. Autenticación: la IA (Entrupy, Art Recognition) tiene cifras de precisión que son solo declaraciones de la empresa y casos disputados; el experto humano tiene riesgo legal que ha cerrado comités de autenticación [V].
8. Riesgo principal por tramo: T1 estafa de pago/envío (alta prob., bajo impacto); T2 falsificación y vendedor falso con pago adelantado; T3 falsificación, procedencia/robo y blanqueo (AMLR desde 10-07-2027, umbral 10.000 €) [V/D].
9. Agentes de IA: no hallé ningún caso real documentado de un agente de compra engañado en un mercado; sí pruebas controladas de inyección de instrucciones. Responsabilidad: Moffatt v. Air Canada (2024) es el único precedente hallado, no vinculante [V].
10. Conclusión: el fraude no invalida la idea, pero T2 y T3 exigen escrow, autenticación y comprobación de procedencia como parte del servicio; su coste sigue siendo incierto (ver sección 5).

---

## 2. Desarrollo por punto

### 2.1 Fraude en compraventa entre particulares en línea

**Cifras**
- Interior, Informe sobre Cibercriminalidad 2025: 488.426 ciberdelitos (+5,1 %), 19,8 % de la criminalidad total (2.474.156 delitos, +0,8 %) [V]. Estafas informáticas: 429.677 (+~4 %) según Interior; 430.493 según el Balance de Criminalidad del 4.º trimestre 2025 (provisional) [V]. Hay discrepancia entre ambas; citar la del informe y señalar que el balance es provisional.
- En 2024: 412.850 estafas informáticas (Balance) y primer descenso de la cibercriminalidad de la serie (-1,6 %) [V].
- 1.er trimestre 2026: 110.640 estafas informáticas (+3,9 % interanual) [V].
- Las estafas informáticas de 2025 crecieron un 513,4 % sobre 2016 [V].
- Pérdida económica total y reparto «compraventa entre particulares»: no encontrado (ver sección 5).

**Tipologías documentadas**
- Falsa pasarela / suplantación de la plataforma: el estafador lleva al vendedor a WhatsApp o correo, envía un enlace a una web que imita a Wallapop o Vinted y pide datos de tarjeta; hay variante con suplantación de DHL. Aviso de INCIBE (2022) [V]. La prensa de 2026 recoge que, según Wallapop, la estafa más frecuente detectada en 2025 fue cerrar pagos o envíos fuera de la plataforma [V, fuente secundaria].
- «Bizum inverso» (falso pago por error que pide devolución): alerta del Ministerio de Consumo, 27-06-2026, en Milanuncios, Wallapop y Vinted [V].
- Vendedor falso, comprador falso, falsos envíos: descritos en prensa y guías (Genbeta, Guardia Civil citada) [V, fuente secundaria]; sin cifras propias.
- Europol IOCTA 2025 («Steal, Deal and Repeat», junio 2025): el fraude está «industrializado», la ingeniería social es prevalente y la IA generativa la hace más convincente. Sin desglose de fraude de mercados hallado; existe un IOCTA 2026 que cita el fraude como el área de crimen organizado de más rápido crecimiento (no analizado a fondo) [V].

**Matriz de riesgos (tipologías de fraude)**

| Riesgo | Tramo | Probabilidad | Impacto | Evidencia | Mitigación | Coste |
|---|---|---|---|---|---|---|
| Pago/envío fuera de plataforma, falsa pasarela | T1 | Alta [D] | Bajo-medio | INCIBE 2022; Wallapop vía prensa 2026 | Todo el pago dentro del sistema propio; no enlazar chats a canales externos; aviso explícito | Desarrollo propio; sin cifra [S] |
| Suplantación del propio servicio (dominios y perfiles falsos) | T1-T3 | Alta si hay marca conocida [D] | Medio-alto | Mismo patrón con Wallapop/Vinted | Dominio único anunciado, aviso de «nunca pedimos pagos fuera de la app», vigilancia de dominios | Servicios de vigilancia: coste no hallado [S] |
| Vendedor falso (cobra y no envía) | T2-T3 | Media [D] | Alto | Tipología recurrente en guías | Pago en custodia hasta recepción y verificación | 0,625-3,25 % según proveedor (ver 2.4, escrow) |
| Comprador falso (pago falso, Bizum inverso, devolución fraudulenta) | T1-T2 | Media-alta [D] | Medio | Alerta Consumo 2026 | Cobro verificado antes de liberar; sin devoluciones fuera del circuito | Incluido en el coste de pasarela [S] |

### 2.2 Falsificaciones

- OCDE-EUIPO, «Mapping Global Trade in Fakes 2025» (mayo 2025, datos de incautaciones de 2021): 467.000 M USD, 2,3 % de las importaciones mundiales, «hasta» ese porcentaje (límite superior); en 2019 era 2,5 % (464.000 M USD) [V]. UE: hasta 4,7 % de las importaciones, unos 117.000 M USD [V].
- Ropa, calzado y artículos de cuero suman el 62 % de lo incautado [V]; unos 65 % de las incautaciones son paquetes pequeños y correo [V]. Los relojes figuran entre bienes con aumento fuerte; los juguetes entre las falsificaciones peligrosas [V]. No hallé cuotas separadas para bolsos, relojes, juguetes o joyería ni para arte (el informe no cubre arte como categoría).
- Cuidado: el 62 % de «ropa, calzado y cuero» y el ~62 % de «China como origen» son estadísticas distintas.
- Arte: no existe tasa de falsificación de mercado fiable. El 70-90 % del Fine Art Expert Institute es la proporción de obras que ellos examinan (muestra ya sospechosa); el 40 % de Hoving (1997) sale de su trabajo para un museo; el «50 %» no tiene metodología; Artnet lo calificó de exagerado [V]. Hay fuentes que dicen que la falsificación «auténtica» es muy rara [V]. Marca: cifras sin base sólida.
- Coleccionismo (cartas): PSA dice haber interceptado más de 200 M USD en cartas potencialmente fraudulentas en 2025, con +125 % de envíos falsos de Pokémon frente a +5,1 % en cartas deportivas; mide lo que se le envía, no el mercado [V, fuente secundaria]. Hay también lacres de graduación falsificados [V].
- Juguetes y peluches de bajo precio: sin cifra específica hallada.

| Riesgo | Tramo | Probabilidad | Impacto | Evidencia | Mitigación | Coste |
|---|---|---|---|---|---|---|
| Falsificación de marca (bolsos, relojes, zapatillas, juguetes de marca) | T1-T2 | Alta [D] (65 % de incautaciones en paquetes pequeños) | Medio | OCDE-EUIPO 2025 | Programas de autenticación por categoría o rechazo de categorías sin autenticador | eBay (EE. UU.): 80 $ relojes 500-1.999 $; 40 $ bolsos 200-499 $ [V, ver 2.4, autenticación] |
| Falsificación, atribución falsa o alteración en coleccionismo (cartas, vintage) | T2-T3 | Media [S] | Alto | PSA 2025, lacres falsos | Aceptar solo graduación verificable en base del graduador; peritaje independiente | Sin cifra hallada |
| Falsificación o atribución falsa de arte | T3 | Desconocida; no hay tasa fiable | Muy alto | Ver 2.2 (sin tasa fiable) | Dos opiniones independientes y procedencia documentada | Sin tarifa hallada (peritajes sin precio público) |

### 2.3 Procedencia y objetos robados

- Art Loss Register (ALR): búsqueda individual 85 £, 100 € o 110 $ (más IVA si procede); suscripción hasta 10 búsquedas/año 700 £/800 €/850 $; otra tarifa de 215 £/250 €/290 $ que la página no aclara; el importe se cobra aunque no se emita certificado; si el objeto no figura, certificado de búsqueda con fecha [V, artloss.com/faqs]. Cifras anteriores (60 £; 25 búsquedas por 500 £) son antiguas [V].
- Interpol, Base de Datos de Obras de Arte Robadas: unos 57.000 objetos; la app ID-Art es gratuita y no requiere inicio de sesión; solo muestra lo notificado oficialmente; Interpol no garantiza exactitud [V]. Existe formulario de solicitud de acceso a la base completa (uso institucional) [V].
- Policía Nacional (Brigada de Patrimonio Histórico, base «Dulcinea»): ~12.000 objetos robados no recuperados, fecha de la noticia desconocida [V débil]. Guardia Civil: consulta pública de obras sustraídas citada en un documento antiguo; no confirmé que siga activa [V débil]. Ministerio de Cultura: no hallé base pública de bienes robados [no encontrado].
- Diligencia debida: el Reglamento (UE) 2024/1624 (AMLR) se aplica en su mayor parte desde el 10-07-2027; obligaciones para galerías, casas de subastas, anticuarios e intermediarios con operaciones desde 10.000 €; debida diligencia de clientes a partir de 10.000 € ocasionales (antes 15.000) [V, fuentes secundarias de despachos; comprobar texto del DOUE]. Puede haber una rebaja de la calificación de riesgo del mercado del arte en la evaluación de 2026, aún no definitiva [V].
- Limitación: las bases solo contienen lo denunciado; un objeto no robado «conocido» puede venir de un robo no denunciado o de expolio [D].

| Riesgo | Tramo | Probabilidad | Impacto | Evidencia | Mitigación | Coste |
|---|---|---|---|---|---|---|
| Venta de objeto robado (adquisición con obligación de devolver) | T3 (y T2 antigüedades) | Baja-media [S] | Muy alto | Bases con ~57.000 y ~12.000 registros | ID-Art (gratis) + ALR para T3 + factura/procedencia | 0 € + ~100 € por búsqueda |
| Procedencia ilícita (expolio, exportación ilegal) | T3 | Baja [S] | Muy alto | Casos de la Guardia Civil citados en prensa | Documentación de exportación y procedencia; rechazo si no hay | Tiempo de analista; sin cifra |
| Blanqueo de capitales | T3 | Baja [S] | Alto | AMLR desde 2027 | KYC + origen de fondos desde 10.000 € | Ver 2.4, KYC |

### 2.4 Mecanismos de confianza

#### 4.1 Reputación
- Resnick, Zeckhauser, Swanson y Lockwood (Experimental Economics, 2006): experimento de campo con postales en eBay; la identidad con alta reputación obtuvo un 8,1 % más; 1-2 valoraciones negativas en vendedores nuevos no afectaron la disposición a pagar [V].
- Bolton, Greiner y Ockenfels («Engineering Trust», Management Science 2013): la reciprocidad en el feedback distorsiona la información; eBay pasó a valoraciones unilaterales [V].
- Nosko y Tadelis (NBER w20830): el porcentaje positivo medio ronda el 99 % (media 99,3 %, percentil 10: 97,8 % según diapositivas) y las malas experiencias suelen no declararse; proponen una medida «efectiva» [V, cifras aproximadas].
- Conclusión [D]: la reputación es útil para señalar vendedores nuevos o malos en T1, pero casi no discrimina y los estafadores pueden comprar o fabricar historial; no basta en T2-T3.

#### 4.2 Depósito en garantía (escrow)
- Escrow.com: porcentaje del precio, de 0,89 % a 3,25 % según importe, moneda y pago (fuente secundaria, abril 2026, sin comprobar); retirada por transferencia 10 $ (EE. UU.) o 20 $ (internacional); tarjeta y PayPal con tarifa adicional [V débil].
- Trustshare (Reino Unido): 0,625-0,975 % por parte, mínimo 4,25 £/€/$ [V, fuente secundaria]. Trustap (Irlanda, proveedor para plataformas): comisión «pequeña» calculada por API; no hallé porcentaje [V]. Un tercero que usa Trustap cobra 5,2 % + 0,45 $ en total (Pact), que incluye su propia plataforma [V].
- Servicios de depósito en garantía en España para particulares: no encontrados. Mangopay: sin resultado [no encontrado].
- Un servicio propio de custodia requeriría licencia de entidad de pago o agente de un proveedor autorizado [S: asunto jurídico no verificado].

#### 4.3 Pagos protegidos de plataformas
- Wallapop: Envíos lo paga el comprador (envío más Protección Wallapop); guía de mayo 2025 sitúa la protección en 1,69 € fijos para compras de 1 a 13 € [V, fuente secundaria]; peso máx. 4 kg [V, fuente secundaria]. Importe máximo y condiciones 2026: no hallados.
- Vinted: la protección se añade como tarifa en cada compra con «Comprar»; el importe depende del valor y tipo de pedido; ejemplo de reclamación: 0,85 € sobre un artículo de 3 € [V]. Fórmula oficial 2026: no hallada. Cobertura: artículo no recibido, dañado o muy distinto de la descripción [V].
- eBay: Money Back Guarantee cubre no recibido, defectuoso, dañado o distinto; las reclamaciones de Authenticity Guarantee exigen pruebas adicionales; textos de EE. UU./Reino Unido, condiciones para España sin verificar [V].
- Hay numerosas reclamaciones de usuarios en la OCU por la aplicación de estas protecciones [V]; son quejas, no resoluciones.
- Conclusión [D]: están diseñadas para T1 y mercancía de consumo; no consta cobertura para objetos de varios miles de euros ni para la autenticidad (salvo programas específicos de eBay).

#### 4.4 Autenticación: experto frente a IA
- Entrupy: 99,86 % (web) y «más de 99 %» (FAQ), 98,86 % según CBS; es declaración de la empresa, sin estudio independiente hallado; su informe «State of the Fake» registra 91,6 % de artículos auténticos y 8,4 % no identificados (resultado de envíos, no tasa de error) [V]. Garantía de devolución del importe si se equivoca [V].
- Art Recognition: concluyó con un 91,78 % de probabilidad que «Samson y Dalila» no es de Rubens; la National Gallery mantiene su postura; críticos señalan referencia limitada y el riesgo de leer una probabilidad como veredicto [V].
- Expertos humanos: comités de Warhol, Basquiat y Lichtenstein cerraron por litigios; la Fundación Pollock-Krasner suspendió su servicio en 1995; el experto puede responder si su opinión es errónea (Reino Unido) [V]. Tarifas: no hallé cifras actuales.
- Conclusión [D]: la IA sirve como cribado barato de marca y bolsos; para arte T3 no existe sustituto del peritaje humano con responsabilidad asumida y la IA no tiene validación independiente hallada.

#### 4.5 Seguros de transporte
- Correos: indemnización máx. 15 €/kg y 500 € por envío (blog de Packlink, fuente secundaria) [V débil]. Packlink: seguro de valor declarado que menciona antigüedades y arte catalogado y tasa de seguridad de 0,30 € [V]. DHL: 10 € o 1 % del valor declarado [V]; Eurosender: 1 % hasta 500.000 € solo en exprés, pero el arte aparece como artículo excluido [V]; DHL, UPS y TNT no transportan objetos de valor [V].
- Conclusión [D]: para T3 se necesita transportista especializado en arte con póliza «clavo a clavo»; no hallé tarifas de ese mercado.

#### 4.6 Verificación de identidad (KYC)
- Precios por verificación (todo de blogs comparadores, sujetos a descuentos y mínimos): Stripe Identity ~1,50 $ (+0,50 $ por número de documento); Veriff ~0,80-1,89 $; Sumsub ~1,35-1,85 $; Didit 0,33 $ (0,53 $ con cribado AML); Onfido/Entrust bajo presupuesto [V, fuentes secundarias].
- DSA art. 30: los mercados B2C deben recabar y comprobar los datos de los comerciantes (en vigor desde el 17-02-2024) [V]; que no se aplica a particulares es mi deducción, no verificado [D].
- Conclusión [D]: el KYC es barato (menos de 2 $ por usuario) frente a otros costes; su límite es que verifica identidad, no honestidad ni propiedad de un objeto.

### 2.5 Riesgos por tramo (orden por probabilidad × impacto) y mitigaciones

Las probabilidades son cualitativas [D/S]: no existe base pública para tasas por tramo.

| # | Tramo | Riesgo | Prob. | Impacto | Evidencia | Mitigación | Coste conocido |
|---|---|---|---|---|---|---|---|
| 1 | T1 | Pago o envío fuera de la plataforma, falsa pasarela, Bizum inverso | Alta | Bajo-medio (100-500 €) | INCIBE, Consumo 2026, Wallapop | Custodia de pago propia; sin enlaces externos | Comisión de pasarela, sin cifra |
| 2 | T1 | Falsificación de marca barata | Alta | Bajo | OCDE-EUIPO (65 % en paquetes pequeños) | Fotos con requisitos, reembolso por «no conforme», filtro de categorías | Sin cifra |
| 3 | T2 | Vendedor falso con pago adelantado | Media | Alto (500-10.000 €) | Tipología recurrente | Escrow hasta recepción e inspección | 0,625-3,25 % |
| 4 | T2 | Falsificación en relojes, bolsos y cartas | Media | Alto | OCDE-EUIPO, PSA 2025 | Autenticación por tercero para categorías de riesgo | 40-80 $ por artículo (eBay, EE. UU.); Entrupy sin tarifa hallada |
| 5 | T2 | Daño o pérdida en transporte | Media | Medio-alto | Límites de Correos (500 €) | Seguro de valor declarado; embalaje | ~1 % del valor (DHL) |
| 6 | T3 | Falsificación o atribución falsa de arte | Desconocida, no baja | Muy alto | Sin tasa fiable | Peritaje humano doble y procedencia | Sin tarifa pública |
| 7 | T3 | Objeto robado o expoliado | Baja-media | Muy alto | ~57.000 y ~12.000 registros | ID-Art + ALR + documentos | ~100 € por búsqueda |
| 8 | T3 | Transporte de objetos de valor | Media | Muy alto | Exclusión del arte en seguros de paquetería | Transportista de arte | Sin cifra |
| 9 | T3 | Blanqueo y fraude de identidad | Baja-media | Alto | AMLR 2027 | KYC + origen de fondos | <2 $ por KYC básico; origen de fondos sin cifra |
| 10 | T1-T3 | Suplantación del propio servicio | Alta con marca conocida | Medio-alto | Patrón general | Dominio y canales únicos, aviso | Sin cifra |

### 2.6 Riesgos específicos de un intermediario con agentes de IA

- Suplantación del servicio: no hay caso documentado específico de agentes, pero el patrón de suplantación de plataformas es real (INCIBE 2022, 3Cat) [V]. [D]: un servicio con agentes que escriben a usuarios facilita al estafador imitar el tono y el canal.
- Anuncios trampa para engañar al agente: F-Secure construyó un mercado simulado en el que una reseña con instrucciones ocultas hizo que el agente enviara datos personales a un sitio de phishing simulado; un artículo (arXiv 2509.25926) mide inyecciones en un entorno WebShop; Unit 42 describe escenarios como ilustraciones, no incidentes [V]. Una cifra de «42-68 % de éxito de inyección» circula en LinkedIn sin verificar [V, no fiable]. No hallé ningún caso real de agente defraudado en un mercado [no encontrado].
- Responsabilidad por recomendar una falsificación: Moffatt v. Air Canada (14-02-2024, tribunal de resolución civil de Columbia Británica): la aerolínea respondió por la información errónea del chatbot de su web, 650,88 CAD más intereses y costas; no es precedente vinculante y no es un tribunal ordinario [V]. Directiva (UE) 2024/2853 sobre productos defectuosos: incluye software e IA; transposición hasta el 9-12-2026 (una corrección del DOUE de 7-05-2026 sitúa la aplicación a productos puestos en el mercado después del 8-12-2026); estado en España no verificado [V]. [D]: la Directiva cubre productos y daños (físicos, a datos, a bienes), no pérdida económica pura por asesoramiento; el riesgo de una recomendación errónea queda en responsabilidad contractual o extracontractual, no analizada aquí (asunto jurídico).

| Riesgo | Tramo | Probabilidad | Impacto | Evidencia | Mitigación | Coste |
|---|---|---|---|---|---|---|
| Inyección de instrucciones en anuncios o mensajes | T1-T3 | Media [D] | Alto si el agente tiene acciones de pago | F-Secure, arXiv | El agente solo propone; las acciones financieras requieren confirmación humana; texto externo tratado como dato | Coste de diseño; sin cifra |
| Agente recomienda una falsificación | T2-T3 | Media [S] | Alto | Moffatt (analogía) | Aviso claro de «no es autenticación», autenticación humana previa a la venta, seguro de responsabilidad | Prima de seguro: no hallada |
| Estafadores se hacen pasar por el servicio | T1-T3 | Alta [D] | Medio-alto | Patrón de suplantación | Ver 2.1 | — |

---

## 3. Tabla de hallazgos

| ID | Afirmación | Marca | Fuente | Fecha fuente | Consulta |
|---|---|---|---|---|---|
| A7-01 | 488.426 ciberdelitos en 2025, 19,8 % de la criminalidad total | [V] | lamoncloa.gob.es/serviciosdeprensa/notasprensa/interior/Paginas/2026/100726-interior-ciberdelitos.aspx (nota de Interior) | 2026 (fecha en URL: 10-07-2026) | 2026-12-20 |
| A7-02 | Estafas informáticas 429.677 (informe) o 430.493 (balance provisional), ~88 % | [V] | andaluciabuenasnoticias.com/2026/11/26/...; Balance 4T 2025, interior.gob.es | 2026-11-26; 2026 | 2026-12-20 |
| A7-03 | Estafas informáticas 2024: 412.850; cibercriminalidad -1,6 % en 2024 | [V] | lamoncloa.gob.es/.../2025/211125-informe-cibercriminalidad.aspx | 2025-11-21 | 2026-12-20 |
| A7-04 | 1T 2026: 110.640 estafas informáticas (+3,9 %) | [V] | Balance 1T 2026, estadisticasdecriminalidad.ses.mir.es | 2026 | 2026-12-20 |
| A7-05 | Aviso INCIBE: enlaces falsos que suplantan Wallapop/Vinted vía WhatsApp | [V] | incibe.es/ciudadania/avisos/detectado-nuevo-metodo-de-fraude-en-tiendas-de-compraventa-como-wallapop-y | 2022 | 2026-12-20 |
| A7-06 | «Bizum inverso» en Milanuncios, Wallapop y Vinted | [V] | portal-cec.consumo.gob.es/.../NI_Alerta_Sobre_BIZUM_27_06_2026.pdf | 2026-06-27 | 2026-12-20 |
| A7-07 | Estafa más frecuente de 2025 según Wallapop: pagos y envíos fuera de la plataforma | [V] (secundaria) | selectra.es/internet-telefono/noticias/wallapop-2026-estafa-comprador-vendedor | 2026-02 | 2026-12-20 |
| A7-08 | IOCTA 2025: fraude industrializado, ingeniería social más convincente con IA | [V] | helpnetsecurity.com/2025/06/12/europol-internet-organised-crime-threat-assessment-iocta-2025/ | 2025-06-12 | 2026-12-20 |
| A7-09 | Comercio de falsificaciones 467.000 M USD en 2021, 2,3 % (UE hasta 4,7 %, 117.000 M USD) | [V] | oecd.org/en/about/news/press-releases/2025/05/global-trade-in-fake-goods-reached-USD-467-billion-... | 2025-05 | 2026-12-20 |
| A7-10 | Ropa, calzado y cuero = 62 % de incautaciones; 65 % en paquetes pequeños | [V] | misma nota OCDE-EUIPO | 2025-05 | 2026-12-20 |
| A7-11 | Cifras de falsificación en arte (50 %, 70-90 %, 40 %) sin metodología de mercado | [V] | news.artnet.com/art-world/50-percent-art-forgery-estimate-may-be-exaggerated-duh-137444 | 2014-2017 | 2026-12-20 |
| A7-12 | PSA: >200 M USD interceptados en 2025, +125 % Pokémon falso | [V] (secundaria) | si.com/collectibles/psa-report-reveals-200m-fake-cards | 2026 | 2026-12-20 |
| A7-13 | ALR: 85 £/100 €/110 $ por búsqueda; suscripción 10 búsquedas 700 £/800 €/850 $ | [V] | artloss.com/faqs/ | sin fecha | 2026-12-20 |
| A7-14 | Interpol: ~57.000 objetos; ID-Art gratuita sin registro | [V] | interpol.int/en/Crimes/Cultural-heritage-crime/ID-Art-mobile-app | sin fecha | 2026-12-20 |
| A7-15 | Policía Nacional «Dulcinea» ~12.000 objetos; Guardia Civil con consulta de obras sustraídas | [V] débil | vozpopuli.com/actualidad/obras-arte-busca-captura_0_968603565.html; web.guardiacivil.es/.../Obras_Arte_Sustraidas.pdf | sin fecha | 2026-12-20 |
| A7-16 | AMLR 2024/1624: desde 10-07-2027, arte desde 10.000 € | [V] (secundaria) | dudkowiak.com/blog/galleries-auction-houses-and-antique-dealers-under-the-amlr-... | 2025-2026 | 2026-12-20 |
| A7-17 | Resnick et al.: sobreprecio del 8,1 % de la reputación; 1-2 negativos sin efecto | [V] | link.springer.com/content/pdf/10.1007/s10683-006-4309-2.pdf | 2006 | 2026-12-20 |
| A7-18 | Feedback eBay ~99 % positivo y mala experiencia infradeclarada | [V] | nber.org/papers/w20830 | 2015 | 2026-12-20 |
| A7-19 | Reciprocidad distorsiona el feedback | [V] | pubsonline.informs.org/doi/references/10.1287/mnsc.1120.1609 | 2013 | 2026-12-20 |
| A7-20 | Escrow.com 0,89-3,25 % | [V] débil (secundaria) | axis-intelligence.com/best-escrow-services-2026-user-case-verdicts/ | 2026-04 | 2026-12-20 |
| A7-21 | Trustshare 0,625-0,975 % por parte, mínimo 4,25 | [V] (secundaria) | enlace en resultados de búsqueda sobre Trustap | sin fecha | 2026-12-20 |
| A7-22 | Wallapop protección 1,69 € para compras de 1-13 € | [V] (secundaria) | androidguias.com/envios-wallapop/ | 2025-05-01 | 2026-12-20 |
| A7-23 | Vinted: tarifa de protección por compra; ejemplo de 0,85 € sobre 3 € | [V] | vinted.es/our-platform; ocu.org (reclamación pública) | 2026 | 2026-12-20 |
| A7-24 | eBay AG: 80 $ relojes 500-1.999,99 $; 40 $ bolsos 200-499,99 $; gratis desde 2.000 $ relojes | [V] (EE. UU.) | ebay.com/help/buying/default/buying-authenticity-guarantee?id=5470 | 2026 | 2026-12-20 |
| A7-25 | Entrupy: >99 % declarado, sin estudio independiente hallado | [V] | entrupy.com/faq-luxury-authentication/ | 2024-2026 | 2026-12-20 |
| A7-26 | Art Recognition 91,78 % contra Rubens; limitaciones | [V] | news.artnet.com/market/rubens-art-recognition-ai-authentication-2017274 | 2021 | 2026-12-20 |
| A7-27 | Cierre de comités de autenticación por litigios | [V] | news.artnet.com/market/protection-from-legal-claims-for-art-experts-29980 | 2011-2017 | 2026-12-20 |
| A7-28 | Seguros: DHL 10 € o 1 %; Eurosender 1 % y arte excluido; Packlink 0,30 € | [V] | eurosender.com/es/empacar-enviar/obras-arte; support-ebay.packlink.com | 2025-2026 | 2026-12-20 |
| A7-29 | KYC: ~0,33-1,89 $ por verificación | [V] (secundaria) | updates.didit.me/blog/identity-verification-cost-comparison/ | 2026 | 2026-12-20 |
| A7-30 | DSA art. 30 obliga a comprobar datos de comerciantes (B2C); en vigor 17-02-2024 | [V] | prighter.com/resources/laws/dsa/articles/article-30 | 2022 | 2026-12-20 |
| A7-31 | Prueba controlada: reseña con instrucciones ocultas hace enviar datos a phishing simulado | [V] | f-secure.com/en/partners/insights/can-ai-shopping-agents-be-trusted-we-built-one-to-find-out | 2025-2026 | 2026-12-20 |
| A7-32 | Moffatt v. Air Canada: empresa responde por su chatbot (14-02-2024) | [V] | americanbar.org/groups/business_law/resources/business-law-today/2024-february/... | 2024-02 | 2026-12-20 |
| A7-33 | Directiva 2024/2853 incluye software; transposición 9-12-2026 | [V] | cms.law/en/esp/publication/nueva-directiva-europea-sobre-responsabilidad-por-productos-defectuosos-... | 2024-2026 | 2026-12-20 |
| A7-34 | Un servicio propio de custodia de pagos requeriría licencia o proveedor autorizado | [S] | sin fuente | — | — |
| A7-35 | La reputación no basta en T2-T3 | [D] | A7-17 a A7-19 | — | — |

---

## 4. Evidencia contraria

- La cibercriminalidad bajó un 1,6 % en 2024 (primer descenso de la serie); el crecimiento de 2025 es del 5 % y 1T 2026 de 3,9 % en estafas: tendencia moderada, no explosiva [V].
- La cuota de falsificaciones en el comercio mundial bajó de 2,5 % a 2,3 % [V].
- Resnick et al.: el efecto de la reputación es medible (8,1 %); la reputación cumple una función real [V].
- Entrupy ofrece devolución del dinero si se equivoca; sus cifras no son independientes pero hay respaldo económico [V].
- Hay fuentes que sostienen que la falsificación «auténtica» de arte es muy rara; la tasa del 50 % puede ser exagerada [V].
- Moffatt no es precedente vinculante; no hay incidente real de agente engañado documentado, de modo que el riesgo de agentes es por ahora más teórico que empírico [V].
- La clasificación de riesgo de blanqueo del arte podría rebajarse [V].

## 5. Lo que no se encontró

- Desglose oficial de las estafas informáticas por tipo (compraventa entre particulares, falso comprador/vendedor) y pérdida media por víctima en España.
- Cifras de fraude específicas de Wallapop, Vinted o eBay (tasa de incidencias sobre transacciones).
- Tarifa vigente de la protección de Vinted y de Wallapop (importe máximo cubierto, tope por objeto) en 2026; condiciones actuales de eBay en España.
- Servicios de depósito en garantía para particulares en España con tarifas publicadas; tarifa de Escrow.com por tramo; tarifa de Mangopay y Trustap.
- Acceso público actual a las bases de la Guardia Civil y de la Policía Nacional; cifras actuales de ambas; coste de acceso institucional a Interpol.
- Tarifas de peritaje de arte, relojes o juguetes; tarifa de Entrupy; validación independiente de la autenticación con IA.
- Tarifa de transportistas de arte «clavo a clavo» y de seguros específicos.
- Tasas de falsificación de bolsos, relojes, juguetes y arte a partir de OCDE-EUIPO (el informe no publica esa cuota en lo hallado).
- Un caso real documentado de agente de IA defraudado en un mercado; jurisprudencia española o europea sobre responsabilidad por recomendaciones de un agente.
- Estado de transposición de la Directiva 2024/2853 en España.
- Aplicación del DSA art. 30 a vendedores particulares (texto del considerando) y legislación española sobre adquisición de buena fe de bienes robados (no buscada).

## 6. Preguntas abiertas

1. ¿Qué parte del fraude de compraventa entre particulares corresponde a T2 y T3? Sin dato, las probabilidades de la matriz son cualitativas.
2. ¿El servicio custodiaría fondos (licencia de entidad de pago o agente de un proveedor) o solo orquestaría un tercero? Afecta a coste, riesgo regulatorio y responsabilidad.
3. ¿Qué responsabilidad asume si la autenticación o la recomendación del agente falla, y existe seguro de responsabilidad civil profesional asequible?
4. ¿Qué categorías se admiten sin autenticación (peluches, juguetes) y cuáles requieren peritaje obligatorio?
5. ¿Cómo se prueba la procedencia de una pieza de T3 cuando la lleva un particular sin documentos?
6. ¿Qué nivel de KYC se aplica antes del umbral de 10.000 € del AMLR (en vigor en 2027)?
7. ¿Cuánto cuesta realmente un peritaje humano por categoría y qué tiempo añade a la transacción?
8. Reconfirmar con las fuentes primarias (hosts bloqueados en esta sesión) todas las cifras marcadas «secundaria» o «débil» antes de usarlas en el modelo económico.
