"""Verificación de los cálculos de CA.json (Ciencias Naturales y Educación Ambiental)."""
from fractions import Fraction as F
from statistics import mean, median

def ok(qid, cond, msg):
    print(('OK ' if cond else 'FALLA ') + qid + ': ' + msg)
    assert cond

# CA-001: P(AABB | A_B_) en F2 dihíbrida; datos del equipo ~ 9:3:3:1
d = [178, 62, 57, 23]; t = sum(d)
esp = [t*9/16, t*3/16, t*3/16, t*1/16]
chi = sum((o-e)**2/e for o, e in zip(d, esp))
p = F(1,16)/F(9,16)
ok('CA-001', p == F(1,9) and F(1,3)*F(1,3) == p and chi < 7.815, f'P={p}; distractores 1/16 y 1/3; chi2={chi:.3f} (<7,815, gl=3)')

# CA-002: frecuencia de recombinación en cruce de prueba
par, rec = 72+71, 9+8; tot = par+rec
fr = 100*rec/tot
ok('CA-002', tot == 160 and round(fr,1) == 10.6 and round(fr/2,1) == 5.3, f'FR={fr:.3f} % (~10,6 cM); error /2 = {fr/2:.2f} %; esperado sin ligamiento 40 por clase')

# CA-004: P(O) * P(varón daltónico)
pO = F(1,4)                         # IAi x IBi
pVD = F(1,2)*F(1,2)                 # varón (1/2) que recibe Xd (1/2)
ok('CA-004', pO*pVD == F(1,16) and pO*F(1,2) == F(1,8) and pO+pVD == F(1,2), f'P={pO*pVD}; distractores 1/8 (condicional) y 1/2 (suma)')

# CA-005: Hardy-Weinberg
q2 = 80/500; q = q2**0.5; pp = 1-q
ok('CA-005', abs(q2-0.16) < 1e-12 and round(2*pp*q*100) == 48 and round(2*0.16*0.84*100) == 27 and round(pp*q*100) == 24,
   f'q={q:.2f}, p={pp:.2f}, 2pq={2*pp*q:.2f}; distractores 27 % (q=0,16) y 24 % (pq)')

# CA-009: estequiometría de la fotosíntesis
MCO2 = 12+2*16; Mglu = 6*12+12*1+6*16
n = 13.2/MCO2; mglu = n/6*Mglu
ok('CA-009', MCO2 == 44 and Mglu == 180 and abs(n-0.3) < 1e-9 and abs(mglu-9.0) < 1e-9 and abs(n*Mglu-54) < 1e-9 and round(13.2/6,1) == 2.2,
   f'n(CO2)={n:.2f} mol; glucosa={mglu:.2f} g; distractores 54 g y 2,2 g')

# CA-011: eficiencia trófica
e12 = 150/1800*100
ok('CA-011', round(e12,1) == 8.3 and round(150/20000*100,2) == 0.75 and round(1800/20000*100,1) == 9.0,
   f'eficiencia C1->C2={e12:.2f} %; distractores 0,75 % y 9,0 %; C2->C3={12/150*100:.1f} %')

# CA-016: disminución porcentual del OD
dis = (7.8-3.1)/7.8*100
ok('CA-016', round(dis,1) == 60.3 and round(3.1/7.8*100,1) == 39.7 and round((7.8-3.1)/3.1*100,1) == 151.6,
   f'disminución={dis:.2f} %; distractores 39,7 % y 151,6 %')

# CA-021: interpolación lineal del punto isotónico
x0, y0, x1, y1 = 0.2, 5, 0.4, -3
xi = x0 + (0-y0)*(x1-x0)/(y1-y0)
ok('CA-021', abs(xi-0.325) < 1e-12, f'concentración isotónica={xi:.3f} M (~0,33 M); distractores 0,40 M y 0,30 M (punto medio)')

# CA-024: puntos porcentuales vs aumento relativo
a, b = 14/20*100, 17/20*100
rel = (b-a)/a*100
ok('CA-024', a == 70 and b == 85 and round(rel,1) == 21.4 and 3/20*100 == 15, f'{b-a:.0f} puntos; aumento relativo={rel:.2f} %')

# CA-025: solapamiento de réplicas
r30, r40 = [15,18,21], [19,21,23]
ok('CA-025', mean(r30) == 18 and mean(r40) == 21 and max(r30) >= min(r40), 'promedios 18 y 21 mL; rangos 15-21 y 19-23 se solapan')

# CA-027: proporciones por grupo
pl, pn = 8/40*100, 9/20*100
ok('CA-027', pl == 20 and pn == 45 and pn-pl == 25, f'{pl:.0f} % frente a {pn:.0f} %; diferencia {pn-pl:.0f} puntos; razón={pl/pn:.2f}')

# CA-030: medianas y medias
c = [10,11,12,11,11]; tr = [12,13,11,12,31]
mc, mt = median(c), median(tr)
ok('CA-030', mean(c) == 11 and mean(tr) == 15.8 and mc == 11 and mt == 12 and round((mt-mc)/mc*100,1) == 9.1
   and round((15.8-11)/11*100,1) == 43.6 and round((mt-mc)/mt*100,1) == 8.3 and mean([12,13,11,12]) == 12,
   f'medianas {mc} y {mt}; aumento={100*(mt-mc)/mc:.2f} %; distractores 43,6 % y 8,3 %')

# CA-032: fracción máxima de la masa seca atribuible al suelo
ok('CA-032', round(0.4/12.0*100,1) == 3.3, f'suelo explica como máximo {0.4/12*100:.1f} % de la masa seca')

# CA-035: densidad y porcentaje de error
V = 40.0-32.5; rho = 54.0/V
err = abs(7.87-rho)/7.87*100
ok('CA-035', abs(V-7.5) < 1e-9 and abs(rho-7.2) < 1e-9 and round(err,1) == 8.5 and round(abs(7.87-rho)/rho*100,1) == 9.3
   and round(abs(7.87-54/40)/7.87*100,1) == 82.8, f'V={V} mL; densidad={rho:.2f} g/cm3; error={err:.2f} %; distractores 9,3 % y 82,8 %')

# CA-039: diferencia relativa de masa
dm = 220.0-219.8
ok('CA-039', round(dm,1) == 0.2 and round(dm/220*100,2) == 0.09, f'diferencia {dm:.1f} g = {dm/220*100:.3f} % del total')
print('Todas las verificaciones: OK')
