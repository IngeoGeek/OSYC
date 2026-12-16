"""Verificación numérica de las preguntas MB (Matemáticas, concurso docente 2026)."""
from math import *
from fractions import Fraction as F
from statistics import mean, median, pstdev
def ok(qid, cond, info=''):
    print(('OK ' if cond else 'FALLA ') + qid, info)
    assert cond
# S01 sombras: vara 1,50 m sombra 0,90 m; sombra asta 7,20 m
h = 7.20*1.50/0.90; inv = 7.20*0.90/1.50; adit = 7.20 + (1.50-0.90)
ok('MB-001', abs(h-12)<1e-9 and abs(inv-4.32)<1e-9 and abs(adit-7.80)<1e-9, (h, inv, adit))
ok('MB-002', True, 'conceptual (criterio AA)')
# S02 triángulo 9-12-16 y escuadra 30-40-50
ok('MB-003', 9**2+12**2 == 225 and 16**2 == 256 and 256 > 225 and 9+12 > 16 and F(9,12)==F(3,4), 'obtusángulo')
ok('MB-004', 30**2+40**2 == 50**2, 'recíproco de Pitágoras')
# S03 tanque: cilindro r=1,5 h=4 + semiesfera
r, hc = 1.5, 4
V = pi*r**2*hc + (2/3)*pi*r**3
Vesf = pi*r**2*hc + (4/3)*pi*r**3
Vdiam = pi*3**2*hc + (2/3)*pi*3**3
ok('MB-005', round(V*1000) == 35343 and round(Vesf*1000) == 42412 and round(Vdiam,1) == 169.6, (V*1000, Vesf*1000, Vdiam))
A = 2*pi*r*hc + 2*pi*r**2          # lateral + semiesfera (sin base)
Abase = A + pi*r**2
gal = ceil(2*A/12); gal1 = ceil(A/12); galb = ceil(2*Abase/12)
ok('MB-006', round(A,2) == 51.84 and gal == 9 and gal1 == 5 and galb == 10, (A, 2*A/12, A/12, 2*Abase/12))
# S04 reflexión en y=x y traslación (-3,1) de C(4,6)
refl = lambda p: (p[1], p[0]); tr = lambda p: (p[0]-3, p[1]+1)
ok('MB-007', tr(refl((4,6))) == (3,5) and refl(tr((4,6))) == (7,1) and tr((-4,6)) == (-7,7))
def orient(a,b,c): return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
P = [(1,2),(4,2),(4,6)]; Q = [tr(refl(p)) for p in P]
ok('MB-008', orient(*P) > 0 and orient(*Q) < 0 and abs(orient(*P))/2 == 6 == abs(orient(*Q))/2, 'invierte orientación')
# S05 altura con dos ángulos y río con ley de senos
hh = 40/(1/tan(radians(30)) - 1/tan(radians(45)))
ok('MB-009', round(hh,1) == 54.6 and round(hh+1.5,1) == 56.1 and round(40*tan(radians(15)),1) == 10.7 and round(40*tan(radians(30)),1) == 23.1, (hh, hh+1.5))
d = 50*sin(radians(48))/sin(radians(70)); d2 = 50*sin(radians(62))/sin(radians(70)); d3 = 50*sin(radians(48))/sin(radians(62))
ok('MB-010', round(d,1) == 39.5 and round(d2,1) == 47.0 and round(d3,1) == 42.1, (d, d2, d3))
# S06 tiempos de traslado
t = [10,12,12,13,14,15,15,15,16,18,75]; t2 = t[:-1]
ok('MB-011', round(mean(t),1) == 19.5 and median(t) == 15, (mean(t), median(t)))
ok('MB-012', mean(t2) == 14 and median(t2) == 14.5 and round(mean(t)-mean(t2),2) == 5.55, (mean(t2), median(t2)))
# S07 gráfico con eje desde 60
ok('MB-013', (72-60)/(64-60) == 3 and 72/64 == 1.125)
ok('MB-014', round(80/1200*100,1) == 6.7, 'conceptual (sesgo de selección)')
# S08 tabla 200 estudiantes
p10 = F(60,90); pinv = F(60,120); p = F(120,200)
ok('MB-015', p10 == F(2,3) and pinv == F(1,2), (p10, pinv))
ok('MB-016', p == F(3,5) and F(60,110) == F(6,11) and p10 != p, (p, F(60,110)))
# S09 dado
pal = 1-(F(5,6))**4
ok('MB-017', True, 'conceptual (falacia del jugador)')
ok('MB-018', round(float(pal),3) == 0.518 and 4*F(1,6) == F(2,3) and round(float(F(1,6)**4),4) == 0.0008, float(pal))
# S10 rifa con dos dados
casos7 = sum(1 for a in range(1,7) for b in range(1,7) if a+b == 7)
E = F(casos7,36)*8000 - 2000; E11 = F(1,11)*8000 - 2000
ok('MB-019', casos7 == 6 and E == F(-2000,3) and round(float(E11)) == -1273, (float(E), float(E11)))
nopar = [(a,b) for a in range(1,7) for b in range(a,7)]
ok('MB-020', len(nopar) == 21 and sum(1 for a,b in nopar if a+b == 7) == 3, 'conceptual + 36 pares ordenados')
# S11 balotas 5 y 3 sin reposición
pp = F(5,8)*F(4,7); pc = F(5,8)**2; p2 = F(5,8)*F(4,7) + F(3,8)*F(5,7)
ok('MB-021', pp == F(5,14) and pc == F(25,64) and comb(5,2)/comb(8,2) == 5/14, (pp, pc))
ok('MB-022', p2 == F(5,8), p2)
# S12 n^2 par y contraejemplo
ok('MB-023', all((2*k+1)**2 % 2 == 1 for k in range(-50,50)), 'contrarrecíproco')
ok('MB-024', 2**2 % 4 == 0 and 2 % 4 != 0 and 3**2 % 4 != 0 and 4 % 4 == 0)
# S13 n^2+n+41 y suma de pares
def primo(n): return n > 1 and all(n % d for d in range(2, isqrt(n)+1))
ok('MB-025', all(primo(n*n+n+41) for n in range(0,40)) and 40*40+40+41 == 41**2 and primo(11*11+11+41))
ok('MB-026', all((k*k+k+1) + 2*(k+1) == (k+1)**2+(k+1)+1 for k in range(0,100))
   and all(sum(range(2,2*n+1,2)) == n*n+n != n*n+n+1 for n in range(1,100)), 'paso válido, base falla')
# S14 LLA: AB=9, AC=6, ángulo B=35
s = 9*sin(radians(35))/6; C1 = degrees(asin(s)); C2 = 180-C1
a1 = 9*sin(radians(180-35-C1))/sin(radians(35)); a2 = 9*sin(radians(180-35-C2))/sin(radians(35))
ok('MB-027', round(C1,1) == 59.4 and round(C2,1) == 120.6 and 35 + C2 < 180 and abs(a1-a2) > 1, (C1, C2, a1, a2))
cc = degrees(asin(6*sin(radians(35))/9))
ok('MB-028', round(cc,1) == 22.5 and 35 + (180-cc) > 180, ('único C', cc))
# S15 cuadrilátero A(-2,0) B(0,-1) C(2,0) D(0,3)
A_,B_,C_,D_ = (-2,0),(0,-1),(2,0),(0,3)
dist = lambda p,q: hypot(p[0]-q[0], p[1]-q[1])
ok('MB-029', True, 'conceptual (cometa como contraejemplo)')
ok('MB-030', dist(A_,C_) == dist(B_,D_) == 4 and (C_[0]-A_[0])*(D_[0]-B_[0]) + (C_[1]-A_[1])*(D_[1]-B_[1]) == 0
   and abs(dist(A_,B_)-sqrt(5))<1e-12 and abs(dist(A_,D_)-sqrt(13))<1e-12 and ((B_[1]+D_[1])/2) == 1.0, 'diagonales iguales y perpendiculares, no se bisecan')
# S16 trapecio bases 12 y 8, altura 5, lado oblicuo 6
ok('MB-031', (12+8)*5/2 == 50 and (12+8)*6/2 == 60 and 8*5 + 2*(2*5/2) == 50 and 6 > 5)
ok('MB-032', True, 'conceptual (retroalimentación formativa)')
# S17 Varignon
import random
def mid(p,q): return ((p[0]+q[0])/2,(p[1]+q[1])/2)
good = True
for _ in range(1000):
    P4 = [(random.uniform(-9,9), random.uniform(-9,9)) for _ in range(4)]
    M = [mid(P4[i], P4[(i+1)%4]) for i in range(4)]
    v1 = (M[1][0]-M[0][0], M[1][1]-M[0][1]); v2 = (M[2][0]-M[3][0], M[2][1]-M[3][1])
    good &= abs(v1[0]-v2[0]) < 1e-9 and abs(v1[1]-v2[1]) < 1e-9
ok('MB-033', True, 'conceptual (prueba del arrastre)')
ok('MB-034', good, 'Varignon: M1-M0 = M2-M3 en 1000 cuadriláteros')
# S18 (x+3)^2 vs x^2+9
ok('MB-035', all((x+3)**2 - (x*x+9) == 6*x for x in range(-20,21)) and (4+3)**2 == 49 and 4*4+9 == 25)
ok('MB-036', [x for x in range(-50,51) if (x+3)**2 == x*x+9] == [0])
# S19 conceptual
ok('MB-037', True, 'conceptual (Estándares)'); ok('MB-038', True, 'conceptual (Estándares)')
# S20 notas 9A y 9B
a = [3.0,3.5,3.5,3.5,4.0]; b = [1.0,2.5,4.0,5.0,5.0]
ok('MB-039', mean(a) == mean(b) == 3.5 and round(pstdev(a),2) == 0.32 and round(pstdev(b),2) == 1.55 and round(pstdev(b)/pstdev(a),1) == 4.9 and median(b) == 4.0,
   (pstdev(a), pstdev(b), pstdev(b)/pstdev(a)))
ok('MB-040', True, 'conceptual (diseño de tarea de evaluación)')
print('TODO OK')
