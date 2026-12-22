# Modelos paramétricos del informe v3. TODOS los parámetros son supuestos [S] salvo que se indique.
# Cuota de autónomos 2026 [V-ext]: mínima ~200 €/mes (2.400 €/año); tarifa plana 80 €/mes + MEI ≈ 88,64 €/mes el primer año.
# IVA general 21 % sobre la comisión/cuota cobrada a consumidores [S: tipo general, no verificado en BOE en esta sesión].
CUOTA_ANUAL = {"tarifa plana (año 1)": 88.64*12, "cuota mínima 2026": 200*12}
IVA = 0.21
HORAS_ANUALES = 800  # tiempo parcial, mismo supuesto que A3 §6.3

def neto_por_hora(bruto_h, horas=HORAS_ANUALES, cuota=0.0):
    return (bruto_h*horas - cuota)/horas

print("== T2 mixto (A3 §6.3: 75 € previo + 8 % al éxito, ticket 2.000 €) ==")
# Recalculo A3 con IVA incluido en el precio cobrado: ingresos /1,21
def eh_mixto(p, fee=75, pct=0.08, P=2000, IA=5, X=100, Ha=4, Hc=4, iva=0.0):
    R = (fee + p*pct*P)/(1+iva)
    return (R - IA - p*X)/(Ha + p*Hc)
for p in (0.10, 0.35, 0.50):
    b = eh_mixto(p); bi = eh_mixto(p, iva=IVA)
    print(f"p={p}: bruto sin IVA {b:.1f} €/h | con IVA incluido {bi:.1f} | neto cuota mínima {neto_por_hora(bi,cuota=2400):.1f} | neto tarifa plana {neto_por_hora(bi,cuota=1063.7):.1f}")

print("\n== Inventario por pieza ==")
# E_h = (s*(P*(1-f) - E) - C*(1+r)) / (h_a + s*h_s)
# C = k*P coste de compra (k sin proxy: sensibilidad 10/16/30 %); r = roturas/merma sobre lo comprado;
# E embalaje no repercutido; envío pagado por el comprador [S]. s = prob. de venta en 12 meses.
def eh_inv(P, s, k=0.16, f=0.10, E=3, r=0.05, ha=0.25, hs=0.3):
    return (s*(P*(1-f)-E) - k*P*(1+r)) / (ha + s*hs)
for k in (0.10, 0.16, 0.30):
    print(f"\nCompra al {int(k*100)} % de P   s=0,2 / 0,4 / 0,6 / 0,8")
    for P in (15, 25, 40, 80):
        print(f"  P={P:>3} €:", [round(eh_inv(P, s, k=k), 1) for s in (0.2, 0.4, 0.6, 0.8)])

# Escala y capital para 20.000 €/año brutos con P=25, s=0,6, k=0,16
P, s, k, r = 25, 0.6, 0.16, 0.05
C = k*P*(1+r)
ben_por_pieza_comprada = s*(P*0.9-3) - C
piezas = 20000/ben_por_pieza_comprada; ventas = piezas*s
horas = piezas*0.25 + ventas*0.3
rotacion_meses = 6  # [S] tiempo medio hasta la venta de lo que se vende
capital_rotacion = piezas*C*rotacion_meses/12
stock_muerto_anual = piezas*(1-s)*C
print(f"\nP=25, s=0,6, compra 16 %: piezas compradas/año {piezas:.0f}, ventas {ventas:.0f}, horas {horas:.0f}")
print(f"  flujo de compras/año {piezas*C:.0f} €; capital en rotación (~{rotacion_meses} meses) {capital_rotacion:.0f} €; stock no vendido acumulado/año {stock_muerto_anual:.0f} € de coste")

# Horas al año necesarias para 20.000 € brutos (compra al k %), frente a ~800 h a tiempo parcial
def horas_para(objetivo, P, s, k=0.16, f=0.10, E=3, r=0.05, ha=0.25, hs=0.3):
    b = s*(P*(1-f)-E) - k*P*(1+r)
    if b <= 0: return float('inf')
    piezas = objetivo/b
    return piezas*ha + piezas*s*hs
for k in (0.16, 0.30):
    print(f"\nHoras/año para 20.000 € brutos, compra al {int(k*100)} %   s=0,4 / 0,6 / 0,8")
    for P in (25, 40, 80):
        print(f"  P={P:>3} €:", [(lambda h: "no rentable" if h==float("inf") else round(h))(horas_para(20000, P, s, k=k)) for s in (0.4, 0.6, 0.8)])
