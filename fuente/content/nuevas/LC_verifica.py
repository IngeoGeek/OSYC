"""Verifica los cálculos de las preguntas de Lectura crítica con datos numéricos (LC.json)."""
import json, os
from fractions import Fraction as F
d = {q['id']: q for q in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'LC.json')))}
def ok(i, cond, msg):
    print(('OK ' if cond else 'FALLA ') + i + ': ' + msg)
    assert cond
def cor(i): return d[i]['opciones'][d[i]['respuesta_correcta']]
# LC-005 y LC-006 (s03): tasas de retiro
sec, med = F(18, 240), F(9, 60)
ok('LC-005', sec == F(75, 1000) and med == F(15, 100) and med == 2 * sec and F(27, 300) == F(9, 100) and F(12, 27) < F(1, 2),
   'secundaria 7,5 %, media 15 % (el doble), global 9 %, traslados 12/27 < 1/2')
ok('LC-005', '15 %' in cor('LC-005') and '7,5 %' in cor('LC-005'), 'la opción correcta cita 15 % y 7,5 %')
ok('LC-006', 27 - 12 == 15 and F(15, 300) == F(5, 100) and '15 retiros' in cor('LC-006'), '27 − 12 = 15; 15/300 = 5 % es tasa global (distractor)')
# LC-015 y LC-016 (s08): horas de pantalla
assert 7 + 6.5 + 1.5 + 4 + 1 + 2 + 2 == 24
sin = F(32 * 4 - 23 * 5, 9)
ok('LC-015', round(float(sin), 1) == 1.4 and '1,4 horas' in cor('LC-015'), f'(128 − 115)/9 = {float(sin):.3f} h')
ok('LC-016', F(4, 1) == 4 and F(15, 2) / 4 > 1 and 5 > 4, 'pantallas/estudio en casa = 4; con colegio 7,5/4 ≈ 1,9; conectados promedian 5 > 4')
# LC-023 y LC-024 (s12): avances
a, b = 63 - 48, 62 - 55
ok('LC-024', a == 15 and b == 7 and 2 < F(a, b) < F(22, 10) and a - b == 8 and round(100 * (a - b) / b) == 114,
   f'avances 15 y 7; razón {a/b:.3f}; diferencia 8 puntos = {100*(a-b)/b:.1f} % del avance de B')
ok('LC-024', '15 puntos' in cor('LC-024') and '(7)' in cor('LC-024'), 'la opción correcta cita 15 y 7')
# LC-029 y LC-030 (s15): porcentajes de la encuesta
ok('LC-029', F(120, 160) == F(3, 4) and F(120, 400) == F(3, 10) and F(160, 400) == F(4, 10) and F(40, 160) == F(1, 4) and F(40, 400) == F(1, 10),
   '75 % de quienes respondieron; 30 % del total; 40 % tasa de respuesta; 25 % y 10 % insatisfechos')
ok('LC-029', '75 %' in cor('LC-029') and '30 %' in cor('LC-029'), 'la opción correcta cita 75 % y 30 %')
# LC-035 y LC-036 (s18): reciclaje
p24 = F(600000, 1200); p25 = F(720000, 1800)
ok('LC-035', p24 == 500 and p25 == 400 and 1800 * p24 == 900000 and cor('LC-035') == '900.000 pesos', 'precio 2024 = 500 $/kg; 1.800 × 500 = 900.000')
ok('LC-035', 720000 * F(3, 2) == 1080000 and 720000 * F(6, 5) == 864000, 'distractores 720.000 × 1,5 = 1.080.000 y 720.000 × 1,2 = 864.000')
ok('LC-036', F(1800 - 1200, 1200) == F(1, 2) and F(720000 - 600000, 600000) == F(1, 5), 'kilogramos +50 %; ingresos +20 %')
# LC-037 (s19): suma de fracciones del ejemplo
ok('LC-037', F(3, 4) + F(1, 2) == F(5, 4) and (3 + 1, 4 + 2) == (4, 6), '3/4 + 1/2 = 5/4; el error suma 3+1 y 4+2 = 4/6')
print('Todas las verificaciones: OK')
