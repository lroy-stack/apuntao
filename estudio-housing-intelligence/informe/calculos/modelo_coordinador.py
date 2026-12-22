#!/usr/bin/env python3
"""Modelo del coordinador (independiente de h04). Sin dependencias. Uso: python3 modelo_coordinador.py
Euros sin IVA, antes de Impuesto sobre Sociedades. V = leído en origen; V-ext = extracto; D = deducido; S = supuesto."""

# ---- PRECIO VPP (V: Decreto 180/2024, arts. 38 y 39; V-ext: módulo 2026) ----
MODULO = 2568.0                      # EUR/m2 útil
P_GARAJE = 25*0.60*MODULO            # tope: 25 m2 al 60 %
P_TRASTERO = 8*0.60*MODULO           # tope: 8 m2 al 60 %
UTIL_CCC = 1.30                      # V: IVE vía informe UPV (1 m2 útil = 1,30 m2 ccc)
TOPE_SUELO = 0.15                    # V: art. 38.1

# ---- COSTES ----
PEC = {"favorable": 1131, "central": 1250, "adverso": 1451}  # V (UPV/IVE jun-2026, SIN bajo rasante); S (+10 %); V-ext (Grupo ST)
PEC_SOTANO = {"favorable": 550, "central": 700, "adverso": 850}   # S: sin fuente sólida
M2_PLAZA, M2_TRASTERO = 30, 6        # S
INDIRECTOS = {"favorable": .15, "central": .18, "adverso": .21}   # S: honorarios, ICIO, tasas, seguros, AJD, imprevistos s/obra
COMERCIAL = {"favorable": .015, "central": .025, "adverso": .035} # S s/ventas
FINANC = {"favorable": .025, "central": .040, "adverso": .060}    # S s/(obra+indirectos)
n = lambda x: f"{x:,.0f}".replace(",", ".")
pc = lambda x: f"{100*x:.1f} %".replace(".", ",")

def promocion(venta_util, publico_util, plazas, trasteros, suelo_dinero, e, modulo=MODULO, vende_anejos=True, x_obra=1.0):
    """venta_util: m2 útiles que se venden; publico_util: m2 útiles entregados a la Administración como pago del suelo."""
    ing = venta_util*modulo + (plazas*25*.6*modulo + trasteros*8*.6*modulo if vende_anejos else 0)
    obra = ((venta_util+publico_util)*UTIL_CCC*PEC[e] + (plazas*M2_PLAZA + trasteros*M2_TRASTERO)*PEC_SOTANO[e])*x_obra
    ind = obra*INDIRECTOS[e]; com = ing*COMERCIAL[e]; fin = (obra+ind)*FINANC[e]
    coste = obra+ind+com+fin+suelo_dinero
    return dict(ingresos=ing, obra=obra, coste=coste, beneficio=ing-coste, margen=(ing-coste)/ing)

if __name__ == "__main__":
    print("## 1. Precio máximo de una vivienda protegida con anejos (módulo 2.568)")
    for u in (45, 60, 75, 90):
        print(f"  {u} m2 útiles: vivienda {n(u*MODULO)} + garaje {n(P_GARAJE)} + trastero {n(P_TRASTERO)} = {n(u*MODULO+P_GARAJE+P_TRASTERO)}")
    m = MODULO/UTIL_CCC
    print(f"  módulo en m2 ccc: {n(m)} (con 1,25: {n(MODULO/1.25)}; con el coeficiente 0,75 del art. 38: {n(MODULO*.75)})")

    print("\n## 2. Rebaja del módulo VPP frente a cada referencia de Alicante (EUR/m2; superficies no homogéneas)")
    for nom, p in (("Brains, obra nueva ofertada", 3806), ("Notariado, nueva (sin confirmar)", 2763), ("idealista, oferta general", 2740),
                   ("Housfy, obra nueva", 2570), ("Notariado, general", 1982), ("Soc. Tasación, obra nueva", 1859)):
        print(f"  {nom} {n(p)}: {pc(m/p-1)}")

    print("\n## 3. Suelo pagado o pedido por vivienda en operaciones públicas de VPP")
    ops = [("Alicante, c/ Ceuta 5 (adjudicada)", 562282.21, 32), ("Gandia, Montdúver 58 (adjudicada)", 1650382, 70),
           ("Sant Joan d'Alacant, 3 parcelas (adjudicada)", 3.1e6, 126), ("San Vicente, 4 parcelas (en licitación)", 1622761, 80),
           ("Alicante, Rabasa, 2 parcelas (en licitación)", 642994, 30), ("València, permuta Domio (discutida)", 7980007.88, 206)]
    for nom, s, v in ops: print(f"  {nom}: {n(s)} / {v} = {n(s/v)} por vivienda")
    print(f"  Comprobación Ceuta: 562.282,21 / 234,7 m2 útiles = {n(562282.21/234.7)} por m2 útil (módulo anterior: 2.400)")

    print("\n## 4. Caso tipo Ceuta: 32 viviendas, 6 (234,7 m2) entregadas; 26 plazas y 26 trasteros")
    print("   S: 24 viviendas de 62 m2 y 2 de 45 m2 útiles en venta")
    venta, pub = 24*62+2*45, 234.7
    print("| Escenario | Ingresos | Obra | Beneficio | Margen | Margen sin vender anejos | Margen con obra +15 % | Margen con módulo 2.400 |\n|"+"---|"*8)
    for e in PEC:
        r = promocion(venta, pub, 26, 26, 0, e)
        print(f"| {e} | {n(r['ingresos'])} | {n(r['obra'])} | {n(r['beneficio'])} | {pc(r['margen'])} | {pc(promocion(venta,pub,26,26,0,e,vende_anejos=False)['margen'])} | {pc(promocion(venta,pub,26,26,0,e,x_obra=1.15)['margen'])} | {pc(promocion(venta,pub,26,26,0,e,modulo=2400)['margen'])} |")
    print("  Sin sótano (posible reducción, DA 9.ª Ley 6/2026):", "; ".join(f"{e} {pc(promocion(venta,pub,0,0,0,e)['margen'])}" for e in PEC))
    lo, hi = 800, 2500
    for _ in range(60):
        mid=(lo+hi)/2; PEC["_"]=mid
        for d in (PEC_SOTANO, INDIRECTOS, COMERCIAL, FINANC): d["_"]=d["central"]
        if promocion(venta,pub,26,26,0,"_")["margen"]>.15: lo=mid
        else: hi=mid
    print(f"  PEC sobre rasante que deja un 15 % de margen (resto central): {n(lo)} EUR/m2 ccc")
    lo, hi = 800, 2500
    for _ in range(60):
        mid=(lo+hi)/2; PEC["_"]=mid
        if promocion(venta,pub,26,26,0,"_")["margen"]>0: lo=mid
        else: hi=mid
    print(f"  PEC de beneficio cero: {n(lo)} EUR/m2 ccc")
    for d in (PEC, PEC_SOTANO, INDIRECTOS, COMERCIAL, FINANC): d.pop("_")

    print("\n## 5. Financiación del caso tipo (central)")
    r = promocion(venta, pub, 26, 26, 0, "central"); prest=.65*r["coste"]; valor=r["ingresos"]+pub*MODULO
    print(f"  coste sin suelo {n(r['coste'])}; préstamo al 65 % (V-ext, banca 60-70 %) {n(prest)}; capital {n(r['coste']-prest)}")
    print(f"  preventas para la vía a) de la EBA (V: precio vendido >= 50 % del préstamo): {n(prest*.5)} = {pc(prest*.5/r['ingresos'])} de las ventas, ~{prest*.5/(r['ingresos']/26):.1f} de 26 viviendas")
    print(f"  capital para la vía b) de la EBA (V: 25 % del valor terminado): {n(.25*valor)}")
    print(f"  prueba conjunta: obra +15 % y 12 meses más de financiación (S: +3 % s/obra): margen {pc((r['ingresos']-(r['coste']+r['obra']*.15*1.18+r['obra']*.03))/r['ingresos'])}")

    print("\n## 6. Venta libre, cálculo hacia atrás con sótano incluido (80 m2 ccc por vivienda, 1 plaza y 1 trastero)")
    print("   Contrata 1.451 sobre rasante (V-ext), Benidorm x1,15 (S); sótano 700; anejos vendidos en 20.000 (S); beneficio 18 %, com. 4 %, suelo con gastos 24,8 % (H04)")
    P = {"València": 4575, "Alicante (Brains)": 3806, "Alicante (Notariado, sin confirmar)": 2763, "Benidorm": 5075, "Calp": 4670}
    print("| Ciudad | Precio | Suelo máx. a mercado | a −20 % | a −25 % | a −30 % | Recorte de suelo −20/−25/−30 % | Beneficio con suelo de mercado y −25 % |\n|"+"---|"*8)
    for c, p in P.items():
        k = 1451*(1.15 if c=="Benidorm" else 1)*80 + 36*700
        k *= 1.1966*1.048                       # indirectos y financiación base de H04
        ing = lambda d: (p*80+20000)*(1-d)
        L = lambda d: (ing(d)*.78-k)/1.248/80
        L0 = L(0)
        rec = "/".join("n/a" if L0<=0 else (">100" if L(d)<0 else f"{100*(1-L(d)/L0):.0f}") for d in (.2,.25,.3))
        b = (ing(.25)*.96-k-max(L0,0)*80*1.248)/ing(.25)
        print(f"| {c} | {n(p)} | {n(L0)} | {n(L(.2))} | {n(L(.25))} | {n(L(.3))} | {rec} | {pc(b)} |")

    print("\n## 7. Esfuerzo: hogar con la renta media por hogar (INE, V) y vivienda VPP de 60 m2 con anejos")
    vp = 60*MODULO+P_GARAJE+P_TRASTERO; i=.035/12; N=360; cuota=.8*vp*i/(1-(1+i)**-N)
    print(f"  precio {n(vp)}; entrada del 20 % {n(.2*vp)}; cuota a 30 años al 3,5 % (S) {n(cuota)}/mes = renta neta de {n(cuota*12/.30)} al año para no pasar del 30 %")

    print("\n## 8. VPP de venta con protección permanente y ayuda estatal (V: RD 326/2026, art. 55: hasta 600 EUR/m2 útil, máx. 85 m2 y 55 % de la inversión)")
    print("   Vivienda tipo de 75 m2 útiles con plaza y trastero; margen objetivo 15 % (S); gastos de compra del suelo 3 % (S)")
    print("| Escenario | Suelo máx. sin ayuda (EUR/viv.) | Suelo máx. con ayuda plena | Tope legal art. 38 (15 %) | Precio mínimo EUR/m2 útil sin ayuda, suelo 20.000 | con ayuda plena | con media ayuda |\n|"+"---|"*7)
    u=75; anejos=25*.6+8*.6; eq=u+anejos          # m2 útiles equivalentes
    def coste_viv(e):
        o=u*UTIL_CCC*PEC[e]+(M2_PLAZA+M2_TRASTERO)*PEC_SOTANO[e]
        return o*(1+INDIRECTOS[e])*(1+FINANC[e])
    for e in PEC:
        c=coste_viv(e); ing=eq*MODULO; f=1-.15-COMERCIAL[e]
        smax=lambda a:(ing*f+a*u-c)/1.03
        pmin=lambda a:(c+20000*1.03-a*u)/f/eq
        print(f"| {e} | {n(smax(0))} | {n(smax(600))} | {n(ing*.15)} | {n(pmin(0))} | {n(pmin(600))} | {n(pmin(300))} |")
    c=coste_viv("central"); f=1-.15-COMERCIAL["central"]
    p6=(c+20600-600*u)/f/eq
    print(f"  Con ayuda plena, el precio mínimo central queda {pc(p6/MODULO-1)} respecto al módulo.")
    print(f"  IVA: 4 % en vez de 10 % con calificación permanente (V: RDL 29/2026, desde 1-12-2026): el comprador paga {pc(1.04/1.10-1)}")

    print("\n## 9. ¿Cuándo una plaza de garaje VPP pierde dinero? (central)")
    lim=P_GARAJE*(1-COMERCIAL['central'])/(M2_PLAZA*(1+INDIRECTOS['central'])*(1+FINANC['central']))
    print(f"  Por encima de {n(lim)} EUR/m2 de sótano (beneficio cero)")

    print("\n## 10. Flujo mensual del caso tipo Ceuta, sin deuda (S: 12 meses previos, 24 de obra; 10 % cobrado a cuenta durante la obra y 90 % en el mes 37)")
    print("   S: 40 % de los indirectos antes de la obra; coste comercial al cobrar. Sin coste financiero, que aquí recoge la tasa. Antes de Sociedades")
    def flujo(e, retraso=0, x=1.0):
        r=promocion(venta,pub,26,26,0,e,x_obra=x); o=r["obra"]; i=o*INDIRECTOS[e]; ing=r["ingresos"]
        fl=[0.0]*(38+retraso)
        for t in range(12): fl[t]-=.4*i/12
        for t in range(12,36+retraso): fl[t]-=(o+.6*i)/(24+retraso); fl[t]+=.10*ing*(1-COMERCIAL[e])/(24+retraso)
        fl[-1]+=.90*ing*(1-COMERCIAL[e]); return fl
    van=lambda a,fl: sum(f/(1+a)**(t/12) for t,f in enumerate(fl))
    def tir(fl):
        a,b=-.9,3.0
        for _ in range(100):
            m=(a+b)/2
            if van(m,fl)>0: a=m
            else: b=m
        return a
    print("| Caso | Beneficio antes de financiación | TIR anual del proyecto | VAN al 10 % | Caja máxima necesaria |\n|"+"---|"*5)
    for nom,e,re,x in (("optimista","favorable",0,1),("base","central",0,1),("pesimista","adverso",0,1),("base, obra +15 % y 12 meses de retraso","central",12,1.15)):
        fl=flujo(e,re,x); ac=0; mn=0
        for f in fl: ac+=f; mn=min(mn,ac)
        print(f"| {nom} | {n(sum(fl))} | {pc(tir(fl))} | {n(van(.10,fl))} | {n(-mn)} |")

    print("\n## 11. Vivienda libre con precios de suelo observados (H04, V-ext, un solo dato por ciudad). Mismos supuestos que la sección 6")
    print("| Ciudad | Suelo observado EUR/m2 techo | Suelo residual del modelo | Rebaja posible con 18 % de beneficio | Beneficio con −20 % | con −25 % |\n|"+"---|"*6)
    for c,p,s in (("València",4575,834),("Benidorm",5075,583),("Alicante (precio alto)",3806,1200),("Alicante (precio bajo)",2763,1200)):
        k=(1451*(1.15 if c=="Benidorm" else 1)*80+36*700)*1.1966*1.048; I=p*80+20000; L=s*80*1.248
        b=lambda d:(I*(1-d)*.96-k-L)/(I*(1-d))
        print(f"| {c} | {s} | {n((I*.78-k)/1.248/80)} | {pc(1-(k+L)/.78/I)} | {pc(b(.2))} | {pc(b(.25))} |")

    print("\n## 12. Precio mínimo con ayuda plena (600, art. 55) según el suelo privado, vivienda de 75 m2")
    print("   Tope legal: 36.517 con anejos al 60 %; 44.779 si los anejos se valoran a 1,25 veces el precio máximo (lectura del art. 38.7)")
    print("| Suelo por vivienda | favorable | central | adverso |\n|---|---|---|---|")
    for s in (20000,36517,44779):
        print(f"| {n(s)} | "+" | ".join(pc((coste_viv(e)+s*1.03-600*u)/(1-.15-COMERCIAL[e])/eq/MODULO-1) for e in PEC)+" |")

    print("\n## 13. Caso Ceuta con ayuda de suelo público (V: RD 326/2026, art. 38.4: hasta 500 EUR/m2 útil en las viviendas de venta). Encaje de la permuta sin confirmar")
    for e in PEC:
        r=promocion(venta,pub,26,26,0,e); print(f"  {e}: margen {pc(r['margen'])} -> {pc((r['beneficio']+500*venta)/r['ingresos'])} (ayuda {n(500*venta)})")

    print("\n## 14. Sensibilidad del caso Ceuta al sótano (resto central)")
    for so in (550,700,850,1000):
        PEC["_"]=PEC["central"]; PEC_SOTANO["_"]=so
        for d in (INDIRECTOS,COMERCIAL,FINANC): d["_"]=d["central"]
        m0=promocion(venta,pub,26,26,0,"_")["margen"]; lo,hi=800,2500
        for _ in range(50):
            PEC["_"]=(lo+hi)/2
            if promocion(venta,pub,26,26,0,"_")["margen"]>.15: lo=PEC["_"]
            else: hi=PEC["_"]
        ob=promocion(venta,pub,26,26,0,"_")["obra"]
        print(f"  sótano {so}: margen {pc(m0)}; umbral de obra sobre rasante para 15 %: {n(lo)}; contrata total {n(ob)} = {n(ob/32)} por vivienda")
        for d in (PEC,PEC_SOTANO,INDIRECTOS,COMERCIAL,FINANC): d.pop("_")
