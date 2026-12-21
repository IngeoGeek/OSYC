import json, sys, collections
sys.path.insert(0, '/home/user/nuevas_en/gen_enb')
from textos import S
import preguntas1, preguntas2, preguntas3, preguntas4
from preguntas1 import Q as Q0
DROP = {(1,'ENB-actitud-autor'), (5,'ENB-valoracion'), (6,'ENB-postura'), (15,'ENB-escucha-acuerdo')}
Q = [x for x in Q0 if (x['s'], x['fam']) not in DROP]
Q.sort(key=lambda x: x['s'])
FAM = {1:'ENB-art-apicultura',2:'ENB-correo-intercambio',3:'ENB-anuncio-bus',4:'ENB-dialogo-hotel',5:'ENB-resena-ironia',
6:'ENB-parrafo-tareas',7:'ENB-infografia',8:'ENB-aviso-biblioteca',9:'ENB-podcast-apps',10:'ENB-relato-inferencia',
11:'ENB-code-switching',12:'ENB-folleto-persuasivo',13:'ENB-registro-correo',14:'ENB-columna-matiz',15:'ENB-llamada-cortesia',
16:'ENB-instructivo-cohesion',17:'ENB-noticia-titular',18:'ENB-conferencia-marcadores',19:'ENB-chat-implicatura',
20:'ENB-carta-reclamo',21:'ENB-tarea-global',22:'ENB-referencia-relativo',23:'ENB-nivel-texto',24:'ENB-desacuerdo-cortes',
25:'ENB-requisitos-aviso'}
for x in Q: x['fam'] = FAM[x['s']]

perms = ["ABC", "CAB", "BCA", "ACB", "BAC", "CBA"]
out = []
probs = []
for i, x in enumerate(Q):
    letter = perms[(i // 3) % 6][i % 3]
    others = [l for l in "ABC" if l != letter]
    order = {letter: 0, others[0]: 1, others[1]: 2}
    opc = {l: x['opts'][order[l]] for l in "ABC"}
    exp = {l: x['exps'][order[l]] for l in "ABC"}
    tip = {l: ("Correcta" if order[l] == 0 else x['tipos'][order[l] - 1]) for l in "ABC"}
    n = i + 1
    item = {
        "id": f"ENB-{n:03d}",
        "id_situacion": f"ENB-s{x['s']:03d}",
        "componente": "Idioma extranjero: Inglés",
        "tema": x['tema'],
        "familia": x['fam'],
        "situacion": S[x['s']],
        "pregunta": x['preg'],
        "opciones": opc,
        "respuesta_correcta": letter,
        "explicaciones_por_opcion": exp,
        "tipo_por_opcion": tip,
        "justificacion": x['just'],
        "recordatorio": x['rec'],
        "dificultad": x['dif'],
        "fuente": x['fuente'],
        "v": x['v'],
    }
    out.append(item)
    # checks
    L = [len(o) for o in x['opts']]
    if max(L) / min(L) > 1.35: probs.append(f"{item['id']} ratio {max(L)}/{min(L)}")
    if not 80 <= len(x['preg']) <= 250: probs.append(f"{item['id']} pregunta {len(x['preg'])}")
    sl = len(S[x['s']])
    if not 300 <= sl <= 1400: probs.append(f"{item['id']} situacion {sl}")
    for k, e in enumerate(x['exps']):
        if not 40 <= len(e) <= 250: probs.append(f"{item['id']} exp{k} {len(e)}")
    jl = len(x['just'])
    if not 450 <= jl <= 1100: probs.append(f"{item['id']} just {jl}")
    if L[0] == max(L) and L.count(max(L)) == 1: probs.append(f"{item['id']} correcta más larga {L} s{x['s']} {x['preg'][:40]}")

json.dump(out, open('/home/user/nuevas_en/ENB.json', 'w'), ensure_ascii=False, indent=1)
print(len(out), "preguntas")
for p in probs: print(p)
print("familias", len(set(x['fam'] for x in Q)), collections.Counter(x['fam'] for x in Q))
print("dif", collections.Counter(x['dif'] for x in Q))
print("pos", collections.Counter(o['respuesta_correcta'] for o in out))
print("situaciones", len(set(x['s'] for x in Q)))
