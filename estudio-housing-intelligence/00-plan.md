# Housing Intelligence Engine · Plan de investigación (v1, 2026-12-20)

Encargo: brief «PROJECT: HOUSING INTELLIGENCE ENGINE» pegado por el promotor el 2026-12-20. Delegó las decisiones de método («toma tú las decisiones más sensatas»), así que este plan se ejecuta sin esperar aprobación previa y se revisa sobre la marcha.

## Hipótesis central (a demostrar o refutar)
Identificando suelo infravalorado o infrautilizado, conociendo su capacidad edificatoria, optimizando el diseño y anticipando costes y demanda, se puede vender vivienda entre un 20 % y un 30 % por debajo de comparables sin eliminar la rentabilidad.

Primera descomposición [D]: el precio de venta se compone de suelo, construcción, costes indirectos y financieros, impuestos y margen. Para bajar el precio un 20–30 % hay que identificar qué partida absorbe la reducción y cuánto puede ceder cada una. Esa aritmética, alimentada con datos reales de las cuatro ciudades, decide la hipótesis antes que cualquier software.

## Reparto (fase 1, en paralelo)
| Agente | Alcance | Modelo |
|---|---|---|
| H01 Suelo y geoespacial | Fuentes (Catastro, INSPIRE, PNOA, LiDAR, SIG municipal, inventarios de suelo), acceso y licencias, detección de las cuatro categorías de «vacío», scoring | Sonnet |
| H02 Urbanismo y legal | Marco valenciano (TRLOTUP), estado del planeamiento de Benidorm, Calpe, Alicante y Valencia, CTE, extracción automatizada con trazabilidad, responsabilidad profesional | Opus |
| H03 Arquitectura generativa y construcción | Herramientas (BIM/IFC, Grasshopper, Speckle, Forma, TestFit…), qué produce geometría real, industrializada/modular, fuentes de costes de construcción | Sonnet |
| H04 Mercado y motor financiero | Precios y demanda en las cuatro ciudades, estructura de costes de una promoción con fuentes, impuestos, la aritmética del −20/−30 %, valoración por unidad | Opus |
| H05 Capital, financiación y riesgos | Préstamo promotor y preventas, garantías de cantidades anticipadas, SPV, JV, cooperativas, VPP/VPL y ayudas valencianas y estatales, riesgos | Opus |
| H06 Vivienda existente infrautilizada | Vacías, rehabilitación, activos bancarios y públicos, límites de privacidad, costes de rehabilitación | Sonnet |
| H07 Producto, competencia y modelo de negocio | SaaS / promoción gestionada / marketplace / híbrido, competidores, clientes, precios | Sonnet |

Coordinación (yo): arquitectura técnica y agéntica (reutilizando el estudio de agentes del proyecto de objetos singulares), selección de la zona piloto, consolidación, contradicciones, los 13 entregables. Después, revisión adversarial independiente y corrección antes de entregar.

## Estándar de evidencia
[V] fuente leída con fecha · [V-ext] solo extracto del buscador · [D] deducido · [S] supuesto. Nada de parcelas, superficies, precios ni edificabilidades inventadas.

## Límites
Solo lectura de internet y escritura local. Sin contactar, crear cuentas ni gastar. Sin datos personales (el Catastro protege la titularidad: no se consulta). No se programa la plataforma.

Limitación conocida: la red de la sesión bloquea muchas fuentes oficiales (BOE, INE… comprobado en el estudio anterior). Se usarán extractos del buscador marcados V-ext y se listará qué falta verificar en origen.
