"""Valida un archivo de preguntas nuevas (lista JSON). Uso: python3 -I valida_nuevas.py archivo.json [prefijo_id]"""
import json,sys,re,collections
f=sys.argv[1]; pref=sys.argv[2] if len(sys.argv)>2 else None
qs=json.load(open(f))
err=[];warn=[]
ids=collections.Counter(q.get('id') for q in qs)
for i,n in ids.items():
    if n>1: err.append(f'id repetido {i}')
REQ=['id','id_situacion','componente','tema','situacion','pregunta','opciones','respuesta_correcta','explicaciones_por_opcion','tipo_por_opcion','justificacion','recordatorio','dificultad','fuente','v']
longest=0; pos=collections.Counter(); stems=collections.Counter()
for q in qs:
    i=q.get('id','?')
    for k in REQ:
        if k not in q: err.append(f'{i}: falta {k}')
    if q.get('componente')!='Idioma extranjero: Inglés': err.append(f'{i}: componente debe ser «Idioma extranjero: Inglés»')
    if not q.get('familia'): err.append(f'{i}: falta familia')
    if pref and not str(i).startswith(pref): err.append(f'{i}: el id debe empezar por {pref}')
    o=q.get('opciones',{})
    if sorted(o)!=['A','B','C']: err.append(f'{i}: opciones deben ser A,B,C'); continue
    if q.get('respuesta_correcta') not in o: err.append(f'{i}: respuesta_correcta inválida')
    e=q.get('explicaciones_por_opcion',{})
    if sorted(e)!=['A','B','C'] or any(len(e[k])<40 for k in e): err.append(f'{i}: explicación por opción faltante o corta (<40)')
    t=q.get('tipo_por_opcion',{})
    if sorted(t)!=['A','B','C'] or t.get(q['respuesta_correcta'])!='Correcta': err.append(f'{i}: tipo_por_opcion debe marcar "Correcta" en la correcta')
    if q.get('dificultad') not in (1,2,3): err.append(f'{i}: dificultad fuera de 1..3')
    if len(q.get('situacion',''))<250: err.append(f'{i}: situación < 250 caracteres ({len(q.get("situacion",""))})')
    if len(q.get('pregunta',''))<60: warn.append(f'{i}: pregunta corta')
    j=q.get('justificacion','')
    if len(j)<400: err.append(f'{i}: justificación < 400 caracteres')
    for part in ['La regla.','Interpretación.','En este caso.','Las trampas.']:
        if part not in j: err.append(f'{i}: falta «{part}» en la justificación')
    L={k:len(v) for k,v in o.items()}
    if max(L,key=L.get)==q['respuesta_correcta'] and len(set(L.values()))>1: longest+=1
    if min(L.values())>0 and max(L.values())/min(L.values())>1.6 and min(L.values())>25: warn.append(f'{i}: opciones de longitud muy dispar ({max(L.values())}/{min(L.values())})')
    for k,v in o.items():
        if v.strip()!=v or v.endswith('.'): warn.append(f'{i}{k}: quite espacios o punto final')
        if re.match(r'[a-záéíóúñ]',v) is None and re.match(r'[0-9−\-+√πxyfP(=<>≤≥$A-Z]',v) is None: warn.append(f'{i}{k}: inicio raro')
    pos[q['respuesta_correcta']]+=1
    stems[q['pregunta']]+=1
    if not isinstance(q.get('v'),bool): err.append(f'{i}: v debe ser true/false')
for s,n in stems.items():
    if n>1: err.append(f'pregunta repetida {n} veces: {s[:80]}')
n=len(qs)
print(f'{n} preguntas; correcta más larga {100*longest/max(n,1):.0f} % (meta < 35 %); posiciones {dict(pos)}')
if n and longest/n>=0.35: err.append('la correcta es la más larga en 35 % o más')
if n>=9 and min(pos.get(k,0) for k in 'ABC')<n*0.22: err.append('reparta la correcta entre A, B y C (cada una ≥ 22 %)')
print('ERRORES:',len(err)); [print(' -',x) for x in err[:60]]
print('AVISOS:',len(warn)); [print(' -',x) for x in warn[:30]]
sys.exit(1 if err else 0)
