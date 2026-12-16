"""Verificación numérica de las preguntas MA (concurso docente 2026, Matemáticas).
Uso: python3 -I MA_verifica.py  (lee MA.json en la misma carpeta)
Para cada pregunta con cálculo, recalcula la respuesta y los distractores y
comprueba que la opción correcta del JSON contiene el valor calculado."""
import json, math, os
from fractions import Fraction as Fr

AQUI = os.path.dirname(os.path.abspath(__file__))
Q = {q['id']: q for q in json.load(open(os.path.join(AQUI, 'MA.json'), encoding='utf-8'))}
fallos = 0

def co(i):
    q = Q[i]
    return q['opciones'][q['respuesta_correcta']]

def opt_con(i, texto):
    """Letra de la opción que contiene el texto (o que es igual, si empieza por '=')."""
    if texto.startswith('='):
        return [k for k, v in Q[i]['opciones'].items() if v == texto[1:]]
    return [k for k, v in Q[i]['opciones'].items() if texto in v]

def check(i, cond, detalle, correcta=None, distractores=()):
    global fallos
    ok = bool(cond)
    if correcta is not None:
        ok = ok and correcta in co(i)
    for d in distractores:
        letras = opt_con(i, d)
        ok = ok and len(letras) == 1 and letras[0] != Q[i]['respuesta_correcta']
    print(f"{i}: {'OK' if ok else 'FALLA'}  {detalle}")
    if not ok:
        fallos += 1

def es(x, y, tol=1e-9):
    return abs(x - y) < tol

# MA-001 proporcionalidad compuesta
d = Fr(5) * Fr(6, 4) * Fr(6, 4) * Fr(8, 6)
check('MA-001', d == 15 and es(5*1.5*1.5*0.75, 8.4375) and round(5*(4/6)*(6/4)*(8/6), 2) == 6.67,
      f'días = {d}; distractores 8,4375 y 6,67', '15 días', ['8,4375', '6,67'])
# MA-002 Mateo
m = Fr(5) * Fr(4, 6) * Fr(6, 4) * Fr(6, 8)
check('MA-002', m == Fr(15, 4), f'procedimiento de Mateo = {float(m)} (3,75)')
# MA-003 mcm y coincidencias
L = math.lcm(12, 18, 30)
n = len([t for t in range(0, 601) if t % L == 0])
check('MA-003', L == 180 and n == 4, f'mcm = {L}; coincidencias en [0, 600] = {n}', '4 veces', ['3 veces', '1 vez'])
# MA-004 identidad para tres números
g = math.gcd(12, math.gcd(18, 30))
check('MA-004', 12*18*30 // g == 1080 and L == 180 and math.gcd(12, 18)*math.lcm(12, 18) == 12*18,
      f'6480/{g} = {12*18*30//g} ≠ mcm {L}', '1080')
# MA-005 conjugados
a, b = 2 + math.sqrt(3), 2 - math.sqrt(3)
check('MA-005', es(a + b, 4) and es(a*b, 1) and es(math.sqrt(8)*math.sqrt(18), 12)
      and es(math.sqrt(8) + math.sqrt(18), 5*math.sqrt(2)), 'suma 4, producto 1; √8·√18 = 12; √8+√18 = 5√2')
# MA-006 0,999...: 1 - 0,99..9 (n nueves) = 10^-n
check('MA-006', all(Fr(1) - Fr(10**k - 1, 10**k) == Fr(1, 10**k) for k in range(1, 15)), '1 − 0,9…9 = 10⁻ⁿ')
# MA-007 división término a término
import itertools
val = all(Fr(Fr(p, r), Fr(q_, s)) == Fr(p, q_) / Fr(r, s)
          for p, q_, r, s in itertools.product(range(1, 9), repeat=4))
check('MA-007', val and Fr(Fr(8, 4), Fr(15, 5)) == Fr(2, 3) and Fr(Fr(7, 2), Fr(10, 5)) == Fr(7, 4),
      '(a÷c)/(b÷d) = (a/b)÷(c/d) para 4096 casos; 8/15 ÷ 4/5 = 2/3')
# MA-008 resta
check('MA-008', Fr(3, 4) - Fr(1, 2) == Fr(1, 4) and Fr(1) > Fr(3, 4), '3/4 − 1/2 = 1/4; 1 > 3/4')
# MA-009 IVA incluido
base = Fr(59500) / Fr(119, 100)
check('MA-009', base == 50000 and 59500*0.81 == 48195 and round(59500*1.19) == 70805,
      f'base = {base}; IVA = {59500 - base}', '$50.000', ['$48.195', '$70.805'])
# MA-010 descuentos sucesivos
f = Fr(7, 10) * Fr(8, 10)
check('MA-010', 1 - f == Fr(44, 100), f'factor {float(f)}; descuento {float(1-f)*100:.0f} %', '44 %', ['50 %', '56 %'])
# MA-011 tarifa lineal
mm = Fr(11000 - 7400, 3); bb = 7400 - 2*mm
check('MA-011', mm == 1200 and bb == 5000 and bb + 9*mm == 15800 and bb + 12*mm == 19400
      and 3700*12 == 44400 and 7400 + 12*1200 == 21800,
      f'T(x) = {mm}x + {bb}; T(12) = {bb+12*mm}', '$19.400', ['$44.400', '$21.800'])
# MA-012 cocientes
cs = [7400/2, 11000/5, 15800/9]
check('MA-012', cs[0] == 3700 and cs[1] == 2200 and round(cs[2], 1) == 1755.6, f'cocientes {cs}', '1.755,6')
# MA-013 optimización
A = lambda x: x*(60 - 2*x)
xs = [i/100 for i in range(1, 3000)]
xm = max(xs, key=A)
check('MA-013', es(xm, 15) and A(15) == 450 and 20*20 == 400 and 15*15 == 225,
      f'máximo en x = {xm}, A = {A(15)}', '450 m²', ['400 m²', '225 m²'])
# MA-014 dominio y rango
check('MA-014', A(30) == 0 and A(0) == 0 and all(0 < A(x) <= 450 for x in xs), 'A > 0 en (0, 30) y máx 450', '0 < x < 30')
# MA-015 exponencial
r = math.sqrt(1250/800)
N5 = 800*r**5
check('MA-015', es(r, 1.25) and round(N5) == 2441 and 800 + 5*225 == 1925 and round(800*1.5625**5) == 7451,
      f'b = {r}; N(5) = {N5:.1f}', '2.441', ['1.925', '7.451'])
# MA-016 tiempo con logaritmos
t = math.log(5000/800)/math.log(1.25)
check('MA-016', round(t, 1) == 8.2 and (5000/800)/1.25 == 5 and round((5000-800)/225, 1) == 18.7,
      f't = {t:.3f} h', '8,2 horas', ['5 horas', '18,7 horas'])
# MA-017 sistema
a_ = Fr(735 - 600, 3); e_ = 120 - a_
check('MA-017', a_ == 45 and e_ == 75 and 8*a_ + 5*e_ == 735 and 8*75 + 5*45 == 825 and Fr(135, 7) != int(Fr(135, 7)),
      f'a = {a_}, e = {e_}; error de Paula: 7a = 135', '45 de adulto y 75 de estudiante')
# MA-018 recaudo 740
a2 = Fr(740 - 600, 3)
check('MA-018', a2.denominator != 1 and round(float(a2), 2) == 46.67 and round(float(120 - a2), 2) == 73.33
      and Fr(-1) != Fr(-8, 5), f'a = {float(a2):.2f}; pendientes −1 y −8/5 distintas', 'solución única')
# MA-019 inecuación racional
g_ = lambda x: (2*x - 6)/(x + 1)
pts = [i/100 for i in range(-1000, 1000) if i != -100]
sol = [x for x in pts if g_(x) <= 0]
check('MA-019', min(sol) > -1 and max(sol) == 3 and g_(3) == 0, f'solución en ({min(sol)}, {max(sol)}]', '−1 < x ≤ 3', ['=x ≤ 3', '=−1 ≤ x ≤ 3'])
# MA-020 contraejemplos
check('MA-020', g_(-2) == 10 and g_(0) == -6 and g_(3) == 0, f'g(−2) = {g_(-2)}, g(0) = {g_(0)}, g(3) = {g_(3)}', 'x = −2')
# MA-021 rapidez media
tt = [0, 10, 25, 30, 45]; dd = [0, 3, 9, 11, 11]
v = dd[-1]/(tt[-1]/60)
seg = [(dd[i+1]-dd[i])/(tt[i+1]-tt[i]) for i in range(4)]
check('MA-021', round(v, 1) == 14.7 and es(sum(seg)/4*60, 16.5) and round(11/45, 2) == 0.24 and seg == [0.3, 0.4, 0.4, 0.0],
      f'v = {v:.2f} km/h; tramos {seg}', '14,7 km/h', ['16,5 km/h', '0,24 km/h'])
# MA-022 tramo final en reposo
check('MA-022', seg[-1] == 0, 'rapidez del último tramo = 0')
# MA-023 sucesión
an = lambda n: 1 + 3*n
check('MA-023', [an(1), an(2), an(3)] == [4, 7, 10] and an(50) == 151 and 4*50 == 200 and 4 + 50*3 == 154,
      f'a50 = {an(50)}', '151', ['200', '154'])
# MA-024 suma
S20 = sum(an(n) for n in range(1, 21))
check('MA-024', S20 == 650 and 20*(4+60)//2 == 640 and 20*61 == 1220, f'S20 = {S20}', '650', ['640', '1.220'])
# MA-025 hueco
f1 = lambda x: (x**2 - 9)/(x - 3)
check('MA-025', all(es(f1(x), x + 3) for x in [-5, 0, 2.9, 3.1, 7]) and es(f1(3 + 1e-7), 6, 1e-5), 'f = x + 3 si x ≠ 3; límite 6', '(3, 6)')
# MA-026 contraejemplo de Jorge
f2 = lambda x: (x**2 + 9)/(x + 3)
igual = [x for x in range(-20, 21) if x != -3 and es(f2(x), x + 3)]
check('MA-026', f2(1) == 2.5 and igual == [0], f'(1+9)/(1+3) = {f2(1)}; coinciden solo en {igual}', '2,5')
# MA-027 raíz con verificación
raices = [x for x in range(-20, 21) if x*x - 11*x + 18 == 0]
validas = [x for x in raices if es(math.sqrt(x + 7), x - 5)]
check('MA-027', raices == [2, 9] and validas == [9], f'raíces {raices}; válidas {validas}', 'solo x = 9')
# MA-028 x^3 = 4x
sols = [x for x in range(-10, 11) if x**3 == 4*x]
check('MA-028', sols == [-2, 0, 2], f'soluciones {sols}', 'x = 0')
# MA-029 dominio de f(g(x))
dom = lambda x: x*x - 6 - 2 >= 0
check('MA-029', dom(-3) and not dom(2) and not dom(2.8) and dom(2.83) and es(math.sqrt(8), 2*math.sqrt(2)),
      '|x| ≥ 2√2 ≈ 2,83', 'x ≤ −2√2 o x ≥ 2√2', ['=x ≥ 2√2', '=x ≥ 2'])
# MA-030 rango de g(f(x))
gf = lambda x: (math.sqrt(x - 2))**2 - 6
check('MA-030', es(gf(2), -6) and es(gf(10), 2) and es(gf(7), -1), f'g(f(2)) = {gf(2)}', 'y ≥ −6')
# MA-031 inversa racional
f3 = lambda x: (2*x + 1)/(x - 3); fi = lambda x: (3*x + 1)/(x - 2)
check('MA-031', all(es(fi(f3(x)), x) for x in [-4, 0, 1, 5, 10]) and all(es(f3(fi(y)), y) for y in [-3, 0, 1, 4]),
      'f⁻¹(f(x)) = x y f(f⁻¹(y)) = y; asíntota horizontal y = 2', '(3x + 1)/(x − 2), con x ≠ 2')
# MA-032 no inyectiva
h = lambda x: (x - 1)**2 + 2
check('MA-032', h(0) == h(2) == 3 and all(es(1 + math.sqrt(h(x) - 2), x) for x in [1, 2, 5]), 'h(0) = h(2) = 3; 1 + √(h(x) − 2) = x si x ≥ 1', 'x ≥ 1')
# MA-033 altura
H = 12*math.tan(math.radians(35)) + 1.5
check('MA-033', round(H, 2) == 9.90 and round(12*math.tan(math.radians(35)), 2) == 8.40
      and round(12*math.sin(math.radians(35)) + 1.5, 2) == 8.38, f'H = {H:.3f} m', '9,90 m', ['8,40 m', '8,38 m'])
# MA-034 modo radianes
Hr = 12*math.tan(35) + 1.5
check('MA-034', round(Hr, 2) == 7.19, f'12·tan(35 rad) + 1,5 = {Hr:.3f}', '7,19')
# MA-035 tamaños
check('MA-035', es(8*0.7, 5.6) and es(8*1.3, 10.4) and 8/0.5 == 16, '8×0,7 = 5,6; 8×1,3 = 10,4; 8÷0,5 = 16')
# MA-038 sustitución
check('MA-038', Fr(10, 6) == Fr(5, 3) and 6*10 == 60 and 6*26 == 156, 'P = 10 → E = 10/6 con 6E = P; E = 60 con E = 6P')
# MA-040 circunferencia
ys = [y for y in range(-6, 7) if 9 + y*y == 25]
check('MA-040', ys == [-4, 4], f'para x = 3, y ∈ {ys}', 'y = 4 y y = −4')

print('TOTAL FALLAS:', fallos)
