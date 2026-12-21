import json
ns={}
exec(open('/home/user/nuevas_en/end_p1.py').read(), ns)
exec(open('/home/user/nuevas_en/end_p2.py').read(), ns)
Q=ns['Q']
exec(open('/home/user/nuevas_en/end_patch.py').read(), ns)
for k,v in ns['P'].items(): Q[k-1].update(v)
out=[]
for n,q in enumerate(Q,1):
    c=q['L']; others=[x for x in 'ABC' if x!=c]
    m={c:'ok', others[0]:'d1', others[1]:'d2'}
    rev={'ok':c,'d1':others[0],'d2':others[1]}
    E={'ok':q['eok'],'d1':q['ed1'],'d2':q['ed2']}
    T={'ok':'Correcta','d1':q['t1'],'d2':q['t2']}
    jus=q['jus'].replace('{c}',rev['ok']).replace('{d1}',rev['d1']).replace('{d2}',rev['d2'])
    out.append({
      'id':f'END-{n:03d}','id_situacion':f'END-s{n:03d}','componente':'Idioma extranjero: Inglés',
      'tema':q['tema'],'familia':q['fam'],'situacion':q['sit'],'pregunta':q['preg'],
      'opciones':{k:q[m[k]] for k in 'ABC'},'respuesta_correcta':c,
      'explicaciones_por_opcion':{k:E[m[k]] for k in 'ABC'},
      'tipo_por_opcion':{k:T[m[k]] for k in 'ABC'},
      'justificacion':jus,'recordatorio':q['rec'],'dificultad':q['d'],'fuente':q['fuente'],'v':q['v']})
json.dump(out,open('/home/user/nuevas_en/END.json','w'),ensure_ascii=False,indent=1)
# checks
import collections
fam=collections.Counter(o['familia'] for o in out); print('familias',len(fam))
print('dif',collections.Counter(o['dificultad'] for o in out))
longest=0
for o in out:
    i=o['id']; s=len(o['situacion']); p=len(o['pregunta']); j=len(o['justificacion'])
    L={k:len(v) for k,v in o['opciones'].items()}
    r=max(L.values())/min(L.values())
    if max(L,key=L.get)==o['respuesta_correcta']: longest+=1
    msgs=[]
    if not 300<=s<=700: msgs.append(f'sit {s}')
    if not 80<=p<=250: msgs.append(f'preg {p}')
    if not 450<=j<=1100: msgs.append(f'jus {j}')
    if r>1.35: msgs.append(f'ratio {r:.2f} {L}')
    for k,v in o['explicaciones_por_opcion'].items():
        if not 40<=len(v)<=250: msgs.append(f'exp{k} {len(v)}')
    if msgs: print(i, '; '.join(msgs))
print('correcta más larga', longest, f'{100*longest/len(out):.0f}%')
