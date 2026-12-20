# Revisión final del informe v3 · Objetos singulares

Fecha: 2026-12-20. Revisor independiente, sin participación previa en el estudio ni en las revisiones v1 y v2.
Objeto: `informe/informe-v3.md`, contrastado con `revision-adversarial-v1.md`, `revision-adversarial-v2.md`, `correcciones-v1-v2.md`, `correcciones-v2-v3.md`, `calculos/modelo_inventario.py`, `agentes/*.md`, `registro/hallazgos.md` (O-01 a O-09), `registro/supuestos.md`, `registro/fase2-reevaluacion.md` y `00-plan.md` §6.

**Método.**
- He ejecutado `python3 -I calculos/modelo_inventario.py`.
- He cotejado con el script todas las cifras de §1.2 «De bruto a neto», §1.3a y §5.
- He cotejado con A3 §6.2–6.3 y §7 las ocho filas de la tabla de §1.2 y la lectura que las acompaña.
- He comprobado contra `agentes/` y `registro/` cada referencia de v3.
- No he hecho búsquedas externas.

**Resultado del cotejo numérico.**
- **§1.2.** Las ocho filas coinciden con A3: 1,8 · 11,7 · 24,9 · 26,2 · 5,6 · 25,0 · ≈ 17 · 34. También coinciden los 1.900 intentos y los 38 encargos.
- **De bruto a neto.** El script da 9,2–10,7 €/h con la cuota mínima y 10,9–12,4 €/h con tarifa plana. «9–12 €/h netos» es correcto.
- **§1.3a.** La tabla al 16 % coincide celda a celda. Al 30 % da 8,9 y al 10 % da 21,1, como dice v3. La escala también cuadra: 2.667 piezas, 1.600 ventas, 1.147 h, 11.200 € de compras, 5.600 € inmovilizados y 4.480 € en piezas no vendidas.
- **§5.** El inventario (200–500 €) y el ±18 puntos (1,96·√(0,4·0,6/30) ≈ 0,175) son correctos. El total del presupuesto no cuadra con sus partidas (n.º 3).

---

## 1. Estado de los hallazgos de la revisión v2

### 1.1 Parciales de la revisión v1

| nº v1 | Estado | Comprobación |
|---|---|---|
| 4 | Resuelto | El modelo de inventario separa flujo y capital, incluye roturas y stock no vendido, marca k como sin proxy y da su sensibilidad. Declara lo que excluye (almacenaje, devoluciones, REBU y cuota). |
| 5 | Resuelto | El brazo A queda restringido al tramo medio con pericia, y el brazo B pasa a ser el principal. La métrica de s es ahora observable. |
| 19 | Resuelto | La cuota de autónomos está estimada [V-ext, O-07] y aplicada a la fila mixta en el script. |
| 30 | Resuelto | §1.2 explicita H_a + p·H_c y que el envío lo paga el comprador (1,71 € frente a 17,10 €, A3-36). |

### 1.2 Hallazgos nuevos de la revisión v2

| nº v2 | Estado | Comprobación |
|---|---|---|
| 1 | Resuelto | El brazo A se hace solo en el tramo medio, con tickets de 3.000–10.000 € (A3 §7) y pericia. Queda excluido por debajo de 500 €. |
| 2 | Resuelto | §1.2, §1.4 y §7 dicen «marginal» y «no para este fundador». La fila mixta está en neto (9–12 €/h), por debajo del criterio de 15 €/h. |
| 3 | Resuelto | La métrica es la venta a 60 días con su intervalo; s requiere seguimiento de 6–12 meses. |
| 4 | Resuelto | La partida de inventario está alineada con P y k. El total del presupuesto no cuadra con las partidas (nuevo n.º 3). |
| 5 | Resuelto | Flujo y capital están separados, y los costes y la sensibilidad, añadidos. La conclusión que se extrae del modelo excede lo que este muestra (nuevo n.º 1). |
| 6 | Resuelto | B2B: la ventaja es frente al RGPD; el art. 21 de la LSSI no distingue destinatarios [D, a verificar]. |
| 7 | Resuelto | El paso 0 se hace sin cuenta, sin contacto y sin datos del vendedor; las alertas con cuenta las decide el promotor. Es compatible con `00-plan.md` §6. |
| 8 | Resuelto | O-05 a O-09 están registrados, y la discrepancia con F3c-20 está señalada en §6.2. O-09 declara que no tiene URL porque la revisión v1 tampoco la daba: es transparente. |
| 9 | Resuelto | §1.1 está renombrado, las horas pasan a §1.2 y el punto 1 dice «según la lectura de A6, pendiente de consulta legal». |
| 10 | Resuelto | El veto del «se busca» en eBay (F3d-03) y en Marketplace (F3d-04) está añadido, y Wallapop queda como no verificado. |
| 11 | Resuelto | Lleva la marca [D, ausencia en la búsqueda]. |
| 12 | **Parcial** | §2 advierte que los métodos no son comparables. Pero §3 («Aunque la inyección haya bajado al 1–1,4 %») y §4 («baja con cada modelo») vuelven a presentarlo como tendencia, y el «1 %» no figura en O-04 (nuevo n.º 2). |
| 13 | Resuelto | ZenMarket y Buyee aparecen separados (O-08). |
| 14 | Resuelto | Pactum: «no consta que fuera un LLM», con suministros estandarizados y 2021–2023 (§1.1.2, §3). |
| 15 | Resuelto | Dice «manipulación y envío», y el modelo explicita que el envío lo paga el comprador. |
| 16 | Resuelto | La fila de 24,9 €/h está añadida. |
| 17 | Resuelto | 15–20 referencias, 2 plataformas y 20–30 h [S]. |
| 18 | Resuelto | Lleva el título «V-ext salvo que se indique», con Anthropic como [V]. |

Recuento:
- v1: resueltos 4 de 4;
- v2: resueltos 17 y parcial 1 (n.º 12), ninguno sin resolver.

---

## 2. Problemas pendientes

| nº | Ubicación | Tipo | Gravedad | Evidencia | Corrección |
|---|---|---|---|---|---|
| 1 | §1.3a, l. 105: «el nicho solo encaja con **tickets por pieza de 40 € o más y una venta probable (s ≥ 0,4)**» [D] | Conclusión que va más allá de su propio modelo / contradicción interna | **Media** | Con la fórmula del script (k = 16 %), P = 40 € y s = 0,4 dan 17,5 €/h brutos, pero 20.000 €/año exigen unas 3.090 piezas y **≈ 1.140 h**. Eso es lo mismo que el caso P = 25 €, s = 0,6 (1.147 h), que la l. 101 descarta por superar las 800 h. El umbral enunciado no cumple el criterio con el que se acaba de excluir el caso de 25 €. Además, P = 25 € con s = 0,8 requiere unas 860 h, cerca de 800, y contradice el «40 € o más». Con k = 30 %, P = 40 € y s = 0,4 dan 1,6 €/h. Por último, la frase usa €/h brutos, mientras que el criterio de §5 es de 15 €/h netos. | Sustituir por una frase derivada del modelo, por ejemplo: «Para no superar unas 800 h con 20.000 € brutos y compra al 16 %, hacen falta combinaciones como P ≥ 40 € con s ≥ 0,6 (≈ 660 h) o P ≥ 80 € con s ≥ 0,4 (≈ 520 h); con compra al 30 % el umbral sube mucho. Cifras brutas, antes de REBU y cuota.» Opcionalmente, añadir ese cálculo al script. |
| 2 | §3, l. 200: «Aunque la inyección haya bajado al 1–1,4 %»; §4, fila Seguridad: «La tasa de inyección baja con cada modelo» | Contradicción interna / cifra sin registro | Baja | §2 (l. 150) dice que las cifras de agosto y noviembre de 2025 «no son comparables entre sí». «Haya bajado» y «baja con cada modelo» afirman la tendencia que §2 descarta. El «1 %» no está en O-04 ni en §2. Solo aparece en la revisión v1 n.º 10, que lo atribuye al atacante adaptativo, mientras que la revisión v2 atribuye a ese atacante el 1,4 %. | §3: «Aunque la cifra más reciente registrada sea del 1,4 % (nov. 2025, O-04), sigue sin ser cero». §4: «Las cifras publicadas son bajas, pero no comparables entre sí ni nulas». |
| 3 | §5, presupuesto: «total del orden de 1.000–1.500 € para 2–3 meses» | Cifra que no cuadra con sus partidas | Baja | Las partidas suman: inventario 200–500, consulta 200–500, cuota 89 €/mes × 2–3 = 178–267, y pasarela, unas decenas de euros. Dan ≈ 600–1.300 €, no 1.000–1.500 €. | «Del orden de 600–1.300 € más la pasarela», o justificar el colchón. |
| 4 | Título, l. 1: «Informe v2 (2026-12-20)» | Incoherencia interna | Baja | La l. 3 dice «Estado: v3». | «Informe v3». |
| 5 | §1.2, l. 62: «ventas privadas y brókeres (1–5 %)» [A2 #15–17] | Cita imprecisa | Baja | Según A2 #16, las ventas privadas tienen tarifas «no publicadas»; el 1–5 % es de los brókeres de coches (#17). | «Brókeres (1–5 %) y ventas privadas (tarifa negociada, no publicada)». |
| 6 | §3, fila «Buscar en la cola larga»: «los agentes rondan el 85–93 %» | Marca que infla la certeza | Baja | Según A5 §1.2 y A5-34, son cifras de «tablas de terceros, casi todas autodeclaradas» e inconsistentes entre sí. v3 omite esa salvedad. | Añadir «autodeclarado por los fabricantes, tablas de terceros inconsistentes». |
| 7 | §5, paso 2, brazo B: «Una lista pública de referencias buscadas» y venta «a esa lista»; párrafo «Riesgo legal de la prueba» | Omisión legal | Baja | Mantener una lista de espera de compradores con sus datos de contacto es tratamiento de datos personales (RGPD: base jurídica, información y minimización; A6 §2.1). El párrafo de riesgo legal del brazo B cubre la condición de vendedor profesional, la garantía, el REBU y la prevención del blanqueo, pero no esto. No viola los límites de fase, porque el paso 2 es decisión del promotor, pero es un riesgo legal no enunciado en la prueba que se recomienda. | Añadir al riesgo del brazo B: «La lista de espera trata datos de compradores: RGPD (consentimiento o contrato, información del art. 13 y conservación mínima); incluirlo en la consulta legal». |

Recuento: media 1 (n.º 1) · baja 6 (n.º 2–7). Total: 7.

---

## 3. Límites legales y de fase en §5

**Se respetan.**
- **Paso 0.** Se hace sin cuenta, sin contacto y sin datos del vendedor, buscando a mano en webs públicas. Es compatible con `00-plan.md` §6 («sin contactar personas, publicar, crear cuentas, gastar ni tratar datos personales») y con la regla de no hacer extracción automatizada (A6 §2.3). Lo que necesitaría cuenta (las alertas) se reserva al promotor.
- **Paso 1.** Exige contactar con personas, así que se deja como decisión del promotor, con consulta legal previa. Las entrevistas se hacen solo por canales donde la persona haya publicado su búsqueda.
- **Paso 2.** Es condicional a los pasos 0 y 1.
  - El cobro pasa por una pasarela autorizada: nunca hay dinero de terceros en cuenta propia (PSD2 y RDL 19/2018).
  - Se cobra antes de revelar el contacto.
  - Nunca se escribe haciéndose pasar por otro.
  - Se recoge el art. 21 de la LSSI en el brazo A.
  - En el brazo B constan el alta como vendedor profesional y su cuota en el presupuesto.
- **§3.** El contacto se hace solo a anuncios activos, por el canal de la plataforma y con aviso de IA (art. 50 del Reglamento de IA).

**Lo que falta.** La lista de espera del brazo B no menciona el RGPD (n.º 7). Es un riesgo legal sin enunciar, no un incumplimiento de los límites de la fase.

---

## 4. Veredicto

**APTO CON CORRECCIONES MENORES.**

v3 resuelve los 4 parciales de v1 y 17 de los 18 hallazgos nuevos de v2; el n.º 12 queda parcial. Todas las cifras de §1.2, de «De bruto a neto», de §1.3a y del inventario de §5 coinciden con el script y con A3. Las referencias que he comprobado en `agentes/` y en O-01 a O-09 sostienen lo que v3 les atribuye. Se respetan los límites de la fase.

Para darlo por bueno hay que aplicar estas correcciones, que no cambian la conclusión ni la recomendación:
1. **§1.3a, l. 105 (obligatoria).** Reformular el umbral «40 € o más y s ≥ 0,4», que el propio modelo no sostiene: exige unas 1.140 h, como el caso que se descarta. Ver n.º 1.
2. **§3 y §4.** Quitar «haya bajado» y «baja con cada modelo», y el «1 %» sin registro (n.º 2).
3. **§5.** Ajustar el total del presupuesto a la suma de sus partidas (n.º 3).
4. **Título.** Cambiar «v2» por «v3» (n.º 4).
5. **§1.2.** Separar la tarifa de los brókeres de la de las ventas privadas (n.º 5).
6. **§3.** Marcar BrowseComp como autodeclarado (n.º 6).
7. **§5.** Añadir el RGPD de la lista de espera al riesgo legal del brazo B (n.º 7).
