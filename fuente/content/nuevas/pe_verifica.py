"""Verificación de los cálculos de las preguntas PE (Conocimientos pedagógicos)."""
from decimal import Decimal as D, ROUND_HALF_UP
import math
def r1(x): return D(str(x)).quantize(D('0.1'),rounding=ROUND_HALF_UP)
def nivel(n):
    n=float(n)
    return 'bajo' if n<3.0 else 'básico' if n<4.0 else 'alto' if n<4.6 else 'superior'
def ok(cond,msg): print(('OK ' if cond else 'FALLA ')+msg); assert cond

# PE-001: nota ponderada 20/20/25/35
notas=[D('2.2'),D('2.6'),D('3.3'),D('3.6')]; pesos=[D('0.20'),D('0.20'),D('0.25'),D('0.35')]
pond=sum(n*p for n,p in zip(notas,pesos)); simple=sum(notas)/4
inv=sum(n*p for n,p in zip(notas,[D('0.35'),D('0.25'),D('0.20'),D('0.20')]))
ok(pond==D('3.045') and r1(pond)==D('3.0') and nivel(r1(pond))=='básico','PE-001 ponderada 3,045 -> 3,0 básico')
ok(simple==D('2.925') and r1(simple)==D('2.9') and nivel(r1(simple))=='bajo','PE-001 distractor promedio simple 2,925 -> 2,9 bajo')
ok(inv==D('2.80') and nivel(inv)=='bajo','PE-001 distractor pesos invertidos 2,80 bajo')

# PE-006: inasistencia injustificada >= 15 %
tot,falt,exc=120,26,10
inj=falt-exc
ok(inj==16 and round(100*inj/tot,1)==13.3 and inj/tot<0.15,'PE-006 16/120 = 13,3 % < 15 %')
ok(round(100*falt/tot,1)==21.7,'PE-006 distractor 26/120 = 21,7 %')
ok(round(100*inj/(tot-exc),1)==14.5 and inj/(tot-exc)<0.15,'PE-006 distractor 16/110 = 14,5 %')

# PE-011: mínimo 80 % de áreas fundamentales
op1=23/30; op2=25/30; op3=25/32
ok(round(100*op1,1)==76.7 and op1<0.8,'PE-011 opción 1: 76,7 % incumple')
ok(round(100*op2,1)==83.3 and op2>=0.8,'PE-011 opción 2: 83,3 % cumple')
ok(round(100*op3,1)==78.1 and op3<0.8,'PE-011 opción 3: 78,1 % incumple')

# PE-022: proporcionalidad de semillas
ok(45/3==15 and 12*15==180 and 45*2==90 and 90*2==180,'PE-022 constante 15; 12 surcos -> 180 semillas')

# PE-034: seno de 30 y 60 grados
s30=math.sin(math.radians(30)); s60=math.sin(math.radians(60))
ok(abs(s30-0.5)<1e-12 and abs(s60-math.sqrt(3)/2)<1e-12 and round(s60,3)==0.866 and abs(s60-2*s30)>0.1,'PE-034 sen30=0,5; sen60=0,866; sen60 != 2·sen30')

# PE-035: tabletas por grupo
ok(36/12==3,'PE-035 36 estudiantes / 12 tabletas = 3 por tableta')
print('Todas las verificaciones: OK')
