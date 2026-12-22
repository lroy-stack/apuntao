# Plan de investigación — Objetos singulares (v1, 2026-12-20)

Estado: **COMPLETADO 2026-12-20**. Informe en informe/INFORME-FINAL.md. Plan v2 (fase 3 reorientada) en registro/fase2-reevaluacion.md.

## 0. Supuestos de partida (preguntas sin respuesta del promotor)

El promotor respondió «Perfecto» sin contestar las cinco preguntas previas. Se trabaja con estos supuestos por defecto, revisables en cualquier momento:

| # | Pregunta | Supuesto adoptado | Efecto en el estudio |
|---|----------|-------------------|----------------------|
| P1 | Ambición | Desconocida | Cada conclusión se juzga con dos varas: (b) empresa pequeña rentable y (c) empresa escalable. El informe dirá qué vara supera, si alguna. |
| P2 | Jurisdicción | España (Baleares) primero, marco UE | Derecho español + UE a fondo; otros mercados solo como comparación. |
| P3 | Recursos | Fundador solo, a tiempo parcial, capital < 10.000 € | El «qué construir primero» se diseña para ese límite. |
| P4 | Ventaja propia | Capacidad técnica (deducido del repo `apuntao`: asistentes de IA para hostelería en Mallorca) y presencia en Mallorca | Se valora como ventaja, no como hecho. |
| P5 | Caso concreto | Desconocido | Se estudian casos análogos públicos; no se usan datos personales. |

## 1. Cambios al planteamiento original y por qué

1. **«Cualquier escala de valor» se trata como hipótesis a romper, no como marco.** Un peluche de 50 € y una pieza de 200.000 € probablemente son problemas distintos: en el primero la oferta está dormida (alguien lo tiene en un altillo y no sabe que alguien lo quiere); en el segundo la oferta suele estar catalogada y hay intermediarios especializados (subastas, marchantes, brókeres). Toda la investigación se segmenta por tramos de valor (orientativos: < 500 €, 500–10.000 €, > 10.000 €) para comprobar si comparten algo o no.
2. **Se añade una línea propia para la oferta.** La observación de partida prueba demanda (y ni siquiera su disposición a pagar ni cuánto). Lo más incierto es el otro lado: ¿existe el objeto?, ¿quien lo tiene sabe que lo tiene?, ¿lo vendería?, ¿cómo se le alcanza legalmente? Sin oferta localizable no hay negocio, con o sin IA.
3. **Se añade una línea pequeña de impacto ambiental**, porque es una de tus hipótesis y es verificable (estudios de ciclo de vida de la reutilización y efecto rebote).
4. **Las mejores prácticas no son una línea aislada**: cada agente busca las de su disciplina con evidencia a favor y en contra; yo las consolido.

## 2. Líneas, preguntas y criterio de cierre

### L1 · Demanda y problema
- ¿Con qué frecuencia se busca un objeto concreto que no está a la venta? ¿Qué proxies medibles existen (comunidades como r/HelpMeFind y su tasa de «Found!», búsquedas guardadas, «se busca» en Wallapop/Todocoleccion, informes de mercado de coleccionismo y «kidults»)?
- ¿Quién busca, por qué (nostalgia, colección, reparación, regalo, inversión) y cuánto paga?
- ¿Cómo se resuelve hoy en cada tramo y con qué tasa de éxito?
- **Cierre:** al menos un proxy cuantitativo de frecuencia y uno de éxito por tramo, con fuente fechada; o constancia explícita de que no existe.

### L2 · Oferta latente (nueva)
- ¿Qué fracción de objetos descatalogados siguen existiendo y en manos de quién? ¿Qué mueve a alguien a vender algo que no sabía que valía?
- ¿Qué canales alcanzan la oferta (anuncios, tiendas de segunda mano, rastros, herencias/vaciados, coleccionistas, foros) y cuáles son legales de usar?
- **Cierre:** mapa de canales por tramo con evidencia de cuáles producen oferta y a qué coste.

### L3 · Precedentes
- Catálogo de servicios que han intentado cerrar este hueco (mercados inversos, «want lists», buscadores profesionales, personal shoppers de antigüedades, alertas de plataformas, recompensas). Vivos y muertos, modelo, y **por qué** fracasaron o funcionan, con fuente.
- **Cierre:** ≥ 10 precedentes con resultado documentado; patrón explicado.

### L4 · Economía
- De dónde sale el valor, quién paga y cuándo (comisión de éxito, cuota de búsqueda, suscripción, recompensa, margen de compraventa).
- Desintermediación: evidencia publicada sobre fugas en mercados de dos caras y qué la frena.
- Formación de precio sin mercado líquido: teoría (búsqueda, mercados delgados, subastas, tasación hedónica) y evidencia empírica.
- Costes unitarios: qué cuesta un caso cerrado y qué crece con el volumen.
- **Cierre:** modelo de unidad económica por tramo con cada cifra marcada (verificada/deducida/supuesta) y análisis de sensibilidad.

### L5 · Qué significa agéntico
- Definición operativa desde fuentes primarias (documentación de Anthropic, OpenAI, Google; artículos técnicos; ingeniería publicada por quien opera agentes en producción).
- Agente vs. flujo automatizado vs. persona; cuándo compensa; fallos y costes documentados (fiabilidad repetida, inyección de instrucciones, coste en tokens).
- **Cierre:** criterio de decisión explícito y aplicado tarea a tarea al flujo «encontrar–verificar–contactar–negociar–cerrar».

### L6 · Capacidades de IA aplicables
- Fiabilidad demostrada hoy en: identificar un objeto por foto/descripción, encontrar anuncios equivalentes, deduplicar, estimar precio, detectar falsificaciones, redactar contactos multilingües. Benchmarks y precios actuales de API.
- **Cierre:** tabla tarea → fiabilidad con fuente → supervisión necesaria → coste.

### L7 · Límites legales, contractuales y éticos (España/UE)
- Datos personales al buscar y contactar a particulares (RGPD/LOPDGDD), comunicaciones comerciales no solicitadas (LSSI), condiciones de uso y extracción automatizada de plataformas, obligaciones de intermediarios (DSA, DAC7), servicios de pago y dinero de terceros (PSD2), blanqueo de capitales en arte/antigüedades, patrimonio histórico y exportación, especies protegidas (CITES), régimen fiscal de bienes usados, transparencia de IA (Reglamento de IA), consumo y contrato de mediación/agencia.
- **Cierre:** para cada actividad del flujo, qué se puede, qué no y con qué requisitos, citando la norma vigente y su fecha.

### L8 · Confianza y fraude
- Datos de fraude en compraventa entre particulares, falsificaciones, procedencia y bases de objetos robados, custodia de fondos y autenticación. Qué mecanismos funcionan (evidencia sobre reputación y depósito en garantía).
- **Cierre:** riesgos ordenados por probabilidad e impacto por tramo, con mitigación de coste conocido.

### L9 · Creación de empresa y producto
- Arranque de mercados de dos caras, MVP «concierge» o «mago de Oz», evidencia experimental sobre métodos de validación, y la evidencia que los contradice.
- **Cierre:** recomendaciones aplicables con fuente y razón de aplicarlas o no aquí.

### L10 · Impacto ambiental (pequeña)
- ¿La reutilización de objetos de este tipo ahorra recursos de forma medible? ¿Hay efecto rebote?
- **Cierre:** respuesta con estudios de ciclo de vida o constancia de que no hay datos para esta categoría.

### L11 · Qué construir primero (síntesis, no se delega)
- La unidad más pequeña que pruebe lo más incierto con el menor coste y riesgo, derivada de L1–L10.

## 3. Reparto del trabajo

Fase 1 (amplitud, en paralelo). Cada subagente recibe un encargo completo (objetivo, preguntas, fuentes preferidas, formato de salida y límites) y escribe en `agentes/`.

| Agente | Líneas | Modelo | Por qué ese modelo |
|---|---|---|---|
| A1 Demanda y oferta | L1, L2 | Sonnet | Búsqueda de datos bien acotada |
| A2 Precedentes | L3 | Sonnet | Catálogo con criterios fijos |
| A3 Economía y precio | L4 | Opus | Exige juicio teórico |
| A4 Agéntico | L5 | Opus | Exige criterio sobre fuentes técnicas |
| A5 Capacidades de IA | L6 | Sonnet | Benchmarks y precios concretos |
| A6 Legal | L7 | Opus | Interpretación normativa |
| A7 Confianza y fraude | L8 | Sonnet | Datos y mecanismos concretos |
| A8 Empresa, producto e impacto | L9, L10 | Sonnet | Revisión de literatura acotada |

- **Fase 2 · Reevaluación.** Leo todo, actualizo los registros, detecto contradicciones y huecos y te aviso de cualquier cambio de plan.
- **Fase 3 · Profundidad.** Encargos dirigidos a lo más incierto o decisivo que salga de la fase 1.
- **Fase 4 · Síntesis (mía).** Conclusiones, reparto agentes/software/personas y qué construir primero.
- **Fase 5 · Revisión adversarial.** Un agente Opus que no ha visto mi razonamiento ataca el borrador: busca contraevidencia, comprueba cifras contra la fuente y señala saltos lógicos. Corrijo y, si los cambios son sustanciales, repito la revisión.
- **Fase 6 · Informe final** en `informe/`.

## 4. Fuentes previstas (por orden de preferencia)
Normas en BOE y EUR-Lex; documentación oficial de laboratorios de IA; artículos académicos (arXiv, revistas, NBER); informes de reguladores (AEPD, CNMC, Banco de España, SEPBLAC, Europol, EUIPO/OCDE); datos de las propias plataformas (memorias, condiciones de uso); informes sectoriales identificados como tales. Prensa y blogs solo para hechos que no estén en otra parte, marcados como fuente secundaria.

## 5. Estándar de evidencia
Cada afirmación lleva **[V]** verificado (fuente + fecha de la fuente + fecha de consulta), **[D]** deducido (con razonamiento) o **[S]** supuesto. Nada de memoria para hechos cambiantes. Lo no encontrado se declara.

## 6. Límites de esta fase
Solo lectura de internet y escritura local. Sin contactar personas, publicar, crear cuentas, gastar ni tratar datos personales. Los subagentes llevan estos límites en su encargo.

Limitación técnica conocida: la red de este entorno solo deja salir hacia algunos dominios; la búsqueda web y la lectura de páginas sí funcionan (probado el 2026-12-20). Las páginas que exijan acceso con cuenta (Facebook, partes de Reddit, informes de pago) se declaran inaccesibles.

## 7. Registro
- `registro/hallazgos.md` — afirmaciones con marca, fuente y fechas.
- `registro/supuestos.md` — supuestos vivos.
- `registro/preguntas-abiertas.md`
- `registro/decisiones.md` — cambios de plan y su motivo.
