# Fase 2 · Reevaluación tras la amplitud (2026-12-20)

Autor: orquestador. Fuentes: los ocho informes de `agentes/` (A1–A8). Las cifras se citan por su ID de hallazgo; el detalle y la URL están en cada informe.

## 0. Calidad de la evidencia de la fase 1

- La red de esta sesión bloqueó casi todas las fuentes primarias. Quedaron fuera BOE, EUR-Lex, AEPD, INE, Reddit, arXiv, OpenAI, Google, eBay y otras; solo se leyeron enteras páginas de `platform.claude.com` y `anthropic.com`.
- Casi todo lo marcado [V] es **«V-extracto»**: lo que el buscador muestra de una URL, sin abrir la página.
- Además, varios agentes agotaron el cupo de búsquedas a mitad del trabajo.
- Consecuencia: ninguna cifra decisiva pasa al informe final sin reverificarla en origen. Si no se puede, va marcada como V-extracto y se explica qué implica.
- Intento de solución: propuse un entorno con 20 dominios de solo lectura para fuentes oficiales y académicas. El servicio de entornos rechazó la petición, así que el promotor tiene que habilitarlo a mano (ver §4).

## 1. Qué ha cambiado en lo que creemos

| Hipótesis | Estado tras la fase 1 | Base |
|---|---|---|
| S1: hay demanda con dinero a cualquier escala | **Debilitada en T1.** Hay demanda nostálgica real, pero la prima alta es rara; la mayoría de juguetes retirados se revenden por poco (A1-16/18). En T3 la demanda existe y ya está servida por intermediarios (A1-12, A2 #15–17). | A1, A2 |
| S2: alguien puede cobrar por cerrar el hueco | **Depende del tramo.** T1 no cubre horas humanas: comisión del 20 % sobre 80 € ≈ 1,8 €/h (A3). El equilibrio en T2 está en un ticket de unos 5.000 € con comisión del 10 % (A3). T3 sale sobre el papel, pero exige pericia, reputación y cumplimiento AML (A3, A6). | A3 |
| S3: buena parte la hace software con IA | **Matizada.** La IA abarata la búsqueda (unos 0,7–6 $ por caso, A3/A5), que es la parte barata. No abarata la verificación, la negociación ni la confianza, que es donde están las horas (A3, A4). | A3, A4, A5 |
| «Es agéntico» | **Mayoritariamente no.** Es un flujo automatizado con dos pasos agénticos de solo lectura: identificar el objeto y buscar en la cola larga (A4). | A4 |
| S4: ahorra recursos | **No sostenida para objetos singulares.** El ahorro depende de la tasa de sustitución, y un coleccionable apenas sustituye una compra nueva [D]. El envío domina la huella (A8). | A8 |
| S5: no sería un marketplace corriente | **Sin resolver**, pero con pista: los mercados inversos independientes murieron (Zaarly, CarWoo, Etsy Alchemy) y las listas de deseos sobreviven dentro de mercados con catálogo (Discogs, Cardmarket, BrickLink, AbeBooks) (A2). | A2 |
| S6: la oferta existe y es localizable | **Lo más incierto, y además con límites legales.** No hay datos sobre qué parte de la gente ignora el valor de lo que guarda (A1). Contactar a quien no ha anunciado nada es el uso de mayor riesgo legal (art. 21 LSSI y arts. 6.1.f/14 RGPD, A6), y Meta y eBay prohíben agentes y extracción automatizada en sus condiciones (A6). | A1, A6 |

## 2. Hallazgos que reordenan el problema

1. **La búsqueda no es el cuello de botella; la oferta y la confianza sí** [D, sobre A3/A4/A5]. La tesis de que la IA haría el trabajo de encontrar apunta a la parte más barata del proceso.
2. **El canal más potente para llegar a la oferta latente, escribir a particulares, es el más restringido** por las condiciones de las plataformas y por la LSSI y el RGPD (A6). Lo que el estudio pueda recomendar tiene que hacer que **la oferta venga a la demanda**: demanda agregada y visible, comprador que se anuncia, canales a los que el vendedor se ha suscrito. Salir a buscar vendedores uno por uno no cabe [D].
3. **Precedente nuevo, sin cubrir en la fase 1: Replacements, Ltd.** (EE. UU., vajilla descatalogada). Vende patrones actuales y descatalogados, sobre todo en línea, con ingresos de decenas de millones de dólares: 80 M$ según Wikipedia y 147 M$ de volumen bruto estimado por ECDB en 2025, sin conciliar (V-extracto, búsqueda del 2026-12-20). Es un negocio grande de objetos descatalogados, pero su modelo es **acumular inventario en una categoría estandarizada con demanda funcional y recurrente** (reponer una pieza rota), no buscar por encargo. Encaja con el patrón de A2: lo que sobrevive tiene catálogo y transacciones repetibles.
4. Eso sugiere separar dos clases de demanda que el planteamiento original mezclaba:
   - **funcional y recurrente**: recambios, vajilla, piezas de colección con catálogo, en las que hay muchos compradores por referencia;
   - **nostálgica y singular**: el peluche, con pocos compradores por referencia y una prima rara.

   La economía parece favorecer claramente la primera [D, pendiente de comprobar].
5. **Modelo de cobro coherente con la teoría** (A3, Rochet-Tirole): cobrar al comprador, cuya demanda es poco elástica, y subvencionar al vendedor dormido, que es muy elástico. Para frenar que las partes se salten al intermediario: cobrar antes de revelar el contacto, una cláusula de cola o comprar para revender (A3).

## 3. Cambios al plan (v2)

La fase 3 se reorienta a lo que decide la conclusión:

| ID | Pregunta | Por qué decide | Requiere red |
|---|---|---|---|
| F3-a | Reverificar en origen las cifras y normas decisivas: LSSI art. 21, exclusión de agente comercial en PSD2/RDL 19/2018, Ley 10/2010 art. 2.1.r y su umbral, Reglamento de IA art. 50, condiciones de eBay de feb. 2026 y de Meta, tarifas, INE | Sin esto el informe no pasa la revisión | Sí: BOE, EUR-Lex, AEPD, etc. |
| F3-b | Muestrear la tasa de «Found!» de r/HelpMeFind | Único proxy directo de éxito en T1 | Sí: Reddit |
| F3-c | **Nichos donde el hueco sí se monetiza.** Replacements Ltd. y equivalentes; recambios descatalogados (electrodomésticos, motor clásico, juguete); categorías con catálogo y demanda recurrente; equivalentes en España y la UE; qué hace que un nicho funcione | Puede convertir un «no» genérico en un «sí» condicionado y acotado | No (buscador) |
| F3-d | **Mecanismos legales para que la oferta venga a la demanda.** Tablones de «se busca», listas de deseos públicas, el comprador que se anuncia en canales locales, acuerdos con tiendas de segunda mano, rastros y vaciados | Es la única vía de oferta latente compatible con A6 | Parcial |
| F3-e | Hueco de A1: T2 sin datos de demanda | Es el tramo donde A3 sitúa el equilibrio | No |

Se mantienen las fases 4, 5 y 6.

## 4. Decisión que corresponde al promotor

Habilitar estos dominios de solo lectura en la red del entorno. Se hace desde el menú del entorno en la barra de título de la sesión → Edit → Network access → Allowed domains. Los pasos están en https://code.claude.com/docs/en/cloud-environments#network-access.

`www.boe.es, eur-lex.europa.eu, www.aepd.es, www.ine.es, curia.europa.eu, www.sepblac.es, www.reddit.com, old.reddit.com, arxiv.org, www.nber.org, edpb.europa.eu, www.europol.europa.eu, www.euipo.europa.eu, www.oecd.org, www.interior.gob.es, en.wikipedia.org, web.archive.org, metr.org, openai.com, www.incibe.es`

Si no se habilitan, F3-a y F3-b quedan con evidencia V-extracto y el informe lo dirá en cada cifra afectada.
