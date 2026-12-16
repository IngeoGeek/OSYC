"""Verificación numérica de las preguntas RQ (Razonamiento cuantitativo).
Cada bloque recalcula la respuesta correcta y los distractores de la pregunta
y termina imprimiendo «RQ-0xx OK». Uso: python3 -I RQ_verifica.py"""
from fractions import Fraction as F
from math import comb, ceil, isclose


def ok(i, cond):
    assert cond, f'RQ-{i:03d} FALLA'
    print(f'RQ-{i:03d} OK')


def r(x, n=2):
    return round(x + 1e-12, n)


# S01 matrícula y deserción
mat = [120, 150, 80, 50]; ret = [9, 12, 8, 6]
tasa = sum(ret) / sum(mat)
prom_simple = sum(a / b for a, b in zip(ret, mat)) / 4
ok(1, r(100 * tasa) == 8.75 and r(100 * prom_simple, 3) == 9.375
   and r(100 * sum(ret) / (sum(mat) - sum(ret))) == 9.59)
nueva = (sum(ret) - 4) / sum(mat)
ok(2, r(100 * nueva) == 7.75 and r(100 * (tasa - nueva)) == 1.0
   and r(100 * (8 / 80 - 4 / 80)) == 5.0 and r(100 * (tasa - nueva) / tasa, 1) == 11.4)

# S02 Fondo de Servicios Educativos
p25 = 84_000_000; p26 = p25 * 0.9
m25 = 0.25 * p25; m26 = 0.30 * p26
ok(3, r(p26) == 75_600_000 and r(m26) == 22_680_000 and r(100 * (m26 / m25 - 1)) == 8.0
   and r(100 * (0.30 / 0.25 - 1)) == 20.0)
d25 = 0.15 * p25; d26 = 0.15 * p26
ok(4, r(d25 - d26) == 1_260_000)

# S03 tabletas: descuentos sucesivos e IVA
lista = 900_000
cadena = lista * 0.8 * 0.9 * 1.19
unico = lista * 0.7 * 1.19
neto = lista * (1 - 0.30 + 0.19)
ok(5, r(cadena) == 771_120 and r(unico) == 749_700 and r(neto) == 801_000)
pres = 12_000_000
n1 = int(pres // cadena); n2 = int(pres // unico); n3 = int(pres // (lista * 0.8 * 0.9))
ok(6, (n1, n2, n3) == (15, 16, 18) and r(pres - n1 * cadena) == 433_200
   and r(pres - n2 * unico) == 4_800 and r(pres - n3 * 648_000) == 336_000)

# S04 PAE: proporcionalidad compuesta
man = F(3) * F(240, 180) * F(4, 3)
ok(7, man == F(16, 3) and ceil(man) == 6 and F(3) * F(4, 3) * F(3, 4) == 3)
kg = 240 * 60 * 20 / 1000
ok(8, kg == 288 and ceil(kg / 25) == 12 and int(kg // 25) == 11 and ceil(180 * 60 * 20 / 1000 / 25) == 9)

# S05 transporte escolar
est = [40, 15, 25]; cos = [320_000, 225_000, 250_000]; cup = [42, 20, 30]
pond = sum(cos) / sum(est)
simple = sum(c / e for c, e in zip(cos, est)) / 3
ok(9, pond == 9937.5 and simple == 11_000 and r(sum(cos) / sum(cup)) == 8641.30)
ok(10, 25 + 15 > 30 and (sum(cos) - 225_000) / 80 == 7125 and 250_000 / 25 > 320_000 / 40)

# S06 paradoja de Simpson
man_ = (30 * 72 + 10 * 52) / 40; tar = (10 * 74 + 30 * 54) / 40
ok(11, man_ == 67 and tar == 59 and (72 + 52) / 2 == 62 and (74 + 54) / 2 == 64 and 74 > 72 and 54 > 52)
ok(12, man_ - tar == 8)

# S07 dato extremo
t = [12, 15, 15, 18, 20, 20, 20, 25, 135]
from statistics import mean, median
ok(13, r(mean(t), 1) == 31.1 and median(t) == 20 and r(mean(t[:-1]), 1) == 18.1)
ok(14, r(mean(t) - mean(t[:-1]), 1) == 13.0 and median(t[:-1]) == 19)

# S08 SIEE ponderado
w = [0.2, 0.2, 0.3, 0.3]
v = [2.5, 2.8, 3.0]
acum = sum(a * b for a, b in zip(w, v))
falta = 3.0 - acum
ok(15, r(acum) == 1.96 and r(falta) == 1.04 and r(falta / 0.3, 4) == 3.4667
   and acum + 0.3 * 3.4 < 3.0 <= acum + 0.3 * 3.5 and r(12 - sum(v), 1) == 3.7 and r(falta / 0.2, 1) == 5.2)
val = acum + 0.3 * 4.0; jul = sum(a * b for a, b in zip(w, [3.4, 3.4, 2.6, 3.0]))
ok(16, r(val) == 3.16 and r(jul) == 3.04 and r((2.5 + 2.8 + 3.0 + 4.0) / 4, 3) == 3.075
   and r((3.4 + 3.4 + 2.6 + 3.0) / 4) == 3.10)

# S09 agua
a25 = 1260 / 900; a26 = 1320 / 1100
ok(17, r(a25, 1) == 1.4 and r(a26, 1) == 1.2 and r(100 * (1 - a26 / a25), 1) == 14.3
   and r(100 * (1320 / 1260 - 1), 1) == 4.8 and r(100 * 0.2 / 1.2, 1) == 16.7)
f25 = 1260 * 3200; f26 = 1320 * 3500
ok(18, r(100 * (f26 / f25 - 1), 1) == 14.6 and r(100 * (1100 / 900 - 1), 1) == 22.2)

# S10 energía
ok(19, r(100 * 22 / 40) == 55 and r(100 * 18 / 40) == 45)
kwh_fl = 120 * 0.040 * 10 * 200; kwh_led = 120 * 0.018 * 10 * 200
ahorro = (kwh_fl - kwh_led) * 800
ok(20, r(kwh_fl - kwh_led) == 5280 and r(ahorro) == 4_224_000 and r(ahorro - 3_000_000) == 1_224_000
   and r(0.22 * kwh_fl * 800 - 3_000_000) == -1_310_400)

# S11 horarios
ok(21, comb(5, 2) * 3 * 3 == 90 and 5 * 4 * 9 == 180 and comb(15, 2) == 105)
ok(22, 4 * 55 == 220 and 4 * 60 - 220 == 20 and r(100 * 20 / 220, 1) == 9.1
   and r(220 / 60, 2) == 3.67 and 220 - 3 * 60 == 40)

# S12 encuesta a familias
apoyo = 0.8 * 300
ok(23, apoyo == 240 and 100 * apoyo / 1200 == 20)
central = 0.7 * 300; otras = 300 - central
apo_otras = apoyo - 0.9 * central
ok(24, r(central) == 210 and r(apo_otras) == 51 and r(100 * apo_otras / otras, 1) == 56.7
   and 2 * 80 - 90 == 70 and r(100 * apo_otras / 300) == 17)

# S13 comité estudiantil
tot = 8 * 7 * 6; muj = 5 * 4 * 3; hom = 3 * 2 * 1
ok(25, tot - muj - hom == 270 and tot == 336 and comb(8, 3) - comb(5, 3) - comb(3, 3) == 45)
ok(26, r(100 * muj / tot, 1) == 17.9 and r(100 * (5 / 8) ** 3, 1) == 24.4)

# S14 tabla de doble entrada
ok(27, r(100 * 18 / 84, 1) == 21.4 and 100 * 18 / 90 == 20 and 100 * 18 / 200 == 9)
ok(28, 100 * 18 / 90 == 20 and 100 * 66 / 110 == 60 and 100 * 84 / 200 == 42)

# S15 gráfica con eje truncado
ok(29, r(100 * (69 - 58) / 58, 1) == 19.0 and r((69 - 55) / (58 - 55), 1) == 4.7
   and r(100 * ((69 - 55) - (58 - 55)) / (58 - 55)) == 366.67)
ok(30, 92 < 118 and 85 < 120)

# S16 escala de la huerta
area_real_m2 = (9 * 200 / 100) * (6 * 200 / 100)
ok(31, area_real_m2 == 216 and 9 * 6 * 200 / 10_000 == 1.08 and 9 * 6 * 200 ** 2 / 100 == 21_600)
camino = (1 * 200 / 100) * 18
ok(32, camino == 36 and (216 - 36) * 2 / 40 == 9 and ceil(216 * 2 / 40) == 11
   and ceil((216 - 18) * 2 / 40) == 10)

# S17 mezcla de pintura
pint, agua = 15 * 3 / 5, 15 * 2 / 5
ok(33, (pint, agua) == (9, 6) and 4 * agua - pint == 15 and (pint + 3) / agua == 2
   and 4 * agua * 3 / 4 - pint == 9)
ok(34, 100 * agua / 15 == 40 and 100 * agua / 30 == 20)

# S18 base cambiante
m = [1000]
for p in (0.20, -0.20, 0.05):
    m.append(m[-1] * (1 + p))
ok(35, [r(x) for x in m] == [1000, 1200, 960, 1008] and r(100 * (m[3] / m[0] - 1), 1) == 0.8
   and 1000 * 1.05 == 1050)
cap = 26 * 40
ok(36, cap == 1040 and r(m[1] - cap) == 160 and m[3] < cap and 1050 - cap == 10)

# S19 sorteo de cupos
ok(37, r(100 * 18 / 30 * 17 / 29, 1) == 35.2 and r(100 * (18 / 30) ** 2) == 36)
ok(38, comb(30, 2) == 435 and comb(30, 2) - comb(12, 2) == 369 and 30 * 29 == 870
   and 870 - 12 * 11 == 738 and 18 * 12 == 216)

# S20 unión de grupos
ok(39, (3.8 + 3.2) / 2 == 3.5)
ok(40, r((18 * 3.8 + 27 * 3.2) / 45) == 3.44 and r((27 * 3.8 + 18 * 3.2) / 45) == 3.56)
