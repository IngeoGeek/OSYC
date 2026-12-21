import json, sys
sys.path.insert(0, '.')
import enc1, enc2, enc3, enc4, enc5, enc6
from enc1 import QS
from overrides import OPT, PREG
out = []
for n, q in enumerate(QS, 1):
    for k, t in OPT.get(n, {}).items(): q[k] = (t,) + tuple(q[k][1:])
    q['preg'] = PREG.get(n, q['preg'])
    ops = {k: q[k][0] for k in 'ABC'}
    ex = {k: q[k][1] for k in 'ABC'}
    tp = {k: ('Correcta' if k == q['ok'] else q[k][2]) for k in 'ABC'}
    assert tp[q['ok']] == 'Correcta' and q[q['ok']][2] == 'Correcta', n
    for k in 'ABC':
        if k != q['ok']: assert q[k][2] != 'Correcta', n
    j = f"**La regla.** {q['regla']} **Interpretación.** {q['interp']} **En este caso.** {q['caso']} **Las trampas.** {q['trampas']}"
    out.append(dict(id=f"ENC-{n:03d}", id_situacion=f"ENC-s{n:03d}", componente="Idioma extranjero: Inglés",
        tema=q['tema'], familia=q['fam'], situacion=q['sit'], pregunta=q['preg'], opciones=ops,
        respuesta_correcta=q['ok'], explicaciones_por_opcion=ex, tipo_por_opcion=tp, justificacion=j,
        recordatorio=q['rec'], dificultad=q['dif'], fuente=q['fuente'], v=q['v']))
json.dump(out, open('/home/user/nuevas_en/ENC.json', 'w'), ensure_ascii=False, indent=1)
# checks
import collections
print(len(out), collections.Counter(o['dificultad'] for o in out), collections.Counter(o['respuesta_correcta'] for o in out))
fams = collections.Counter(o['familia'] for o in out); print(len(fams), fams)
for o in out:
    s=len(o['situacion']); p=len(o['pregunta']); j=len(o['justificacion'])
    L={k:len(v) for k,v in o['opciones'].items()}
    r=max(L.values())/min(L.values())
    flags=[]
    if not 300<=s<=700: flags.append(f'sit {s}')
    if not 80<=p<=250: flags.append(f'preg {p}')
    if not 450<=j<=1100: flags.append(f'just {j}')
    if r>1.35: flags.append(f'ratio {r:.2f} {L}')
    for k,e in o['explicaciones_por_opcion'].items():
        if not 40<=len(e)<=250: flags.append(f'exp{k} {len(e)}')
    longest = max(L,key=L.get)==o['respuesta_correcta']
    if flags or longest: print(o['id'], 'LONGEST' if longest else '', flags)
