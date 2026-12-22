# H01 · Suelo y geoespacial (informe PARCIAL)

Consulta: 2026-12-20. Limitaciones de la sesión: WebFetch no resuelve catastro.hacienda.gob.es, pnoa.ign.es, dadesobertes.gva.es ni inspire-geoportal.ec.europa.eu (red bloqueada), y la búsqueda se cortó por límite de uso tras 6 consultas. Todo lo "visto" es por tanto extracto de buscador [V-ext]. No se llegó a investigar: planeamiento GVA, cartografía municipal, SEPES/EVha, ICV propio, modelo de edificios IGN, literatura académica, estadísticas de solares. Ver sección "No encontrado".

Marcas: [V] leído · [V-ext] extracto de buscador · [D] deducido · [S] supuesto.

## 1. Resumen

1. Catastro ofrece INSPIRE de parcelas (CP), direcciones (AD) y edificios (BU), con WFS para consulta y ATOM para descarga por municipio [V-ext].
2. Hay discrepancia de licencia: texto oficial de 2016 con condiciones de transformación/no redistribución del dato original (según resumen no oficial) frente a CC BY 4.0 en el Geoportal INSPIRE. Debe resolverse leyendo el texto oficial antes de diseñar nada [V-ext].
3. Titularidad y valores catastrales son datos protegidos: solo con consentimiento expreso, específico y por escrito, o por excepciones legales (Administraciones, notarios, registradores) [V-ext].
4. Existen consulta masiva de datos no protegidos y servicios web SOAP (OVCCallejero, OVCConsulta) [V-ext]; cuotas y condiciones sin verificar.
5. LiDAR en la Comunitat Valenciana: 1.ª cobertura 2009 y 2.ª cobertura vuelo oct-nov 2015 (0,5 pts/m², provincia de Valencia) publicadas por GVA con atribución CC BY 4.0 [V-ext]; Castellón 2017 a 1 pt/m². Alicante: no verificado.
6. Nota simple registral exige interés legítimo acreditado; precio citado por blog: 9,02 EUR/finca (no oficial); no se encontró vía de automatización legítima [V-ext].
7. No se verificó ninguna fuente de planeamiento, suelo público ni estadística de solares vacantes. No se inventa ninguna cifra.
8. Conclusión provisional [D]: la detección "físicamente vacía" y "catastralmente sin construcción" es automatizable con datos abiertos; "jurídicamente disponible" y "realmente edificable" requieren consulta registral/municipal y persona. Es el cuello de botella real.

## 2. Fuentes

### 2.1 Tabla de fuentes

| Fuente | Datos | Formato/API | Licencia | Automatizable | Coste | Marca |
|---|---|---|---|---|---|---|
| Catastro INSPIRE CP (parcelas) | Geometría de parcela catastral | WFS (consulta) y ATOM (descarga por municipio) | Licencia de acceso y uso INSPIRE v1.0 (jul 2016); Geoportal INSPIRE indica CC BY 4.0 DG Catastro. Discrepancia | Sí (ATOM masivo; WFS no apto para masivo) | No indicado; presumible gratuito [S] | [V-ext] |
| Catastro INSPIRE BU (edificios) | Edificios (WFS actualización continua) | WFS/ATOM | Ídem | Sí | Ídem | [V-ext] |
| Catastro INSPIRE AD (direcciones) | Direcciones; ATOM por municipio, regeneración aprox. cada 6 meses | WFS/ATOM | Ídem | Sí | Ídem | [V-ext] |
| Catastro consulta masiva datos NO protegidos | Datos descriptivos sin titularidad ni valor | XML entrada/salida (XSD publicados); resultado asíncrono, normalmente menos de ~1 h | Condiciones Sede Electrónica (sin leer) | Parcial (usuario registrado) | No verificado | [V-ext] |
| Catastro servicios web (OVCCallejero SOAP, OVCConsulta WCF, certificación descriptiva y gráfica) | Callejero, consulta por RC, certificación | SOAP/WCF | No verificado | Sí, con límites desconocidos | No verificado | [V-ext] |
| GVA datos abiertos: LiDAR 2009 CV (tiles 2 km), 2015 Valencia (0,5 pts/m²), 2017 Castellón (1 pt/m²), MDT/MDS derivados (2016-2017) | Nubes de puntos y modelos | Descarga | CC BY 4.0 con atribución PNOA-LiDAR; condiciones ICV enlazadas, no leídas | Sí | Gratuito presumible [S] | [V-ext] |
| CNIG/IGN PNOA-LiDAR | Cobertura nacional; 3.ª cobertura 2022-2026 especificada a 5 pts/m² | Centro de Descargas | Una presentación IDEE 2019 enlaza CC BY 3.0 ES; vigente sin verificar | Sí | No verificado | [V-ext] |
| ICV (Institut Cartogràfic Valencià) | Cartografía y vuelos propios; BOE 2024 menciona vuelo ICV 2024 aportado al IGN | No verificado | ICV recomienda CC BY 4.0 por defecto para sus publicaciones | No verificado | No verificado | [V-ext] |
| Registro de la Propiedad (nota simple) | Titular, cargas, descripción registral | Portal registradores.org / presencial | Publicidad formal con interés legítimo acreditado (art. 221 LH, 332 RH) | No de forma legítima en masa [D] | 9,02 EUR/finca (blog Bankinter, dic 2024, no oficial) | [V-ext] |
| Planeamiento GVA / SIU Ministerio | no verificado | no verificado | no verificado | no verificado | no verificado | NO ENCONTRADO |
| Cartografía municipal (4 ciudades) | no verificado | no verificado | no verificado | no verificado | no verificado | NO ENCONTRADO |
| Suelo público (SEPES/Casa 47, EVha, municipal) | no verificado | no verificado | no verificado | no verificado | no verificado | NO ENCONTRADO |
| Modelo de edificios IGN | no verificado | no verificado | no verificado | no verificado | no verificado | NO ENCONTRADO |

### 2.2 Observaciones
- ATOM es la vía de carga masiva; WFS no [V-ext]. Para un prototipo en cuatro municipios, ATOM por municipio basta [D].
- Catastro INSPIRE CP/BU no incluye titularidad [D, coherente con que sea dato protegido; confirmar en esquema].
- Superficie construida, año y uso están en Catastro descriptivo (consulta/masiva de datos no protegidos) [D, confirmar campos exactos en XSD].
- Cobertura LiDAR para Alicante provincia, y para Benidorm/Calpe, no verificada. Antigüedad 2015 implica que edificación posterior no aparece: sirve para pre-filtro, no para afirmar "vacío hoy" [D].

## 3. Cuatro categorías (criterios operativos)

| Categoría | Criterio operativo propuesto | Fuente | Automático | Requiere consulta | Requiere persona/autorización |
|---|---|---|---|---|---|
| A. Físicamente vacía | Parcela con altura MDS−MDT bajo umbral y sin huella edificada en ortofoto reciente | LiDAR/MDS-MDT, PNOA, BU | Sí, con revisión de muestra [D] | No | Validación visual |
| B. Catastralmente sin construcción | Parcela urbana sin edificio en BU / sin construcciones en descriptivo | Catastro CP+BU+descriptivo | Sí | No | No |
| C. Jurídicamente disponible | Titularidad, cargas, voluntad de vender | Titularidad: dato protegido; nota simple con interés legítimo; voluntad: contacto | No | Nota simple por finca | Sí: interés legítimo, contacto con propietario |
| D. Realmente edificable | Clasificación y calificación, gestión pendiente (unidad de ejecución, cesiones), licencias, afecciones | Planeamiento municipal/GVA, certificado/cédula urbanística | Parcial (si hay capa georreferenciada) | Cédula/consulta urbanística municipal | Técnico urbanista |

Regla [D]: A y B discrepan con frecuencia (solar catastral con edificio no declarado, o parcela con construcción catastral pero ruinosa/demolida). Se debe medir y reportar la tasa de discordancia A vs B en el piloto en vez de asumirla.

## 4. Detección y trabajos existentes
No se pudo buscar literatura ni productos (Catastro+LiDAR+planeamiento). Pendiente. Detección propuesta [D/S]:
- Solares: B ∩ A, clasificados por suelo urbano.
- Infrautilización: edificabilidad consumida (m² construidos Catastro / superficie parcela) frente a edificabilidad permitida (planeamiento); requiere planeamiento digital, no disponible aún en esta investigación.
- Sustitución/rehabilitación: año de construcción, estado, altura vs permitida, régimen de propiedad horizontal (PH dificulta sustitución) [S].
- Suelo urbanizable pendiente: planeamiento + estado de gestión; sin fuente verificada.
- Densificación: edificabilidad residual positiva y parcela con cargas mínimas.

## 5. Scoring de oportunidades (propuesta)

| Variable | Fuente | Determinista |
|---|---|---|
| Parcela vacía física (altura MDS−MDT, huella) | LiDAR + PNOA | Sí (con error medible) |
| Sin edificación catastral | Catastro BU/CP | Sí |
| Superficie, forma, frente | Catastro CP | Sí |
| Clasificación/calificación | Planeamiento | Sí si hay capa; si no, manual |
| Edificabilidad máxima, alturas, usos | Ordenanzas | Parcial (parseo de normas, revisión humana) |
| Edificabilidad consumida | Catastro descriptivo | Sí |
| Gestión pendiente / cargas urbanísticas | Planeamiento/ayto. | No |
| Titularidad pública/privada | Inventarios públicos; resto protegido | Parcial |
| Cargas registrales | Nota simple | No (coste por finca) |
| Afecciones (costas, inundación, patrimonio) | Capas sectoriales (no investigadas) | Parcial |
| Precio de suelo / comparables | Mercado (fuera de H01) | No |
| Voluntad de venta | Contacto | No |

Los pesos son hipótesis [S]; deben calibrarse con operaciones reales. Estructura recomendada: filtros duros (clasificación, afecciones) y luego puntuación ponderada, con campo de "grado de evidencia" por variable.

## 6. Limitaciones legales
- Titularidad y valor catastral son datos protegidos (art. 51 TRLCI, RDL 1/2004); acceso con consentimiento expreso, específico y por escrito, salvo excepciones legales (Administraciones, notarios y registradores para identificar inmuebles) [V-ext, fuentes secundarias: aepd.es, apdcat, Defensor del Pueblo, Consejo de Transparencia]. Texto vigente por verificar en BOE (modificado varias veces).
- Todos pueden consultar datos no protegidos [V-ext].
- Registro: publicidad formal solo con interés legítimo acreditado; el registrador puede denegar (BOE-A-2026-294, BOE-A-2016-7883) [V-ext]. Las notas simples no deben usarse para tratamiento masivo/prospección [D; confirmar con jurista].
- RGPD: cruzar titular con parcela crea tratamiento de datos personales (finalidad, base jurídica, minimización) [D]. No analizado con fuentes; pendiente de revisión jurídica.
- Licencia Catastro: ver discrepancia; riesgo de redistribución sin transformar [V-ext].

## 7. Estadísticas de solares vacantes
No se encontró ninguna estadística oficial ni estudio para Benidorm, Calpe, Alicante o Valencia (no se llegó a buscar). No se aporta cifra.

## 8. Hallazgos

| ID | Afirmación | Marca | URL | Fecha fuente | Consulta |
|---|---|---|---|---|---|
| H01-01 | Catastro ofrece INSPIRE CP, AD, BU con WFS y ATOM; WFS no apto para masivo, ATOM sí | V-ext | https://www.catastro.hacienda.gob.es/webinspire/index.html | n/d | 2026-12-20 |
| H01-02 | Licencia de acceso y uso INSPIRE v1.0 (jul 2016) para CP, AD, BU | V-ext | https://www.catastro.hacienda.gob.es/webinspire/ | 2016 | 2026-12-20 |
| H01-03 | Geoportal INSPIRE indica CC BY 4.0 DG Catastro para parcelas, en tensión con las condiciones de transformación | V-ext | https://inspire-geoportal.ec.europa.eu/srv/api/records/ES_SDGC_CP_WFS | n/d | 2026-12-20 |
| H01-04 | ATOM de direcciones: ficheros por municipio, regeneración aprox. semestral | V-ext | https://www.catastro.hacienda.gob.es/webinspire/ | n/d | 2026-12-20 |
| H01-05 | Consulta masiva de datos no protegidos (XML, resultado asíncrono ~1 h) | V-ext | https://www.catastro.hacienda.gob.es/ayuda/masiva/ayuda_masiva_tit.htm | n/d | 2026-12-20 |
| H01-06 | Servicios SOAP/WCF de Catastro (OVCCallejero, OVCConsulta, certificación) | V-ext | https://www.catastro.hacienda.gob.es/ws/WCFservices_Consulta.pdf | n/d | 2026-12-20 |
| H01-07 | Titularidad y valor catastral son datos protegidos; acceso con consentimiento escrito salvo excepciones | V-ext | https://www.catastro.hacienda.gob.es/ayuda/rdl1_2004_2.htm | n/d (RDL 1/2004) | 2026-12-20 |
| H01-08 | GVA publica LiDAR 2009 CV, 2015 Valencia 0,5 pts/m² (vuelo oct-nov 2015), 2017 Castellón 1 pt/m², MDT/MDS 2016-17, con atribución PNOA-LiDAR CC BY 4.0 | V-ext | https://dadesobertes.gva.es/va/dataset/lidar-2015-de-05-puntos-por-metro-cuadrado-de-la-provincia-de-valencia | n/d | 2026-12-20 |
| H01-09 | ICV recomienda CC BY 4.0 por defecto en sus publicaciones; no todos los datasets IDEV comparten términos | V-ext | https://idev.gva.es/documents/164854850/177660478/Infografia_publicar_datos_cast/fe1b8310-be53-4146-b856-537de7dcb799 | n/d | 2026-12-20 |
| H01-10 | PNOA-LiDAR 3.ª cobertura (2022-2026) especificada a 5 pts/m²; BOE 2024 menciona vuelo anual ICV 2024 dentro de acuerdo con IGN | V-ext | https://www.boe.es/boe/dias/2024/10/02/pdfs/BOE-A-2024-19878.pdf | 2024-10-02 | 2026-12-20 |
| H01-11 | Licencia PNOA-LiDAR citada como CC BY 3.0 ES en presentación IDEE 2019; vigente por verificar | V-ext | https://idee.es/resources/presentaciones/JIIDE19/dia_24/AUDITORIO_PRINCIPAL/1.Sesion_1_Nuevos_Desarrollos/2_MapaLidar_JIIDE2019.pdf | 2019 | 2026-12-20 |
| H01-12 | Publicidad registral requiere interés legítimo acreditado (arts. 221 LH, 332 RH); registrador puede denegar | V-ext | https://www.boe.es/boe/dias/2026/01/05/pdfs/BOE-A-2026-294.pdf | 2026-01-05 | 2026-12-20 |
| H01-13 | Nota simple 9,02 EUR/finca según blog (no oficial) | V-ext | https://www.bankinter.com/blog/finanzas-personales/nota-simple-registro-propiedad | 2024-12 | 2026-12-20 |
| H01-14 | Cruzar A/B/C/D exige personas y consultas en C y D; A y B son automatizables | D | n/a | n/a | 2026-12-20 |

## 9. Lo que no se encontró (no investigado o inaccesible)
- Visor/servicio de planeamiento de GVA y SIU del Ministerio (búsqueda fallida por límite de uso).
- Cartografía y datos abiertos de Benidorm, Calpe, Alicante, Valencia.
- Inventarios de suelo público (SEPES/Casa 47, EVha, municipales).
- Modelo de edificios del IGN; cobertura LiDAR en Alicante; fechas exactas de 3.ª cobertura en CV.
- Literatura académica y productos sobre detección con Catastro+LiDAR+planeamiento.
- Estadísticas de solares vacantes en las cuatro ciudades.
- Tarifa oficial de nota simple; texto íntegro de la licencia Catastro; costes de servicios.
- Páginas oficiales no leídas por bloqueo de red (hosts: www.catastro.hacienda.gob.es, pnoa.ign.es, dadesobertes.gva.es, inspire-geoportal.ec.europa.eu): todo es extracto de buscador.

## 10. Preguntas abiertas
1. ¿Qué condición manda en Catastro INSPIRE: CC BY 4.0 o la licencia 2016 con transformación? Afecta a si el producto puede mostrar la geometría original.
2. ¿Existe capa de planeamiento georreferenciada con calificación y edificabilidad para los cuatro municipios, y en qué licencia?
3. ¿Qué cobertura y año de LiDAR hay en Benidorm y Calpe (Alicante)?
4. ¿Qué base jurídica RGPD permitiría cruzar titular y parcela para prospección? ¿Basta la vía de contacto previo a través de agentes?
5. ¿Qué tasa de discordancia hay entre "vacía física" y "sin construcción catastral" en una muestra real?
6. Autorizar a H01 a seguir con dominios oficiales desbloqueados para completar el informe.
