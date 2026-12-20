# Modelo de compraventa con inventario por pieza (nicho tipo vajilla/recambio). Todos los parámetros son supuestos [S].
# E_h = (s*(P*(1-f) - E) - C) / (h_a + s*h_s)
# P precio de venta, f comisión plataforma/pasarela, E coste de embalaje no repercutido,
# C coste de compra por pieza, s prob. de venderse en 12 meses (sell-through), h_a horas por pieza adquirida, h_s horas por venta.
def eh(P,f,E,C,s,ha,hs): return (s*(P*(1-f)-E)-C)/(ha+s*hs)
base=dict(P=25,f=0.10,E=3,C=4,ha=0.25,hs=0.3)
print("P\\s", [0.2,0.4,0.6,0.8])
for P in (15,25,40,80):
    print(P,[round(eh(P,0.10,3,P*0.16,s,0.25,0.3),1) for s in (0.2,0.4,0.6,0.8)])
# volumen y capital para 20.000 €/año con P=25, s=0.6
P,s=25,0.6; C=4
ben_venta=P*0.9-3-C/s
ventas=20000/ben_venta; piezas=ventas/s
print("beneficio por venta",round(ben_venta,1),"ventas/año",round(ventas),"piezas compradas/año",round(piezas),"capital compra/año",round(piezas*C),"horas",round(piezas*0.25+ventas*0.3))
