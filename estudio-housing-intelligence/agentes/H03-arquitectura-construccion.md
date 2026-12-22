# H03 · Diseño generativo, herramientas, construcción industrializada y costes (informe PARCIAL)

Consulta: 2026-12-20 y reanudación 2026-12-22. Estado: **parcial, ampliado el 22-12** (ver secciones marcadas 'Actualización 22-12'). La red bloqueó WebFetch en todos los dominios probados (observa.webs.upv.es, testfit.io, docs.finch3d.com, constructiondive.com: ENOTFOUND) y el cupo de WebSearch se agotó tras 8 búsquedas (reinicia 01:30 UTC). Todo lo que sigue procede de **extractos del buscador [V-ext]**, no de páginas leídas. No he usado memoria para precios, productos ni cifras. Tras la reanudación se añadieron licencias, literatura de cumplimiento, MBE/PEC 2026, concursos españoles, márgenes y TestFit; siguen sin verificarse en página [V].

## 1. Resumen
- Precios de TestFit, Forma, Archistar y Finch: hay cifras públicas, pero las fuentes discrepan y ninguna pudo verificarse en página [V-ext].
- Mediciones/IFC/clientes/ahorro independiente de esos productos: sin evidencia obtenida.
- Herramientas propias (IfcOpenShell, Blender, Revit API, etc.) y literatura de layout generation: no investigadas (cupo agotado).
- Coste de construcción CV: el IVE da un PEM de 888 €/m² (jun. 2024) y la contrata se obtiene sumando 13 % GG + 6 % BI. Una fuente periodística cita un MBE un 21,79 % más alto entre dic. 2024 y jul. 2026 [V-ext, sin verificar].
- Industrialización: Tinsa cita ~1.100 €/m² y 20→14 meses para 80 viviendas; BBVA dice que el coste directo no siempre baja [V-ext].
- Katerra: fracaso por expansión, gasto y pérdida de financiación, más que por la tecnología [V-ext].
- Conclusión provisional (sección 6, [D]/[S]): el diseño y la construcción optimizados mueven, con razonamiento propio, del orden de 2–6 pp del precio de venta; no hay evidencia independiente que lo confirme.
- Ninguna fuente hallada respalda que el diseño por sí solo dé 20–30 %.

## 2. Productos de diseño generativo / test-fit

| Producto | Qué genera | IFC/editable | Precio público (extracto) | Clientes | Ahorro/uso real | Marca |
|---|---|---|---|---|---|---|
| TestFit | Plantas/masas, mezcla de unidades y cuenta de resultados en vivo | Revit add-in, DXF, SKP, glTF, CSV; IFC no aparece [V-ext] | Site Solver ~8.000–10.000 $/año; Portfolio ~15.000 $/año; Parking Solver ~175–250 $/mes. Las fuentes discrepan y los precios cambiaron en 2026; Capterra habla de "por usuario" | Ware Malcomb, BSB (fabricante) | Fabricante: 1/3 del tiempo (Ware Malcomb), -75 % ciclo (BSB), 16,7 h por estudio (encuesta propia 2026); sin auditoría independiente | [V-ext] https://www.testfit.io/rtc/testimonials |
| Autodesk Forma (ex Spacemaker) | No verificado | No verificado | Página UE de Autodesk: 212 €/mes, 1.694 €/año, 5.089 €/3 años (extracto; otros campos de precio sin renderizar). TrustRadius da cifras distintas, probablemente de otro producto | No hallado | No hallado | [V-ext] |
| Archistar | Diseño generativo 3D contextual, análisis de parcela y normas, eCheck/AI PreCheck de planos contra zonificación; el fabricante dice "1000s de diseños conformes"; adoptado en "más de 25 ciudades" (fabricante) | No verificado | Contratos anuales; Krowdbase/Capterra: desde 95 $/mes; TechReviewer: 95/345/595 AUD/mes; sin precio oficial claro | Administraciones locales (afirmación del fabricante) | Solo fabricante | [V-ext] |
| Finch 3D | Plantas de unidades y masas con editor; el fabricante dice que genera plantas amuebladas y etiquetadas dentro de Revit; descarga BIM nativo de Revit | Revit sí (fabricante). IFC no verificado | Free / Basic 49 €/mes / Enterprise ~400–1.000 €/mes (terceros discrepan; no claro qué nivel permite exportar BIM) | Autodesk publica un caso de cliente (no leído) | No hallado | [V-ext] |
| Hypar, Parafin, Giraffe, Deepblocks, herramientas españolas/europeas | **No investigados** | | | | | |

Nota: "precio por producto" y "ahorro" por el fabricante no son independientes. No se halló ningún estudio independiente de ahorro de ninguna de estas herramientas.

## 3. Herramientas para construir uno propio (Actualización 22-12)
| Herramienta | Licencia | Headless | Genera o visualiza | Marca |
|---|---|---|---|---|
| IFC / IfcOpenShell | Núcleo LGPL-3.0-or-later, incluido el paquete Python; una wiki indica LGPL+GPL-3.0 (Bonsai/Blender es otra parte; revisar) | No confirmado en las fuentes | Crea y lee IFC (afirmación de proyecto, no leída) | [V-ext] https://wiki.osarch.org/ifcopenshell/ |
| Rhino developer tools / Rhino.Compute | Licencia MIT para herramientas de desarrollador de Rhino; Rhino.Compute no confirmado; Rhino en sí es comercial [S] | No confirmado | No confirmado | [V-ext] https://developer.rhino3d.com/license/ |
| That Open (IFC.js), Speckle, Blender+Geometry Nodes, Revit API, Unreal | **No hallado** | | | Pendiente |

## 4. Plantas residenciales: literatura y normativa (Actualización 22-12)
| Hallazgo | Marca |
|---|---|
| Revisión en Automation in Construction (copia eScholarship, UC Berkeley) clasifica la generación de plantas en bottom-up, top-down y referencial; no se vio su sección de cumplimiento | [V-ext] https://escholarship.org/content/qt42d0s4v3/qt42d0s4v3.pdf |
| Preprint arXiv sobre verificación automática de planos residenciales (solo referencias visibles) | [V-ext] https://arxiv.org/pdf/2607.00015 |
| FloorGen declara que su comprobación IRC es una primera pasada, no una revisión de permiso, y no comprueba enmiendas locales (retranqueos, evacuación, escaleras, alturas) | [V-ext] https://www.producthunt.com/posts/floorgen |
| Tesis CodeCheck (2025): solo Nueva York; ampliar a otras jurisdicciones es trabajo futuro | [V-ext] https://www.academia.edu/144401193/CodeCheck_Accelerating_Architectural_Workflows_Through_Automated_Code_Compliance |
| Patentes de verificación por IA: la variación entre jurisdicciones complica el cumplimiento | [V-ext] https://patents.google.com/patent/US11714940 |
| Inferencia [D]: la evidencia hallada son verificadores parciales, no generadores que garanticen CTE DB-SUA/DB-SI y habitabilidad valenciana. Que un algoritmo cumpla sin arquitecto no está respaldado; se requiere revisión técnica y visado/licencia | [D] |

## 5. Construcción industrializada (España y fuera)

| Dato | Valor | Fuente / marca |
|---|---|---|
| Plazo promoción de 80 viviendas | ~20 meses tradicional vs ~14 industrializado | Tinsa, blog sin fecha visible [V-ext] |
| Coste estándar industrializado | ~1.100 €/m², dependiente de distancia fábrica-parcela | Tinsa [V-ext] |
| Casas pequeñas de catálogo (26 y 39,9 m²) | 682–779 €/m² con IVA | idealista, un fabricante; no extrapolable [V-ext] |
| Coste directo vs tradicional | "no siempre inferior"; la escala podría abaratarlo | BBVA [V-ext] |
| Limitación | Las ventajas pierden valor sin suelo disponible | idealista [V-ext] |
| Norma | España aprobó su primera norma oficial de construcción industrializada | idealista [V-ext] |
| Informes a consultar | UPF-BSM 2025 "impactos construcción industrializada"; Alimarket 2026; PERTE Vivienda (Moncloa) | Solo títulos [V-ext] |
| Katerra (EE. UU.) | Quiebra 7 jun. 2021 tras gastar >2.000 M$ en ~6 años; SoftBank invirtió 2.000 M$ (2018–2020); sin nueva inyección no pudo avalar sus obras (Axios); críticos señalan expansión vertical y demanda inestable para las fábricas | ConstructionDive, Architect, Axios [V-ext] |

Actualización 22-12, concursos en España [V-ext, Alimarket, fechas no verificadas salvo Cunovesa]: Modultec (Asturias, grupo Imasa) entró en concurso y luego lo superó (https://www.alimarket.es/construccion/noticia/215632/modultec-supera-concurso); Smartliving Barcelona declarada en concurso sin masa (https://www.alimarket.es/construccion/noticia_amp/402768/la-especialista-en-construccion-modular-industrializada-smartliving-entra-en-concurso); PMP negocia su continuidad (https://www.alimarket.es/construccion/noticia_amp/435409/la-especialista-en-viviendas-industrializadas-pmp-negocia-para-garantizar-su-continuidad). Empresas activas con coste/m² propio y ahorro independiente: **no hallados**.

## 6. Costes de construcción residencial en la Comunitat Valenciana

| Concepto | Valor | Fuente / marca |
|---|---|---|
| PEM IVE, vivienda protegida, jun. 2024 | 888 €/m² construido | Informe UPV/Five, citado en extracto [V-ext] |
| De PEM a contrata | PEM +13 % GG +6 % BI (≈ ×1,19) | Mismo informe [V-ext] |
| Informe UPV 2026 | Plurifamiliar: MBE × 1,19, sin suelo, honorarios ni tasas | Extracto [V-ext] |
| MBE sept. 2021 | 605 → 685 €/m² (+13 %) | Prensa citada en búsqueda, antiguo [V-ext] |
| Evolución | MBE +21,79 % entre dic. 2024 y jul. 2026 | Fuente no identificada [V-ext, contradictoria] |
| Efecto DANA | +100 €/m² desde las inundaciones (Vozpópuli); 780→880 €/m² (oct. 2024 a ago.), magnitud no aclarada | [V-ext] |
| OCU 2026 | 890–1.260 (unidad poco clara) para edificio entre medianeras | [V-ext, dudoso] |
| Generador CYPE | Sin cifra para Valencia; depende de las variables | [V-ext] |
| PEC IVE 2026 plurifamiliar | 1.131 €/m² construido (jun. 2026) = MBE×1,19, lo que implica MBE ≈ 950 €/m² [D] | Informe UPV vía extracto [V-ext] |
| Márgenes de constructora | Coeficientes GG 13 % + BI 6 %. Margen EBITDA de la construcción: OHLA 7,0 % (2025), Sacyr 4,9 % (1T 2025); son grandes grupos, no promotoras residenciales | [V-ext] OHLA/Sacyr; la media sectorial no se halló |
| Índices INE/Ministerio | INE publica índices de materiales y mano de obra (sin cifra 2026 obtenida); el índice del extracto con +5,8 % es de Portugal y no aplica | [V-ext] |

Distinción: PEM (sin GG ni BI) ≈ 888 €/m²; contrata ≈ 888×1,19 ≈ 1.057 €/m² [D, jun. 2024]; coste total del promotor suma además honorarios, licencias, seguros y financiación [S: típicamente +15–25 %, sin fuente].

## 7. Conclusión: ahorro sobre el precio de venta (provisional)
[D/S], sin evidencia independiente. Si la construcción es ~35–45 % del precio de venta [S] y el diseño optimizado ahorra 3–8 % del coste de obra [S], el efecto es ~1–3,5 pp; la industrialización, si entrega un 5–10 % de ahorro directo [S, contrapuesto a BBVA], añade ~2–4 pp, pero con riesgo de capital y escala (Katerra). Total plausible: ~2–6 pp. Un 20–30 % exige suelo barato, menor beneficio o ayudas, no diseño.

## 8. Tabla de hallazgos
| ID | Afirmación | Marca | URL | Fecha fuente | Consulta |
|---|---|---|---|---|---|
| H03-01 | TestFit Site Solver 8.000–10.000 $/año, Portfolio ~15.000 $/año; Parking 175–250 $/mes | V-ext | https://testfit.io/pricing ; https://pricingsaas.com/companies/testfit | 2026 (según extracto) | 2026-12-20 |
| H03-02 | Forma 212 €/mes, 1.694 €/año, 5.089 €/3 años | V-ext | https://www.autodesk.com/uk/products/forma-for-buildings/overview | n/d | 2026-12-20 |
| H03-03 | Archistar: contratos anuales; desde 95 $/mes en listados; AI PreCheck en >25 ciudades (fabricante) | V-ext | https://www.archistar.ai/?p=34777 ; https://www.krowdbase.com/software/archistar | n/d | 2026-12-20 |
| H03-04 | Finch: Free/Basic 49 €/mes/Enterprise; descarga BIM Revit | V-ext | https://docs.finch3d.com/readme/faq ; https://illustrarch.com/articles/75056-finch3d-review.html | n/d | 2026-12-20 |
| H03-05 | Katerra quebró en jun. 2021 tras >2.000 M$ gastados | V-ext | https://www.constructiondive.com/news/what-does-katerras-demise-mean-for-the-contech-and-modular-industries/608037/ | 2021 | 2026-12-20 |
| H03-06 | Katerra sin avales tras negarse SoftBank | V-ext | https://www.axios.com/2021/06/08/katerra-bankruptcy-softbank | 2021-06-08 | 2026-12-20 |
| H03-07 | PEM IVE 888 €/m² (jun. 2024); contrata +13 % GG +6 % BI | V-ext | https://descargas.five.es/archivos/Blog/Articulos/Informe_Costes_construccion_VPO.pdf | 2024 | 2026-12-20 |
| H03-08 | Plurifamiliar = MBE×1,19; MBE +21,79 % dic. 2024–jul. 2026 | V-ext | https://observa.webs.upv.es/wp-content/uploads/2026/08/Informe_impacto_costes_construccion_en_VPP_GVA.pdf | 2026-08 | 2026-12-20 |
| H03-09 | DANA: +100 €/m² en coste de construcción | V-ext | https://www.vozpopuli.com/espana/comunidad-valenciana/el-coste-de-la-construccion-sube-100-euros-por-metro-cuadrado-desde-las-inundaciones-en-valencia.html | n/d | 2026-12-20 |
| H03-10 | Industrializado ~1.100 €/m²; 80 viv. 20→14 meses | V-ext | https://www.tinsa.es/blog/arquitectura/la-vivienda-industrializada-reclama-su-lugar-en-el-real-estate | n/d | 2026-12-20 |
| H03-11 | Coste directo industrializado no siempre inferior | V-ext | https://www.bbva.com/es/empresas/construccion-industrializada-el-cambio-estructural-que-el-sector-ya-no-puede-aplazar/ | n/d | 2026-12-20 |
| H03-13 | IfcOpenShell LGPL-3.0+ | V-ext | https://wiki.osarch.org/ifcopenshell/ | n/d | 2026-12-22 |
| H03-14 | PEC IVE 2026 = 1.131 €/m², MBE×1,19 | V-ext | https://observa.webs.upv.es/wp-content/uploads/2026/08/Informe_impacto_costes_construccion_en_VPP_GVA.pdf | 2026 | 2026-12-22 |
| H03-15 | TestFit exporta Revit/DXF/SKP/glTF/CSV; ahorros según fabricante | V-ext | https://www.testfit.io/rtc/testimonials | 2026 | 2026-12-22 |
| H03-16 | Smartliving, Modultec, PMP: concursos en industrializada | V-ext | https://www.alimarket.es/construccion/noticia_amp/402768/la-especialista-en-construccion-modular-industrializada-smartliving-entra-en-concurso | n/d | 2026-12-22 |
| H03-17 | Margen construcción OHLA 7,0 % (2025), Sacyr 4,9 % | V-ext | https://www.estrategiasdeinversion.com/actualidad/noticias/bolsa-espana/ohla-regresa-al-beneficio-y-dispara-un-364-su-n-894177 | 2026 | 2026-12-22 |
| H03-18 | Verificadores de planos son parciales y locales | V-ext | https://www.producthunt.com/posts/floorgen | n/d | 2026-12-22 |
| H03-12 | Ahorro de diseño+construcción ≈ 2–6 pp del precio de venta | D/S | n/a | n/a | 2026-12-20 |

## 9. Lo que no se encontró
- Páginas leídas [V]: ninguna (red bloqueada; hay que permitir en la red de la sesión testfit.io, docs.finch3d.com, observa.webs.upv.es, constructiondive.com y similares).
- Hypar, Parafin, Giraffe, Deepblocks y herramientas europeas; clientes declarados y ahorro independiente de todos.
- Licencias de That Open, Speckle, Blender, Revit API y Unreal; ejecución headless de todas; estudios académicos de layout generation leídos (solo títulos).
- Empresas modulares españolas con coste por m² y cierres españoles; Alimarket/UPF-BSM no leídos.
- Márgenes reales de constructora; índices INE/Ministerio; tabla IVE 2025–2026 oficial; módulos de colegios de arquitectos.

## 10. Preguntas abiertas
1. ¿El MBE actual del IVE (2026) y cuál es la fuente exacta del +21,79 %?
2. ¿Qué nivel de TestFit/Finch/Forma exporta IFC y mediciones?
3. ¿Existe algún estudio independiente de ahorro con diseño generativo?
4. ¿Cuánto del coste lo determina el suelo y no el diseño en Benidorm, Calpe, Alicante y Valencia?
5. ¿Qué empresas españolas de industrialización han cerrado o están viables?
