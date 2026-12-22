#!/usr/bin/env python3
"""H04 - Cálculo hacia atrás del -20/-30 %. Sin dependencias. Uso: python3 h04_calculo_inverso.py
Todo en €/m2 construido con elementos comunes (ccc) vendible, sin IVA.
Marcas: V-ext = extracto de buscador; D = deducido; S = supuesto. Fuentes en agentes/H04-mercado-financiero.md
Simplificación S: 1 m2 ccc vendible = 1 m2 de techo edificable; garaje incluido en precio y contrata."""

# ---------- ENTRADAS ----------
PREMIO_NUEVA = 1.32            # V-ext Brains: nueva anunciada un 32 % sobre usada en Alicante; extrapolado (S) a Benidorm y Calp
P = {  # precio de vivienda nueva: pesimista, base, optimista
 "Valencia": (4168, 4575, 4575*1.05),                 # V-ext, V-ext UPV 3T26, S
 "Alicante": (2763, 3806, 3935),                      # V-ext Notariado, V-ext Brains 3T26, V-ext máximo Brains 2T25
 "Benidorm": (3845, 3845*PREMIO_NUEVA, 7091),         # V-ext idealista (total), D/S, V-ext BarrioRadar (78 operaciones)
 "Calp":     (3750, 3538*PREMIO_NUEVA, 3538*PREMIO_NUEVA*1.05)} # V-ext (centro 3.500-4.000, anuncio), D/S, S
SUELO_REF = {"Valencia":(834,"tasación municipal 2025, V-ext"), "Alicante":(1200,"promotor en prensa, base m2 dudosa, V-ext"),
             "Benidorm":(554000/950,"anuncio Poniente, D sobre V-ext"), "Calp":(None,"no encontrado")}
C  = (1700, 1451, 1131)        # contrata: V-ext UPV rango alto; V-ext Grupo ST 2T26; V-ext IVE/UPV (VPP) 2026
ALTURA = {"Benidorm":1.15}     # S: sobrecoste de torre
M  = (.20, .18, .12)           # beneficio antes de IS s/ventas: S; base coherente con 17,9 % UVE; ver comprobación ECO
K  = (.05, .04, .03)           # comercialización s/ventas: S
HON= (.10, .08, .07)           # honorarios técnicos y gestión s/contrata: S
IMP= (.05, .03, .02)           # imprevistos s/contrata: S
R  = (.07, .06, .05)           # coste total de la deuda: euríbor sept-26 3,247 % V-ext + diferencial y comisiones S
T  = (30, 24, 20)              # meses de obra+entrega: S
ICIO, PEM_CONTRATA = .04, 1/1.19   # 4 % V-ext (Benidorm, Alicante, València); PEM = contrata/1,19 V-ext. Calp: S
TASAS, SEGUROS, AJD = .01, .015, .014 # S, S, V-ext (1,4 % desde 1-6-2026)
LTC, DISP = .80, .50           # S: financiación del 80 % y saldo medio dispuesto del 50 %
SUELO_MESES = 18               # S: meses de suelo inmovilizado antes de obra
NOTARIA_SUELO = .01            # S

def param(ciudad, e, **o):
    c = o.get("c", C[e]) * ALTURA.get(ciudad, 1); m = o.get("m", M[e]); k = o.get("k", K[e]); r = o.get("r", R[e])
    # s: gastos sobre contrata (ICIO sobre PEM; AJD de obra nueva y división horizontal sobre construcción)
    s = HON[e] + IMP[e] + ICIO*PEM_CONTRATA + TASAS + SEGUROS + 2*AJD
    f = r * LTC * DISP * T[e]/12
    # a: gastos sobre suelo (AJD compra, AJD división horizontal, notaría, coste de capital a tipo r durante espera + obra)
    a = 2*AJD + NOTARIA_SUELO + r*(SUELO_MESES+T[e])/12
    return c, m, k, s, f, a
def suelo_max(p, q):   c,m,k,s,f,a = q; return (p*(1-m-k) - c*(1+s)*(1+f))/(1+a)
def precio_min(L, q):  c,m,k,s,f,a = q; return (L*(1+a) + c*(1+s)*(1+f))/(1-m-k)
n = lambda x: "n/d" if x is None else f"{x:,.0f}".replace(",", ".")
pc = lambda x: f"{100*x:.0f} %"
ESC = ("pesimista","base","optimista")

if __name__ == "__main__":
    print("## A. Coeficientes por escenario (sin sobrecoste de torre)")
    for e in range(3):
        c,m,k,s,f,a = param("Valencia", e)
        print(f"{ESC[e]}: contrata {n(c)}; s={s:.4f}; f={f:.4f}; a={a:.4f}; coste sin suelo={n(c*(1+s)*(1+f))}; m+k={m+k:.2f}; margen equivalente ECO (m+k+financieros/precio Valencia)={m+k+c*(1+s)*f/P['Valencia'][e]:.3f}")
    print("\n## B. Cálculo hacia atrás")
    print("| Ciudad | Escenario | Precio nueva | Coste sin suelo | Suelo máx. a mercado (% precio) | Suelo máx. −20 % | Suelo máx. −25 % | Suelo máx. −30 % | Rebaja de suelo para −20 / −25 / −30 % | Descuento con suelo a 0 € |\n|"+"---|"*10)
    for ciu in P:
        for e in range(3):
            q = param(ciu,e); p = P[ciu][e]; L0 = suelo_max(p,q)
            Ls = [suelo_max(p*(1-d),q) for d in (.2,.25,.3)]
            assert abs(precio_min(L0,q)-p) < 1e-6
            reb = " / ".join((pc(1-l/L0) if l>=0 else ">100 %") if L0>0 else "n/a" for l in Ls)
            print(f"| {ciu} | {ESC[e]} | {n(p)} | {n(q[0]*(1+q[3])*(1+q[4]))} | {n(L0)} ({pc(L0/p)}) | {n(Ls[0])} | {n(Ls[1])} | {n(Ls[2])} | {reb} | {pc(1-precio_min(0,q)/p)} |")
    print("\n## C. Suelo de referencia frente al máximo admisible (escenario base)")
    for ciu,(L,src) in SUELO_REF.items():
        if L:
            q=param(ciu,1); pm=precio_min(L,q); print(f"{ciu}: suelo ref {n(L)} ({src}) -> precio mínimo {n(pm)} = {pc(1-pm/P[ciu][1])} bajo nueva; suelo máx. a −25 % = {n(suelo_max(P[ciu][1]*.75,q))}")
    print("\n## D. Palancas por separado y acumuladas (base; suelo de partida = máximo a precio de mercado)")
    print("| Palanca | " + " | ".join(P) + " |\n|" + "---|"*5)
    pal = [("Beneficio 18 → 10 %", dict(m=.10),1), ("Cooperativa: beneficio 18 → 4 % (gestora y reserva)", dict(m=.04),1), ("Contrata −10 % (industrialización)", dict(c=C[1]*.9),1),
           ("Tipo de deuda 6 → 4 %", dict(r=.04),1), ("Comercialización 4 → 1 %", dict(k=.01),1), ("Suelo −25 %", {}, .75), ("Suelo −50 %", {}, .5), ("Suelo cedido (0 €)", {}, 0),
           ("Software: contrata −3 %, comercialización −1 pt", dict(c=C[1]*.97,k=.03),1),
           ("Cooperativa + contrata −5 % + comercialización 1 %, suelo a mercado", dict(m=.04,c=C[1]*.95,k=.01),1),
           ("Lo anterior + suelo −25 %", dict(m=.04,c=C[1]*.95,k=.01),.75)]
    for nom,o,x in pal:
        print(f"| {nom} | "+" | ".join(f"{100*(1-precio_min(suelo_max(P[c][1],param(c,1))*x,param(c,1,**o))/P[c][1]):.1f} %" for c in P)+" |")
    print("\n## E. VPP: módulo 2.568 €/m2 útil / 1,30 =", n(2568/1.3), "€/m2 ccc")
    mod = 2568/1.3
    for c in P: print(f"{c}: módulo = {pc(1-mod/P[c][1])} bajo vivienda nueva base")
    for nom,o in (("base (contrata 1.451, 18 %)",{}),("contrata 1.131, 18 %",dict(c=1131)),("contrata 1.131, 10 %, com. 2 %",dict(c=1131,m=.10,k=.02)),("contrata 1.451, 4 %, com. 1 %",dict(c=1451,m=.04,k=.01))):
        q=param("Valencia",1,**o); print(f"  suelo máx. VPP, {nom}: {n(suelo_max(mod,q))} €/m2; precio mínimo con suelo 0: {n(precio_min(0,q))}")
    print("\n## F. Sensibilidad Valencia base: precio mínimo con suelo de mercado y con −50 %, por variable")
    base=param("Valencia",1); L0=suelo_max(4575,base)
    for nom,o in (("contrata +10 %",dict(c=C[1]*1.1)),("contrata −10 %",dict(c=C[1]*.9)),("beneficio +2 pt",dict(m=.20)),("beneficio −2 pt",dict(m=.16)),("tipo +2 pt",dict(r=.08)),("tipo −2 pt",dict(r=.04))):
        q=param("Valencia",1,**o); print(f"  {nom}: {100*(precio_min(L0,q)/4575-1):+.1f} % sobre 4.575; suelo máx. {n(suelo_max(4575,q))} ({100*(suelo_max(4575,q)/L0-1):+.0f} %)")
    print(f"  precio −10 %: suelo máx. {n(suelo_max(4575*.9,base))} ({100*(suelo_max(4575*.9,base)/L0-1):+.0f} %)")
    print("\n## G. Coste para el comprador (vivienda habitual sin bonificación), 80 m2, Valencia")
    for nom,p,t in (("nueva 4.575 (IVA 10 % + AJD 0,1 %)",4575,.101),("nueva 4.575 (IVA 10 % + AJD 1,4 %)",4575,.114),("nueva −25 % (IVA+AJD 0,1 %)",4575*.75,.101),("usada idealista 3.500 (ITP 9 %)",3500,.09)):
        print(f"  {nom}: {n(80*p)} + impuestos = {n(80*p*(1+t))}")
    print("\n## H. Flujo mensual, 5.000 m2, Valencia base (proyecto, antes de IS)")
    def flujos(p, L, deuda):
        c,m,k,s,f,a = base; A=5000; N0=SUELO_MESES; NT=T[1]; N=N0+NT; fl=[0.0]*(N+1)
        fl[0]-=L*A*(1+AJD+NOTARIA_SUELO)
        for t in range(1,N0+1): fl[t]-=c*s*A*.4/N0
        for t in range(N0+1,N+1): fl[t]-=(c*A + c*s*A*.6)/NT
        fl[N0+1]-=0; fl[N]-=L*A*AJD
        for t in range(N0+1,N): fl[t]+=p*A*.20/(NT-1)         # 20 % aplazado durante la obra (S)
        fl[N]+=p*A*.80; 
        for t in range(N0+1,N+1): fl[t]-=p*A*k/NT
        if deuda:
            r=R[1]/12; sal=0; tope=LTC*c*(1+s)*A; eq=[]
            for t,x in enumerate(fl):
                sal*=1+r
                if t>N0 and x<0 and t<N: d=min(-x,tope-sal) if tope>sal else 0; sal+=d; x+=d
                if t==N: x-=sal; sal=0
                eq.append(x)
            fl=eq
        return fl
    van=lambda i,fl: sum(x/(1+i)**(t/12) for t,x in enumerate(fl))
    def tir(fl):
        lo,hi=-.9,5.0
        if van(lo,fl)*van(hi,fl)>0: return None
        for _ in range(200):
            mid=(lo+hi)/2
            if van(lo,fl)*van(mid,fl)<=0: hi=mid
            else: lo=mid
        return lo
    for nom,p,L in (("mercado, suelo a máximo",4575,L0),("−25 %, suelo de mercado",4575*.75,L0),("−25 %, suelo admisible",4575*.75,suelo_max(4575*.75,base))):
        fp=flujos(p,L,False); fe=flujos(p,L,True); ac=mn=0
        for x in fe: ac+=x; mn=min(mn,ac)
        ti,te=tir(fp),tir(fe)
        print(f"  {nom}: beneficio tras deuda {n(sum(fe))} € ({100*sum(fe)/(p*5000):.1f} % s/ventas); TIR proyecto {100*ti:.1f} %; VAN al 12 % {n(van(.12,fp))} €; capital propio máx. {n(-mn)} €; ROE {100*sum(fe)/-mn:.0f} %; TIR capital {100*te:.1f} %")
    print("\n## I. Años de renta neta: vivienda nueva de 80 m2 sin impuestos / (renta neta por persona x 2,5 [S])")
    RENTA={"Valencia":16944,"Alicante":14361,"Benidorm":12962,"Calp":11768}  # V-ext Atlas INE 2024 (Calp: 2023)
    for c,y in RENTA.items():
        a=80*P[c][1]/(2.5*y); print(f"  {c}: hogar {n(2.5*y)} €; a mercado {a:.1f} años; a −25 % {a*.75:.1f}; con módulo VPP {80*mod/(2.5*y):.1f}")
