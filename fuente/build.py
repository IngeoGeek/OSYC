# -*- coding: utf-8 -*-
"""Construye la app OSYC · Concurso docente 2026 (un solo index.html sin internet + PWA).

Uso:
  python3 build.py            # lee content/generales_rev.json y content/nuevas/*.json
  python3 build.py --sync     # antes copia las preguntas nuevas desde /home/user/nuevas (o la carpeta de OSYC_NUEVAS)

Salida: la raíz del repositorio (index.html, sw.js, manifest.webmanifest, icons/, .nojekyll,
descargas/osyc-concurso-docente-un-solo-archivo.html).

El banco especializado de simulacros (material comercial) NO se incluye: cada persona lo carga
desde su archivo personal dentro de la app y queda guardado solo en su teléfono.
"""
import json, base64, os, re, sys, glob, shutil, hashlib
from collections import Counter, defaultdict

ROOT = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(ROOT)
CONTENT = os.path.join(ROOT, 'content')
NUEVAS_DIR = os.path.join(CONTENT, 'nuevas')

COMP = {
    'Conocimientos pedagógicos': 'PED',
    'Prueba psicotécnica': 'PSI',
    'Lectura crítica': 'LC',
    'Razonamiento cuantitativo': 'RC',
    'Matemáticas': 'MA',
    'Ciencias Naturales y Educación Ambiental': 'CN',
    'Idioma extranjero: Inglés': 'EN',
}

if '--sync' in sys.argv:
    src = os.environ.get('OSYC_NUEVAS', '/home/user/nuevas')
    os.makedirs(NUEVAS_DIR, exist_ok=True)
    n = 0
    for f in sorted(glob.glob(os.path.join(src, '*.json'))):
        shutil.copy(f, NUEVAS_DIR); n += 1
    for f in sorted(glob.glob(os.path.join(src, '*_verifica.py'))):
        shutil.copy(f, NUEVAS_DIR)
    print('sync:', n, 'archivos JSON copiados desde', src)

SIT = {}          # id de situación -> texto (se guarda una sola vez)
def sit_key(sid, text):
    k = sid
    i = 1
    while k in SIT and SIT[k] != text:
        i += 1; k = f'{sid}~{i}'
    SIT[k] = text
    return k

def compact(q, src):
    letters = sorted(q['opciones'])
    ex = q.get('explicaciones_por_opcion') or {}
    ty = q.get('tipo_por_opcion') or {}
    o = [[L, q['opciones'][L], ex.get(L, ''), ty.get(L, '')] for L in letters]
    d = int(q.get('dificultad') or 2)
    r = {'id': q['id'], 'k': COMP[q['componente']], 't': q.get('tema', ''),
         's': sit_key(q.get('id_situacion') or q['id'], q.get('situacion', '')),
         'p': q['pregunta'], 'o': o, 'a': q['respuesta_correcta'], 'd': max(1, min(3, d)),
         'j': q.get('justificacion', ''), 'src': src}
    for a, b in (('familia', 'f'), ('recordatorio', 'r'), ('regla', 'g'), ('fuente', 'fu'), ('casi_duplicado_de', 'cd')):
        if q.get(a): r[b] = q[a]
    if q.get('v') is False: r['v'] = False
    if q.get('referente'): r['rf'] = list(q['referente'])
    if r['k'] == 'PED' and AREA_RE.search(' '.join([q.get('situacion', ''), q['pregunta']] + list(q['opciones'].values()))):
        r['xm'] = ['en']      # pedagógica ambientada en ciencias o matemáticas: no se muestra en el perfil de inglés
    if r['k'] == 'EN' and not r.get('rf'):
        txt = ' '.join([q.get('situacion', ''), q['pregunta'], q.get('justificacion', ''), q.get('fuente', '')] + list(q['opciones'].values()))
        rf = [x['id'] for x in REFS_ALL if x['id'] in EN_REFS and any(re.search(p, txt, 0 if re.search('[A-Z]{2,}', p) else re.I) for p in x['re'])]
        if rf: r['rf'] = rf
    return r

AREA_RE = re.compile(r'ciencias naturales|matemátic|laboratorio|fracci|ecuaci|geometr|biolog|químic|físic|fotosíntesis|célula|ecosistema|experiment|álgebra|estadístic|probabilid', re.I)
REFS_ALL = json.load(open(os.path.join(CONTENT, 'referentes.json'), encoding='utf-8'))
_ren = os.path.join(CONTENT, 'referente_en.json')
if os.path.exists(_ren):
    _r = json.load(open(_ren, encoding='utf-8')); _r['modes'] = ['en']; REFS_ALL.append(_r)
for _r in REFS_ALL:
    if _r['id'] == 'ebc': _r['modes'] = ['cn', 'ma']   # Guía 7 y lineamientos de ciencias y matemáticas; en inglés rige la Guía 22
EN_REFS = {'ing', 'siee', 'dua', 'piar', 'pei'}

# ---- generales revisadas ----
G = json.load(open(os.path.join(CONTENT, 'generales_rev.json'), encoding='utf-8'))
QS = [compact(q, 'g') for q in G]

# ---- preguntas nuevas (las que existan al construir) ----
NUEV = {}
ids = {q['id'] for q in QS}
for f in sorted(glob.glob(os.path.join(NUEVAS_DIR, '*.json'))):
    name = os.path.basename(f)
    try:
        L = json.load(open(f, encoding='utf-8'))
    except Exception as e:
        print('  aviso:', name, 'no se pudo leer:', e); NUEV[name] = {'ok': 0, 'malas': 'archivo ilegible'}; continue
    if isinstance(L, dict): L = L.get('preguntas', [])
    ok = bad = 0
    for q in L:
        try:
            assert isinstance(q, dict) and q.get('componente') in COMP
            assert sorted(q['opciones']) == ['A', 'B', 'C'] and q['respuesta_correcta'] in q['opciones']
            assert q.get('situacion') and q.get('pregunta') and q['id'] not in ids
            assert all(str(v).strip() for v in q['opciones'].values())
            QS.append(compact(q, 'n')); ids.add(q['id']); ok += 1
        except Exception:
            bad += 1
    NUEV[name] = {'ok': ok, 'malas': bad}
    print(f'  nuevas {name}: {ok} incluidas, {bad} descartadas')

cnt = Counter((q['k'], q['src']) for q in QS)
cntd = Counter((q['k'], q['d']) for q in QS)
META = {'version': '', 'fecha': __import__('datetime').date.today().isoformat(), 'nuevas': NUEV,
        'conteo': {k: {'g': cnt[(k, 'g')], 'n': cnt[(k, 'n')], 'd': [cntd[(k, d)] for d in (1, 2, 3)]} for k in COMP.values()}}
DATA = {'meta': META, 'qs': QS, 'sit': SIT,
        'sobre': open(os.path.join(CONTENT, 'sobre.md'), encoding='utf-8').read(),
        'refs': REFS_ALL}
_rid = {r['id'] for r in DATA['refs']}
for q in QS:
    assert all(x in _rid for x in q.get('rf', [])), ('referente desconocido', q['id'])

# ---- ensamblar ----
src = os.path.join(ROOT, 'src'); fs = os.path.join(ROOT, 'fonts')
def b64(p): return 'data:font/woff2;base64,' + base64.b64encode(open(p, 'rb').read()).decode()
css = open(os.path.join(src, 'styles.css'), encoding='utf-8').read() + open(os.path.join(src, 'extra.css'), encoding='utf-8').read()
css = css.replace('__FONT_BALOO__', b64(f'{fs}/baloo-2-latin-800-normal.woff2'))
for w in ('400', '700', '800'): css = css.replace(f'__FONT_N{w}__', b64(f'{fs}/nunito-latin-{w}-normal.woff2'))
js = open(os.path.join(src, 'app.js'), encoding='utf-8').read()
tpl = open(os.path.join(src, 'index.html'), encoding='utf-8').read()

def assemble(ver):
    DATA['meta']['version'] = ver
    data_js = json.dumps(DATA, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    return tpl.replace('__CSS__', css).replace('/*@@DATA@@*/null', data_js).replace('__JS__', js)

ver = hashlib.sha1(assemble('x').encode()).hexdigest()[:10]
html = assemble(ver)
open(os.path.join(REPO, 'index.html'), 'w', encoding='utf-8').write(html)
os.makedirs(os.path.join(REPO, 'descargas'), exist_ok=True)
open(os.path.join(REPO, 'descargas', 'osyc-concurso-docente-un-solo-archivo.html'), 'w', encoding='utf-8').write(html)
open(os.path.join(REPO, 'sw.js'), 'w').write(open(os.path.join(src, 'sw.js')).read().replace('__VERSION__', ver))
manifest = {'name': 'OSYC · Concurso docente 2026', 'short_name': 'OSYC docente',
            'description': 'Estudio sin internet para el concurso docente 2026: Ciencias Naturales y Educación Ambiental, Matemáticas e Inglés.',
            'start_url': './index.html#inicio', 'scope': './', 'display': 'standalone', 'orientation': 'portrait',
            'background_color': '#EEF3F8', 'theme_color': '#0B4F3C', 'lang': 'es-CO',
            'icons': [{'src': 'icons/icon-192.png', 'sizes': '192x192', 'type': 'image/png'},
                      {'src': 'icons/icon-512.png', 'sizes': '512x512', 'type': 'image/png'},
                      {'src': 'icons/maskable-512.png', 'sizes': '512x512', 'type': 'image/png', 'purpose': 'maskable'}]}
json.dump(manifest, open(os.path.join(REPO, 'manifest.webmanifest'), 'w'), ensure_ascii=False, indent=1)

from PIL import Image, ImageDraw
def icon(size, mask=False):
    S = 4 * size; im = Image.new('RGBA', (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if mask: d.rectangle([0, 0, S, S], fill='#0B4F3C')
    else: d.rounded_rectangle([0, 0, S - 1, S - 1], radius=S // 5, fill='#0B4F3C')
    sc = 0.54 if mask else 0.64; w = S * sc; x0 = (S - w) / 2; y0 = (S - w * 0.8) / 2
    # libro abierto con un matraz y un signo de más
    d.polygon([(x0, y0 + w * .1), (S / 2, y0 + w * .2), (S / 2, y0 + w * .8), (x0, y0 + w * .7)], fill='#FFE14D')
    d.polygon([(x0 + w, y0 + w * .1), (S / 2, y0 + w * .2), (S / 2, y0 + w * .8), (x0 + w, y0 + w * .7)], fill='#FFF4CF')
    t = S // 40
    cx = x0 + w * .25; cy = y0 + w * .45
    d.line([(cx - w * .08, cy), (cx + w * .08, cy)], fill='#0B4F3C', width=t * 2); d.line([(cx, cy - w * .08), (cx, cy + w * .08)], fill='#0B4F3C', width=t * 2)
    mx = x0 + w * .75; my = y0 + w * .32
    d.polygon([(mx - w * .03, my), (mx + w * .03, my), (mx + w * .03, my + w * .1), (mx + w * .1, my + w * .27), (mx - w * .1, my + w * .27), (mx - w * .03, my + w * .1)], outline='#0B4F3C', width=t)
    return im.resize((size, size), Image.LANCZOS)
os.makedirs(os.path.join(REPO, 'icons'), exist_ok=True)
icon(192).save(os.path.join(REPO, 'icons/icon-192.png')); icon(512).save(os.path.join(REPO, 'icons/icon-512.png'))
icon(512, True).save(os.path.join(REPO, 'icons/maskable-512.png'))
open(os.path.join(REPO, '.nojekyll'), 'w').write('')
print('listo:', round(len(html.encode()) / 1024), 'KB · versión', ver, '·', len(QS), 'preguntas ·', len(SIT), 'situaciones')
for k in COMP.values():
    c = META['conteo'][k]; print(f'  {k}: generales {c["g"]} · nuevas {c["n"]} · dificultad {c["d"]}')
