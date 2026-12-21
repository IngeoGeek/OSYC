/* OSYC · Concurso docente 2026 — motor de la app (vanilla JS, sin dependencias, sin internet).
   Tres modos con avance separado: Ciencias Naturales y Educación Ambiental, Matemáticas e Idioma extranjero: Inglés.
   El banco especializado de simulacros lo carga cada persona desde su archivo y se guarda solo en su equipo. */
(function(){
'use strict';
const DATA = window.__DATA__;
const APPV = DATA.meta.version;

/* ---------- utilidades ---------- */
const $ = (s, r=document) => r.querySelector(s);
const esc = s => String(s==null?'':s).replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const pad = n => String(n).padStart(2,'0');
const dstr = d => d.getFullYear()+'-'+pad(d.getMonth()+1)+'-'+pad(d.getDate());
const today = () => dstr(new Date());
const parseD = s => { const [y,m,d] = s.split('-').map(Number); return new Date(y, m-1, d); };
const addDays = (s, n) => { const d = parseD(s); d.setDate(d.getDate()+n); return dstr(d); };
const now = () => Date.now();
const clamp = (x,a,b) => Math.max(a, Math.min(b, x));
const shuffle = a => { a = a.slice(); for (let i=a.length-1;i>0;i--){ const j = Math.floor(Math.random()*(i+1)); [a[i],a[j]]=[a[j],a[i]]; } return a; };
const pct = (a,b) => b ? Math.round(100*a/b) : 0;
const fmtMin = s => { const m = Math.round(s/60); return m < 60 ? m+' min' : Math.floor(m/60)+' h '+(m%60)+' min'; };
const MESES = ['enero','febrero','marzo','abril','mayo','junio','julio','agosto','septiembre','octubre','noviembre','diciembre'];
const fmtFecha = s => { const d = parseD(s); return d.getDate()+' de '+MESES[d.getMonth()]+' de '+d.getFullYear(); };

/* mini markdown: párrafos, **negrita**, *cursiva*, listas "- ", tablas "|", ### títulos, ! aviso */
function md(src){
  if(!src) return '';
  const lines = String(src).split('\n'); let out = '', i = 0;
  const inl = t => esc(t).replace(/\*\*(.+?)\*\*/g,'<b>$1</b>').replace(/(^|[\s(])\*([^*\s][^*]*?)\*(?=[\s).,;:]|$)/g,'$1<i>$2</i>');
  while(i < lines.length){
    const l = lines[i];
    if(!l.trim()){ i++; continue; }
    if(l.startsWith('### ')){ out += '<h3>'+inl(l.slice(4))+'</h3>'; i++; continue; }
    if(l.startsWith('## ')){ out += '<h2>'+inl(l.slice(3))+'</h2>'; i++; continue; }
    if(l.startsWith('! ')){ out += '<div class="trampa">'+inl(l.slice(2))+'</div>'; i++; continue; }
    if(l.startsWith('- ')){ out += '<ul>'; while(i<lines.length && lines[i].startsWith('- ')){ out += '<li>'+inl(lines[i].slice(2))+'</li>'; i++; } out += '</ul>'; continue; }
    if(l.startsWith('|')){
      const rows = []; while(i<lines.length && lines[i].startsWith('|')){ rows.push(lines[i]); i++; }
      const cells = r => r.replace(/^\||\|$/g,'').split('|').map(c=>c.trim());
      let t = '<div class="tbl"><table><thead><tr>'+cells(rows[0]).map(c=>'<th>'+inl(c)+'</th>').join('')+'</tr></thead><tbody>';
      rows.slice(rows[1] && /^\|?\s*-/.test(rows[1]) ? 2 : 1).forEach(r => { t += '<tr>'+cells(r).map(c=>'<td>'+inl(c)+'</td>').join('')+'</tr>'; });
      out += t+'</tbody></table></div>'; continue;
    }
    const p = []; while(i<lines.length && lines[i].trim() && !/^(### |## |! |- |\|)/.test(lines[i])){ p.push(lines[i]); i++; }
    out += '<p>'+inl(p.join(' '))+'</p>';
  }
  return out;
}

/* ---------- almacenamiento: IndexedDB con respaldo ---------- */
const Store = (() => {
  let db = null; const mem = {};
  const lk = (k, st) => 'osyc:'+st+':'+k;
  function open(){
    return new Promise(res => {
      try{
        const r = indexedDB.open('osyc-docente-2026', 1);
        r.onupgradeneeded = () => { const d = r.result; d.createObjectStore('kv'); d.createObjectStore('blobs'); };
        r.onsuccess = () => { db = r.result; res(true); };
        r.onerror = () => res(false);
      }catch(e){ res(false); }
    });
  }
  async function get(k, st='kv'){
    if(!db){ try{ const v = localStorage.getItem(lk(k, st)); return v ? JSON.parse(v) : mem[lk(k, st)]; }catch(e){ return mem[lk(k, st)]; } }
    return new Promise(res => { try{ const r = db.transaction(st).objectStore(st).get(k); r.onsuccess = () => res(r.result); r.onerror = () => res(undefined); }catch(e){ res(undefined); } });
  }
  async function set(k, v, st='kv'){
    if(!db){ mem[lk(k, st)] = v; try{ localStorage.setItem(lk(k, st), JSON.stringify(v)); }catch(e){} return; }
    return new Promise((res, rej) => { try{ const t = db.transaction(st, 'readwrite'); t.objectStore(st).put(v, k); t.oncomplete = () => res(); t.onerror = () => rej(t.error); }catch(e){ rej(e); } });
  }
  async function del(k, st='kv'){
    if(!db){ delete mem[lk(k, st)]; try{ localStorage.removeItem(lk(k, st)); }catch(e){} return; }
    return new Promise(res => { try{ const t = db.transaction(st, 'readwrite'); t.objectStore(st).delete(k); t.oncomplete = () => res(); t.onerror = () => res(); }catch(e){ res(); } });
  }
  return { open, get, set, del, ok: () => !!db };
})();

/* ---------- componentes y modos ---------- */
const COMPN = { PED:'Conocimientos pedagógicos', PSI:'Prueba psicotécnica', LC:'Lectura crítica', RC:'Razonamiento cuantitativo', MA:'Matemáticas', CN:'Ciencias Naturales y Educación Ambiental', EN:'Idioma extranjero: Inglés' };
const COMPC = Object.fromEntries(Object.entries(COMPN).map(([k, v]) => [v, k]));
const COMPS = { PED:'Pedagógicos', PSI:'Psicotécnica', LC:'Lectura crítica', RC:'Razonamiento', MA:'Matemáticas', CN:'Ciencias', EN:'Inglés' };
const MODES = {
  cn: { t:'Ciencias Naturales y Educación Ambiental', short:'Ciencias', disc:'CN' },
  ma: { t:'Matemáticas', short:'Matemáticas', disc:'MA' },
  en: { t:'Idioma extranjero: Inglés', short:'Inglés', disc:'EN' }
};
const COMUNES = ['PED','PSI','LC','RC'];
const EXAM = { PED:48, LC:12, RC:12, DISC:42, PSI:26 };
const examOrder = m => ['PED','LC','RC',MODES[m].disc,'PSI'];
const compsOf = m => ['PED','PSI','LC','RC',MODES[m].disc];

/* ---------- estado: ajustes comunes y avance separado por modo ---------- */
const DEF_SETTINGS = { theme:'auto', fs:16, mode:'', lvl:'0', simN:20, simMin:40, simFb:false, simMix:{ p:'d3', w:[0,0,100] } };
const MKEYS = ['qs','sims','days'];
const blank = () => ({ qs:{}, sims:[], days:{} });
const S = { settings:{...DEF_SETTINGS}, m:{ cn:blank(), ma:blank(), en:blank() } };
const MODE = () => MODES[S.settings.mode] ? S.settings.mode : 'cn';
const M = () => S.m[MODE()];
const dirty = new Set(); let saveT = null;
function save(k, mode){ dirty.add(k === 'settings' ? 'settings' : (mode||MODE())+':'+k); clearTimeout(saveT); saveT = setTimeout(flush, 400); }
async function flush(){ const ks = [...dirty]; dirty.clear(); for(const k of ks){ try{ if(k === 'settings') await Store.set('settings', S.settings); else { const [mo, kk] = k.split(':'); await Store.set(k, S.m[mo][kk]); } }catch(e){ console.warn('save', k, e); } } }
window.addEventListener('pagehide', () => { flush(); if(SES && !SES.done) sesStore(); });
document.addEventListener('visibilitychange', () => { if(document.hidden){ flush(); if(route === 'quiz' && SES && !SES.done) sesStore(); } });

/* ---------- catálogo ---------- */
const toQ = r => ({ id:r.id, k:r.k, t:r.t, c:DATA.sit[r.s]||'', s:r.s, p:r.p, o:r.o.map(([L,t,fb,ty]) => ({ L, t, fb, ty, ok: L === r.a })), a:r.a, d:r.d, f:r.f, j:r.j, r:r.r, g:r.g, src:r.src, fu:r.fu, v:r.v, cd:r.cd, rf:r.rf, xm:r.xm });
const GEN = DATA.qs.map(toQ);
/* ---------- referentes del MEN: lecturas y enlaces desde las explicaciones ---------- */
const REFS = DATA.refs || [], REFM = {};
REFS.forEach(r => { REFM[r.id] = r; r._re = (r.re || []).map(p => { try{ return new RegExp(p, /[A-Z]{2,}/.test(p) ? '' : 'i'); }catch(e){ return null; } }).filter(Boolean); });
const REFC = new WeakMap();
const refOn = r => !r.modes || r.modes.includes(MODE());
const refsOn = () => REFS.filter(refOn);
function refsOf(q){
  if(!q) return []; if(REFC.has(q)) return REFC.get(q);
  const txt = [q.c, q.p, q.j, q.g, q.r, q.fu, q.comp, q.com, q.t].concat((q.o || []).map(o => (o.t || '') + ' ' + (o.fb || ''))).filter(Boolean).join('\n');
  const out = (q.rf || []).filter(id => REFM[id]);
  const lim = q.src === 'e' || q.k === 'PED' ? null : (q.k === 'MA' || q.k === 'CN') ? ['ebc', 'dba'] : q.k === 'EN' ? REFS.map(r => r.id).filter(id => id !== 'ebc' && id !== 'dba') : [];
  REFS.forEach(r => { if(!out.includes(r.id) && (!lim || lim.includes(r.id)) && r._re.some(x => x.test(txt))) out.push(r.id); });
  REFC.set(q, out); return out;
}
const refList = () => MODE() === 'en' ? 'Guías 31, 34, 49 y 59, Guía 22 y DBA de inglés, PEI, SIEE, DUA y PIAR' : 'Guías 31, 34, 49 y 59, Estándares, DBA, PEI, SIEE, DUA y PIAR';
function refChips(q){ const ids = refsOf(q).filter(id => refOn(REFM[id])); if(!ids.length) return '';
  return `<div class="refrow"><span class="tiny muted"><b>Repasar el referente:</b></span>${ids.map(id => `<button class="chip ver" data-act="refOpen" data-v="${esc(id)}">${esc(REFM[id].sh || REFM[id].t)}</button>`).join('')}</div>`; }
function refBody(r){
  const html = md(r.md).replace(/\((verificar[^)]*)\)/g, '<span class="chip pend">$1</span>');
  return `<p class="small muted" style="margin-top:0">${esc(r.sub)}${(r.pend || []).length ? ` · <span class="chip pend">${r.pend.length} ${r.pend.length === 1 ? 'punto' : 'puntos'} por verificar</span>` : ` · <span class="chip of">verificado en la fuente oficial</span>`}</p>
    <div class="lesson">${html}</div>
    <div class="card tight tiny muted" style="margin-top:10px"><b>Fuentes leídas:</b> ${r.fu.map(esc).join(' · ')}</div>`;
}
const refCases = id => QS.filter(q => (q.rf || []).includes(id));
const refCites = id => QS.filter(q => !(q.rf || []).includes(id) && refsOf(q).includes(id));
function refBtns(r){
  const c = refCases(r.id).length, m = refCites(r.id).length;
  if(SES && !SES.done) return `<p class="tiny muted">Para practicar este referente, termine o pause primero la sesión que tiene abierta.</p>`;
  return `<div class="grid2" style="margin-top:10px"><button class="btn pri" data-act="startRef" data-v="${esc(r.id)}" data-w="c" ${c ? '' : 'disabled'}>Casos del referente (${c})</button><button class="btn" data-act="startRef" data-v="${esc(r.id)}" data-w="m" ${m ? '' : 'disabled'}>Preguntas que lo citan (${m})</button></div>`;
}
let ESP = null;          // { sims:[...], qs:[...] } desde el archivo personal
let QALL = {}, QS = [], QMAP = {};
const isImg = u => typeof u === 'string' && /^data:image\/(png|jpe?g|gif|webp|svg\+xml);base64,[A-Za-z0-9+/=\s]+$/.test(u);
function espConvert(raw){
  const R = raw.recursos || {};
  const sims = (raw.simulacros||[]).filter(s => s && typeof s.id === 'string').map(s => ({ id:String(s.id), ed:+s.edicion||0, esp:String(s.especialidad||''), n:+s.preguntas||0, min:+s.minutos||0, sit:+s.situaciones||0 }));
  const smap = Object.fromEntries(sims.map(s => [s.id, s]));
  const qs = [];
  (raw.preguntas||[]).forEach(q => {
    if(!q || typeof q !== 'object' || !q.opciones || typeof q.opciones !== 'object') return;
    const k = COMPC[q.componente]; const sim = String(q.id_simulacro||'');
    if(!k || !smap[sim] || !q.id || !(q.respuesta_correcta in q.opciones)) return;
    const dist = q.distractores && typeof q.distractores === 'object' ? q.distractores : {};
    qs.push({ id:'E:'+String(q.id), oid:String(q.id), k, t:String(q.tema||''), c:String(q.situacion||''), s:'E:'+sim+':'+(q.situacion_numero||q.numero), p:String(q.pregunta||''),
      o:Object.keys(q.opciones).sort().map(L => ({ L, t:String(q.opciones[L]), fb:'', ty: L === q.respuesta_correcta ? '' : String(dist[L]||''), ok: L === q.respuesta_correcta })),
      a:q.respuesta_correcta, d:0, j:String(q.justificacion||''), src:'e', sim, ed:+q.simulacro||smap[sim].ed, num:+q.numero||0, sn:+q.situacion_numero||0,
      img: isImg(R[q.imagen]) ? R[q.imagen] : '', imgj: isImg(R[q.imagen_justificacion]) ? R[q.imagen_justificacion] : '',
      comp: String(q.competencia||''), com: String(q.comentario||''), espc: String(q.especialidad||smap[sim].esp) });
  });
  return { sims, qs, n: qs.length, nimg: qs.filter(q => q.img).length };
}
const espSims = m => ESP ? ESP.sims.filter(s => s.esp === MODES[m].t) : [];
function rebuildCatalog(){
  const m = MODE(), cs = compsOf(m);
  QALL = Object.fromEntries(GEN.map(q => [q.id, q]));
  QS = GEN.filter(q => inMode(q, m, cs));
  if(ESP){ const ids = new Set(espSims(m).map(s => s.id)); ESP.qs.forEach(q => { QALL[q.id] = q; if(ids.has(q.sim) && cs.includes(q.k)) QS.push(q); }); }
  QMAP = Object.fromEntries(QS.map(q => [q.id, q]));
  document.documentElement.dataset.mode = m;
}
const inMode = (q, m, cs) => cs.includes(q.k) && !(q.xm && q.xm.includes(m));
const lvOK = (q, lv) => lv === '0' || q.d === +lv;
const dlev = q => q.d || 0;
const lvChip = q => q.src === 'e' ? `<span class="chip ver">Simulacro ${esc(q.ed)}</span>` : `<span class="chip">${q.d===3?'●●● tercer nivel':q.d===2?'●●○ segundo nivel':'●○○ primer nivel'}</span>`;
const srcName = q => q.src === 'e' ? 'Su banco personal (simulacro '+q.sim+', pregunta '+q.num+')' : q.src === 'n' ? 'Pregunta nueva del banco OSYC' : 'Banco general revisado';

/* ---------- registro de respuestas y repaso espaciado ---------- */
const INTV = [1, 2, 4, 8, 16, 35];
function day(d=today()){ const D = M().days; if(!D[d]) D[d] = { sec:0, q:0, ok:0 }; return D[d]; }
let lastAns = 0;
function recordAnswer(q, sel, conf, ok){
  const st = M().qs[q.id] || (M().qs[q.id] = { n:0, ok:0, box:0, due:today() });
  st.n++; if(ok) st.ok++;
  if(!ok) st.box = 0; else if(conf === 'seguro') st.box = Math.min(INTV.length-1, st.box+1); else st.box = Math.max(1, st.box);
  st.due = addDays(today(), ok ? INTV[st.box] : 1);
  st.last = { ok, conf, d: today() }; save('qs');
  const D = day(); D.q++; if(ok) D.ok++;
  const t = now(); if(lastAns) D.sec += Math.min(300, Math.round((t - lastAns)/1000)); lastAns = t; save('days');
}
const isDue = q => { const s = M().qs[q.id]; return s && s.n && s.due <= today(); };
const isErr = q => { const s = M().qs[q.id]; return s && s.last && (!s.last.ok || s.last.conf === 'adivine'); };
function streak(){ let s = 0, d = today(); const D = M().days; if(!(D[d] && D[d].q)) d = addDays(d, -1); while(D[d] && D[d].q){ s++; d = addDays(d, -1); } return s; }
function adaptivePick(n, pool){
  const sc = pool.map(q => { const s = M().qs[q.id]; let w = !s ? 2 : (s.last && !s.last.ok) ? 3 : isDue(q) ? 2.5 : 0.6; if(q.d === 3) w += .4; return [q.id, w + Math.random()*1.2]; });
  return sc.sort((a,b) => b[1]-a[1]).slice(0, n).map(x => x[0]);
}

/* ---------- interfaz ---------- */
function toast(t){ const el = document.createElement('div'); el.className = 'toast'; el.textContent = t; document.body.appendChild(el); setTimeout(() => el.remove(), 2800); }
function modal(html){ closeModal(); const m = document.createElement('div'); m.className = 'modal'; m.id = 'modal'; m.innerHTML = '<div class="sheet">'+html+'</div>'; m.addEventListener('click', e => { if(e.target === m) closeModal(); }); document.body.appendChild(m); }
function closeModal(){ const m = document.getElementById('modal'); if(m) m.remove(); }
const ICON = {
  inicio:'<path d="M3 11l9-8 9 8"/><path d="M5 10v10h14V10"/>',
  practica:'<path d="M4 4h16v16H4z"/><path d="M8 9h8M8 13h8M8 17h5"/>',
  sims:'<circle cx="12" cy="13" r="8"/><path d="M12 9v4l3 2M9 2h6"/>',
  avance:'<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>',
  mas:'<circle cx="5" cy="12" r="1.8"/><circle cx="12" cy="12" r="1.8"/><circle cx="19" cy="12" r="1.8"/>'
};
const svgI = (p, w=24) => '<svg viewBox="0 0 24 24" width="'+w+'" height="'+w+'" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">'+p+'</svg>';
const LETC = ['#FFC93C','#4B9BF0','#2FB86E','#F2545B'];
function applyTheme(){
  const t = S.settings.theme; const dark = t === 'oscuro' || (t === 'auto' && matchMedia('(prefers-color-scheme: dark)').matches);
  document.documentElement.dataset.theme = dark ? 'dark' : 'light';
  document.documentElement.style.setProperty('--fs', (S.settings.fs||16)+'px');
  const mc = $('meta[name=theme-color]'); if(mc) mc.content = dark ? '#0C1230' : (MODE() === 'ma' ? '#1D4E9E' : MODE() === 'en' ? '#8A2D52' : '#0B4F3C');
}
try{ matchMedia('(prefers-color-scheme: dark)').addEventListener('change', applyTheme); }catch(e){}

let route = 'inicio', routeArg = '';
function go(r){ location.hash = r; }
function parseHash(){ const h = decodeURIComponent(location.hash.replace(/^#/, '')) || 'inicio'; const i = h.indexOf('-'); route = i > 0 ? h.slice(0, i) : h; routeArg = i > 0 ? h.slice(i+1) : ''; }
window.addEventListener('hashchange', () => { const prev = route; parseHash(); if(prev === 'quiz' && route !== 'quiz' && SES && !SES.done) pauseSession(); render(); window.scrollTo(0,0); });

const TITLES = { inicio:'OSYC · Concurso docente 2026', practica:'Practicar', sims:'Simulacros', avance:'Avance', mas:'Más', quiz:'Pregunta', res:'Resultados', rev:'Repaso del simulacro', banco:'Banco de preguntas', refs:'Referentes para repasar', ref:'Referente', sobre:'Sobre el concurso', datos:'Copias y banco personal', ajustes:'Ajustes' };
const TABOF = { inicio:'inicio', practica:'practica', banco:'practica', quiz:'practica', sims:'sims', res:'sims', rev:'sims', avance:'avance' };
function render(){
  const tab = TABOF[route] || 'mas';
  const back = !['inicio','practica','sims','avance','mas'].includes(route);
  const md_ = MODES[MODE()];
  $('#top').innerHTML = '<div class="wrap">'+(back ? '<button class="iconbtn" data-act="back" aria-label="Volver">'+svgI('<path d="M15 18l-6-6 6-6"/>')+'</button>' : '')+
    '<div class="ttl">'+esc(TITLES[route]||'')+'</div><button class="modebtn" data-act="modeSwap" title="Cambiar de área">'+(S.settings.mode ? esc(md_.short)+' ⇄' : 'Elegir área')+'</button><span class="pill" title="Días seguidos estudiando">'+svgI('<path d="M12 2c2 4 6 5 6 10a6 6 0 0 1-12 0c0-3 2-4 2-7 2 1 3 2 4 4 0-3 0-5 0-7z"/>',16)+streak()+'</span><span class="net'+(navigator.onLine===false?' off':'')+'" title="'+(navigator.onLine===false?'Sin conexión: la app sigue funcionando':'Con conexión')+'"></span></div>';
  $('#tabs').innerHTML = ['inicio','practica','sims','avance','mas'].map(t => '<button class="'+(t===tab?'on':'')+'" data-go="'+t+'">'+svgI(ICON[t])+({inicio:'Inicio',practica:'Practicar',sims:'Simulacros',avance:'Avance',mas:'Más'})[t]+'</button>').join('');
  const V = VIEWS[route] || VIEWS.inicio;
  $('#main').innerHTML = '<div class="wrap">'+V(routeArg)+'</div>';
  if(AFTER[route]) AFTER[route](routeArg);
  if(route === 'quiz' && SES && !SES.done) sesStore();
}
const AFTER = {};
const VIEWS = {};

function modeCard(){
  const m = S.settings.mode;
  return `<div class="card"><h3>${m ? 'Área que está estudiando' : '¿Qué área va a estudiar?'}</h3>${m ? '' : '<p class="small">Cada área guarda su propio avance, sus simulacros y su repaso. Puede cambiar cuando quiera.</p>'}<div class="modes">${Object.entries(MODES).map(([k, x]) => `<button class="${m === k ? 'on' : ''}" data-act="setMode" data-v="${k}">${esc(x.t)}<small>${QS_count(k)} preguntas${espSims(k).length ? ' · '+espSims(k).length+' simulacros personales' : ''}</small></button>`).join('')}</div></div>`;
}
function QS_count(m){ const cs = compsOf(m); let n = GEN.filter(q => inMode(q, m, cs)).length; if(ESP){ const ids = new Set(espSims(m).map(s => s.id)); n += ESP.qs.filter(q => ids.has(q.sim)).length; } return n; }

VIEWS.inicio = () => {
  const mo = MODE(), all = Object.values(M().qs), n = all.reduce((a,s)=>a+s.n,0), ok = all.reduce((a,s)=>a+s.ok,0);
  const due = QS.filter(isDue).length, err = QS.filter(isErr).length, d3 = QS.filter(q => q.d === 3).length;
  const last = M().sims[M().sims.length-1];
  const espC = ESP ? '' : `<div class="card yel"><h3>¿Tiene su banco de simulacros?</h3><p class="small">Si compró o tiene un banco de simulacros en JSON, cárguelo aquí. Queda guardado solo en este teléfono, con sus imágenes, y aparece en Simulacros y en la práctica por componente.</p><button class="btn full" data-go="datos">Cargar mi banco de simulacros (JSON personal)</button></div>`;
  return (S.settings.mode ? '' : modeCard()) + pausedCard() +
  `<div class="card sky"><h2 style="margin-bottom:4px">${esc(MODES[mo].t)}</h2><p class="small" style="margin:0">${QS.length} preguntas en este modo · ${d3} de tercer nivel.</p>
   <div class="grid3" style="margin-top:10px"><div class="stat"><b>${n}</b><span>respondidas</span></div><div class="stat"><b>${pct(ok,n)}%</b><span>acierto</span></div><div class="stat"><b>${due}</b><span>para repasar hoy</span></div></div></div>
  <div class="card"><h3>Para hoy</h3>
   <button class="btn pri full" data-act="startD3">Practicar 20 de tercer nivel</button>
   <div class="grid2" style="margin-top:10px"><button class="btn" data-act="startDue" ${due?'':'disabled'}>Repaso del día (${due})</button><button class="btn" data-act="startErrors" ${err?'':'disabled'}>Mis errores (${err})</button></div>
   <button class="btn full" style="margin-top:10px" data-act="startExam">Simulacro tipo examen · 140 en 5 h</button>
   ${last ? `<p class="small" style="margin:10px 0 0">Último simulacro: <b>${pct(last.ok,last.n)}%</b> el ${esc(fmtFecha(last.date))}. <a href="#rev-${M().sims.length-1}">Repasarlo</a></p>` : ''}</div>` + espC +
  (S.settings.mode ? modeCard() : '') +
  `<div class="card tight read" data-go="refs"><b>Referentes para repasar</b><div class="small muted">${esc(refList())}: qué son, lo más importante y casos de práctica.</div></div>` +
  `<div class="card tight small"><a href="#sobre">Sobre el concurso</a>: qué se sabe de la prueba y qué debe verificar en cnsc.gov.co.</div>`;
};

/* ---------- práctica por componente ---------- */
VIEWS.practica = () => {
  const lv = S.settings.lvl || '0', m = MODE();
  const seg = `<div class="seg" style="margin:10px 0">${[['0','Todos'],['1','Nivel 1'],['2','Nivel 2'],['3','Nivel 3']].map(([v,t]) => `<button class="${lv===v?'on':''}" data-act="lvl" data-v="${v}">${t}</button>`).join('')}</div>`;
  const rows = compsOf(m).map(k => {
    const all = QS.filter(q => q.k === k), g = all.filter(q => q.src !== 'e'), e = all.filter(q => q.src === 'e');
    const pool = all.filter(q => lvOK(q, lv)); const st = all.map(q => M().qs[q.id]).filter(Boolean); const n = st.reduce((a,s)=>a+s.n,0), ok = st.reduce((a,s)=>a+s.ok,0);
    const dd = [1,2,3].map(d => g.filter(q => q.d === d).length);
    return `<div class="card tight"><div class="between"><b>${esc(COMPN[k])}</b><span class="chip">${all.length}</span></div>
      <div class="tiny muted">Nivel 1: ${dd[0]} · nivel 2: ${dd[1]} · nivel 3: ${dd[2]}${g.some(q => q.src === 'n') ? ` · ${g.filter(q => q.src === 'n').length} nuevas` : ''}${e.length ? ` · ${e.length} de su banco personal` : ''}${n ? ` · acierto ${pct(ok,n)}% en ${n} respuestas` : ''}</div>
      <div class="grid2" style="margin-top:8px"><button class="btn sm pri" data-act="startComp" data-k="${k}" ${pool.length?'':'disabled'}>Practicar 10${lv!=='0'?' de nivel '+lv:''}</button><button class="btn sm" data-act="startCompD3" data-k="${k}" ${g.some(q=>q.d===3)?'':'disabled'}>Solo tercer nivel</button></div>
      ${e.length ? `<button class="btn sm full" style="margin-top:8px" data-act="startCompEsp" data-k="${k}">De mis simulacros (${e.length})</button>` : ''}</div>`;
  }).join('');
  return `<p class="small">Elija el nivel y el componente. Primero salen las que no ha visto, las que falló y las que tocan repaso hoy.</p>${seg}${rows}
    <div class="grid2"><button class="btn" data-go="banco">Banco de preguntas</button><button class="btn" data-go="datos">Cargar mi banco de simulacros (JSON personal)</button></div>`;
};
VIEWS.banco = () => {
  const m = MODE();
  const rows = compsOf(m).map(k => { const a = QS.filter(q => q.k === k), g = a.filter(q => q.src === 'g'), n = a.filter(q => q.src === 'n'), e = a.filter(q => q.src === 'e');
    return `<tr><td>${esc(COMPS[k])}</td><td>${g.length}</td><td>${n.length}</td><td>${e.length}</td><td>${[1,2,3].map(d => a.filter(q => q.d === d).length).join(' / ')}</td></tr>`; }).join('');
  const nv = Object.entries(DATA.meta.nuevas || {}); const sims = espSims(m);
  return `<div class="card"><h3>${esc(MODES[m].t)}: ${QS.length} preguntas</h3><div class="lesson"><div class="tbl"><table><thead><tr><th>Componente</th><th>Generales</th><th>Nuevas</th><th>Banco personal</th><th>Nivel 1 / 2 / 3</th></tr></thead><tbody>${rows}</tbody></table></div></div>
    <p class="tiny muted">Las preguntas del banco personal no traen nivel de dificultad; se practican por componente y en sus simulacros.</p></div>
    <div class="card tight small"><b>Generales revisadas:</b> 3.000 preguntas (500 por componente), cada una con tres opciones, explicación de cada opción y nivel de dificultad revisado. En este modo se usan los cuatro componentes comunes y el de su área.</div>
    <div class="card tight small"><b>Preguntas nuevas:</b> ${nv.length ? nv.map(([f, x]) => `${esc(f)}: ${x.ok} incluidas`).join(' · ') : 'esta versión no trae preguntas nuevas.'}</div>
    <div class="card tight small"><b>Banco personal:</b> ${ESP ? `${ESP.n} preguntas cargadas; en este modo, ${sims.map(s => esc(s.id)+' ('+s.n+')').join(', ') || 'ningún simulacro'}.` : 'no ha cargado su archivo.'} <a href="#datos">Administrar</a></div>`;
};

/* ---------- motor de preguntas, pausa y retomo (la pausa se guarda por modo) ---------- */
let SES = null, PAUSED = null;
const sesKey = () => MODE()+':ses';
function sesStore(){ if(!SES || SES.done || SES.ids.length < 2) return; const o = JSON.parse(JSON.stringify(SES)); o.el = Math.max(0, Math.floor((now()-SES.start)/1000)); o.saved = now(); delete o.start; PAUSED = o; try{ Store.set(SES.modo+':ses', o); }catch(e){} }
function sesClear(){ PAUSED = null; try{ Store.del(sesKey()); }catch(e){} }
function pauseSession(quiet){ if(!SES || SES.done) return; clearInterval(window.__tm); sesStore(); SES = null; if(!quiet && PAUSED) toast('Quedó en pausa. La retoma en Inicio o en Simulacros.'); }
function resumeSession(){ const p = PAUSED; if(!p) return; closeModal(); SES = JSON.parse(JSON.stringify(p)); SES.start = now() - (p.el||0)*1000; delete SES.el; delete SES.saved; SES.done = false; SES.ids = SES.ids.filter(id => QMAP[id]); if(!SES.ids.length){ SES = null; sesClear(); return toast('Las preguntas de esa sesión ya no están disponibles.'); } SES.i = Math.min(SES.i, SES.ids.length-1); go('quiz'); if(route === 'quiz') render(); }
function pausedInfo(p){ const r = Object.values(p.ans||{}).filter(a => a && a.sel != null).length; const rest = p.limit ? Math.max(0, p.limit - (p.el||0)) : 0;
  return `${p.mode === 'sim' ? (p.fb ? 'Simulacro con retroalimentación' : 'Simulacro') : 'Práctica'}${p.title ? ' «'+esc(p.title)+'»' : ''} de ${p.ids.length} preguntas: ${r} respondidas${p.limit ? `, quedan ${Math.floor(rest/60)}:${pad(rest%60)} de tiempo` : ''}. Va en la pregunta ${(p.i||0)+1}.`; }
function pausedCard(){ if(!PAUSED || SES) return ''; const d = new Date(PAUSED.saved || now());
  return `<div class="card" style="border-color:var(--warn)"><h3>Tiene una sesión en pausa</h3><p class="small">${pausedInfo(PAUSED)}</p><p class="tiny muted">Guardada el ${d.getDate()} de ${MESES[d.getMonth()]} a las ${d.getHours()}:${pad(d.getMinutes())}. El cronómetro queda detenido mientras está en pausa.</p><div class="grid2"><button class="btn pri" data-act="resumeSes">Retomar</button><button class="btn ghost" data-act="discardSes">Descartar</button></div></div>`; }
function startSession(ids, mode, opts={}){
  ids = ids.filter(id => QMAP[id]);
  if(!ids.length){ toast('No hay preguntas para esa selección.'); return; }
  if(PAUSED && !SES && ids.length > 1 && !opts.force){ window.__pendSes = [ids, mode, Object.assign({}, opts, { force:true })];
    modal(`<h3>Tiene una sesión en pausa</h3><p class="small">${pausedInfo(PAUSED)}</p><p class="small">Si empieza una nueva, la que está en pausa se pierde.</p><div class="grid2"><button class="btn pri" data-act="resumeSes">Retomar la pausada</button><button class="btn" data-act="discardStart">Descartarla y empezar</button></div>`); return; }
  SES = { modo: MODE(), mode, ids, i:0, ans:{}, start: now(), limit: opts.limit||0, flags:{}, title: opts.title||'', tipo: opts.tipo||'', esp: opts.esp||'', done:false, mix: opts.mix||null, fb: !!opts.fb };
  lastAns = now();
  go('quiz'); if(route === 'quiz') render();
}
const figura = (u, alt) => isImg(u) ? `<img class="qimg" src="${esc(u)}" alt="${esc(alt)}">` : '';
function stemHtml(q){ return `${q.c ? `<div class="caso">${esc(q.c)}${figura(q.img, 'Figura de la situación')}</div>` : figura(q.img, 'Figura de la situación')}<div class="qtext">${esc(q.p)}</div>`; }
function optFb(o){ if(o.ok) return o.fb ? '<b>Correcta.</b> '+esc(o.fb) : '<b>Correcta.</b>'; return (o.fb ? '<b>Por qué no.</b> '+esc(o.fb) : '') + (o.ty && o.ty !== 'Correcta' ? ` <span class="chip pend">${esc(o.ty)}</span>` : ''); }
VIEWS.quiz = () => {
  if(!SES) return PAUSED ? pausedCard() : '<p>No hay sesión activa.</p><button class="btn" data-go="practica">Ir a practicar</button>';
  const id = SES.ids[SES.i], q = QMAP[id], a = SES.ans[id] || {};
  const sim = SES.mode === 'sim', fbm = sim && SES.fb;
  const revealed = (!sim || fbm) && a.revealed;
  const opts = q.o.map((o, j) => {
    let cls = 'opt'; if(a.sel === j) cls += ' sel';
    if(revealed){ if(o.ok) cls += ' right'; else if(a.sel === j) cls += ' wrong'; }
    const fb = revealed ? optFb(o) : '';
    return `<button class="${cls}" data-act="pick" data-k="${j}" ${revealed?'disabled':''}><span class="let" style="background:${LETC[j%4]}">${esc(o.L)}</span><span>${esc(o.t)}</span>${fb ? `<span class="fb">${fb}</span>` : ''}</button>`;
  }).join('');
  const conf = a.sel != null && !revealed && !(sim && !fbm && a.conf) ? `<div class="small"><b>¿Qué tan seguro está?</b></div><div class="conf">${[['seguro','Seguro'],['dudoso','Dudoso'],['adivine','Adiviné']].map(([v,t]) => `<button data-act="conf" data-v="${v}" style="${a.conf===v?'background:var(--yellow);color:#111536':''}">${t}</button>`).join('')}</div>` : '';
  const head = `<div class="between small"><span><b>${SES.i+1}</b> / ${SES.ids.length} · ${esc(COMPS[q.k])} · ${lvChip(q)}${fbm ? ' · <span class="chip">con retroalimentación</span>' : ''}</span>${SES.limit ? `<span class="timer" id="timer"></span>` : ''}</div>
    <div class="bar" style="margin:6px 0 4px"><i style="width:${Math.round(100*(SES.i)/SES.ids.length)}%"></i></div>`;
  const nav = sim ? `<details class="card tight"><summary class="small"><b>Navegador</b> · ${Object.keys(SES.ans).filter(k=>SES.ans[k].sel!=null).length} respondidas${fbm ? ` · ${SES.ids.filter(x => SES.ans[x] && SES.ans[x].revealed && SES.ans[x].ok).length} correctas` : ''}</summary><div class="navq" style="margin-top:8px">${SES.ids.map((x,i)=>{ const ax = SES.ans[x]; const st = fbm && ax && ax.revealed ? (ax.ok ? 'background:var(--okbg);border-color:var(--ok)' : 'background:var(--badbg);border-color:var(--bad)') : ''; return `<button class="${ax&&ax.sel!=null?'a':''} ${SES.flags[x]?'f':''} ${i===SES.i?'cur':''}" ${st?`style="${st}"`:''} data-act="jump" data-i="${i}">${i+1}</button>`; }).join('')}</div></details>` : '';
  const hint = fbm && a.sel == null ? '<p class="tiny muted" style="margin:0 0 8px">Elija una opción y diga qué tan seguro está: enseguida verá si acertó y por qué.</p>' : '';
  const btns = sim
    ? hint + `<div class="grid2"><button class="btn ghost" data-act="prevQ" ${SES.i?'':'disabled'}>← Anterior</button>${SES.i < SES.ids.length-1 ? `<button class="btn pri" data-act="nextQ">Siguiente →</button>` : `<button class="btn red" data-act="finish">Entregar</button>`}</div><div class="grid2" style="margin-top:8px"><button class="btn sm" data-act="flag">${SES.flags[id]?'Quitar marca':'Marcar para revisar'}</button><button class="btn sm red" data-act="finish">Entregar ya</button></div><button class="btn ghost full" style="margin-top:8px" data-act="pauseSes">Pausar y guardar</button>`
    : revealed ? `<button class="btn pri full" data-act="${SES.i < SES.ids.length-1 ? 'nextQ' : 'finish'}">${SES.i < SES.ids.length-1 ? 'Siguiente →' : 'Ver resultados'}</button>`
    : `<button class="btn pri full" data-act="check" ${a.sel!=null && a.conf ? '' : 'disabled'}>Comprobar</button><div class="grid2" style="margin-top:8px"><button class="btn ghost" data-act="pauseSes">Pausar y guardar</button><button class="btn ghost" data-act="finish">Terminar</button></div>`;
  return head + nav + `<div class="card">${stemHtml(q)}${opts}${conf}${revealed ? fundHtml(q) : ''}</div>` + btns;
};
function fundHtml(q){
  return `${q.j ? `<div class="lesson exp"><h3>Justificación</h3>${md(q.j)}${figura(q.imgj, 'Figura de la justificación')}</div>` : ''}<div class="fund"><dl>
    ${q.g ? `<dt>La regla</dt><dd>${esc(q.g)}</dd>` : ''}
    <dt>Componente · tema</dt><dd>${esc(COMPN[q.k])}${q.t ? ' · '+esc(q.t) : ''}</dd>
    ${q.comp ? `<dt>Competencia</dt><dd>${esc(q.comp)}</dd>` : ''}
    ${q.f ? `<dt>Familia</dt><dd>${esc(q.f)}</dd>` : ''}
    <dt>Origen</dt><dd>${esc(srcName(q))}${q.fu ? ' · '+esc(q.fu) : ''}${q.v === false ? ' <span class="chip pend">fuente por verificar</span>' : ''}</dd>
  </dl>${q.com ? `<p class="small" style="margin:6px 0 0">${esc(q.com)}</p>` : ''}${q.r ? `<div class="recuerda" style="margin-bottom:0">${esc(q.r)}</div>` : ''}${refChips(q)}</div>`;
}
AFTER.quiz = () => {
  clearInterval(window.__tm);
  if(SES && SES.limit){
    const tick = () => { const el = $('#timer'); if(!el){ clearInterval(window.__tm); return; } const rest = SES.limit - Math.floor((now()-SES.start)/1000); if(rest <= 0){ clearInterval(window.__tm); toast('Se acabó el tiempo.'); finishSession(); return; } el.textContent = Math.floor(rest/3600) ? Math.floor(rest/3600)+':'+pad(Math.floor(rest/60)%60)+':'+pad(rest%60) : Math.floor(rest/60)+':'+pad(rest%60); el.classList.toggle('low', rest < Math.min(600, Math.ceil(SES.limit/5))); if(rest % 10 === 0) sesStore(); };
    tick(); window.__tm = setInterval(tick, 1000);
  }
};
function finishSession(){
  if(!SES) return;
  clearInterval(window.__tm);
  if(SES.mode === 'sim'){
    let ok = 0;
    SES.ids.forEach(id => { const a = SES.ans[id], q = QMAP[id]; if(!a || a.sel == null) return; const good = !!q.o[a.sel].ok; a.ok = good; if(good) ok++; recordAnswer(q, a.sel, a.conf || 'dudoso', good); });
    const res = { date: today(), n: SES.ids.length, ok, sec: Math.floor((now()-SES.start)/1000), por:{}, dif:[[0,0],[0,0],[0,0]], tipo: SES.tipo, esp: SES.esp, title: SES.title };
    if(SES.mix) res.mix = SES.mix; if(SES.fb) res.fb = 1; if(SES.limit) res.lim = SES.limit;
    SES.ids.forEach(id => { const q = QMAP[id], a = SES.ans[id]; if(q.d){ const b = res.dif[q.d-1]; b[1]++; if(a && a.ok) b[0]++; } const p = res.por[q.k] || (res.por[q.k] = [0,0]); p[1]++; if(a && a.ok) p[0]++; });
    res.q = SES.ids.map(id => { const a = SES.ans[id] || {}; return [id, a.sel == null ? -1 : a.sel, a.conf || '', SES.flags[id] ? 1 : 0]; });
    M().sims.push(res); SES.simIdx = M().sims.length - 1; save('sims');
  }
  SES.done = true; SES.end = now(); sesClear(); flush();
  go('res'); if(route === 'res') render();
}
function porTable(por, m){
  const ks = examOrder(m).filter(k => por[k]);
  return `<div class="lesson"><div class="tbl"><table><thead><tr><th>Componente</th><th>Aciertos</th><th>%</th></tr></thead><tbody>${ks.map(k => `<tr><td>${esc(COMPS[k])}</td><td>${por[k][0]} de ${por[k][1]}</td><td><b style="color:${por[k][0]/por[k][1]>=.8?'var(--ok)':por[k][0]/por[k][1]>=.6?'var(--warn)':'var(--bad)'}">${pct(por[k][0],por[k][1])}%</b></td></tr>`).join('')}</tbody></table></div></div>`;
}
VIEWS.res = () => {
  if(!SES || !SES.done) return '<p>No hay resultados recientes.</p><button class="btn" data-go="sims">Ir a simulacros</button>';
  const n = SES.ids.length; let ok = 0, ans = 0; const por = {};
  SES.ids.forEach(id => { const a = SES.ans[id], q = QMAP[id]; const good = a && a.sel != null && q.o[a.sel].ok; if(a && a.sel != null) ans++; if(good) ok++; const p = por[q.k] || (por[q.k] = [0,0]); p[1]++; if(good) p[0]++; });
  const p = pct(ok, n);
  const msg = p >= 85 ? 'Muy buen resultado. Sosténgalo con simulacros completos.' : p >= 70 ? 'Buen resultado. Repase las falladas y los componentes más bajos.' : p >= 55 ? 'Vaya por buen camino: repase las justificaciones de las falladas antes de seguir.' : 'Conviene repasar las justificaciones de las falladas y practicar por componente.';
  const wrong = SES.ids.filter(id => { const a = SES.ans[id]; return !a || a.sel == null || !QMAP[id].o[a.sel].ok; });
  return `<div class="card sky"><div class="between"><div><h2 style="margin:0">${p}%</h2><div class="small">${ok} de ${n} correctas · ${ans} respondidas · ${fmtMin(Math.floor((SES.end-SES.start)/1000))}</div></div></div><p class="small" style="margin:8px 0 0">${msg}</p></div>
   <div class="card"><h3>Por componente</h3>${porTable(por, SES.modo)}</div>
   <div class="grid2">${wrong.length ? '<button class="btn pri" data-act="retryWrong">Rehacer falladas ('+wrong.length+')</button>' : '<span></span>'}${SES.simIdx != null ? `<button class="btn" data-go="rev-${SES.simIdx}">Repasar una por una</button>` : '<button class="btn" data-go="practica">Seguir practicando</button>'}</div>`;
};
const CONFN = { seguro:'dijo «seguro»', dudoso:'dijo «dudoso»', adivine:'dijo «adiviné»' };
function revItem(q, sel, conf, flag, num){
  if(sel != null && sel < 0) sel = null;
  const ok = sel != null && q.o[sel] && q.o[sel].ok;
  const st = sel == null ? '<span class="chip pend">sin responder</span>' : ok ? '<span class="chip of">acertada</span>' : '<span class="chip pend">fallada</span>';
  const opts = q.o.map((o, k) => `<div class="opt ${o.ok ? 'right' : k === sel ? 'wrong' : ''}" style="cursor:default"><span class="let" style="background:${LETC[k%4]}">${esc(o.L)}</span><span>${k === sel ? '<b>Su respuesta:</b> ' : ''}${esc(o.t)}</span><span class="fb">${optFb(o)}</span></div>`).join('');
  return `<details style="border-top:2px dashed rgba(0,0,0,.12);padding:8px 0"><summary class="small"><b>${num}.</b> ${st}${flag ? ' <span class="chip">marcada</span>' : ''}${conf ? ` <span class="tiny muted">${esc(CONFN[conf] || conf)}</span>` : ''} <span class="tiny muted">${esc(COMPS[q.k])}</span><br><b>${esc(q.p)}</b></summary><div style="margin-top:8px">${stemHtml(q)}${opts}${fundHtml(q)}</div></details>`;
}
const simName = s => s.title || (s.tipo === 'examen' ? 'Tipo examen' : s.esp ? 'Simulacro '+s.esp : 'Personalizado');
function simRow(s, i){ return `<div class="between small" style="padding:6px 0;gap:8px"><span><b>${esc(simName(s))}</b> · ${esc(s.date)} · ${s.n} preguntas · ${fmtMin(s.sec)}${s.fb ? ' · con retroalimentación' : ''}</span><span class="row" style="gap:6px;flex-wrap:nowrap;align-items:center"><b style="color:${s.ok/s.n>=.8?'var(--ok)':s.ok/s.n>=.6?'var(--warn)':'var(--bad)'}">${pct(s.ok,s.n)}%</b><button class="btn sm" data-go="rev-${i}">Repasar</button></span></div>`; }
VIEWS.rev = arg => {
  const [si, fl] = String(arg || '').split('.'); const i = +si, s = M().sims[i];
  if(!s || !Array.isArray(s.q)) return '<p>Ese simulacro no está guardado en este modo.</p><button class="btn" data-go="sims">Volver</button>';
  const p = pct(s.ok, s.n);
  const items = s.q.map((r, k) => ({ k, id: r[0], sel: r[1] < 0 ? null : r[1], conf: r[2], flag: !!r[3], q: QALL[r[0]] }));
  const bad = it => it.sel == null || !it.q || !it.q.o[it.sel] || !it.q.o[it.sel].ok;
  const F = { t:['Todas', () => true], f:['Falladas', bad], d:['Acertadas con duda', it => !bad(it) && it.conf && it.conf !== 'seguro'], m:['Marcadas', it => it.flag] };
  const cur = F[fl] ? fl : 't', list = items.filter(F[cur][1]);
  const tabs = `<div class="row" style="margin:8px 0;gap:6px">${Object.entries(F).map(([k, [t, fn]]) => `<button class="btn sm ${k === cur ? 'pri' : ''}" data-go="rev-${i}.${k}">${t} (${items.filter(fn).length})</button>`).join('')}</div>`;
  const miss = items.filter(it => !it.q).length;
  const body = list.filter(it => it.q).map(it => revItem(it.q, it.sel, it.conf, it.flag, it.k + 1)).join('') || '<p class="muted small">No hay preguntas en este filtro.</p>';
  return `<div class="card sky"><h2 style="margin:0">${p}% · ${esc(simName(s))}</h2><div class="small">${s.ok} de ${s.n} correctas · ${esc(s.date)} · ${fmtMin(s.sec)}${s.fb ? ' · con retroalimentación' : ''}</div></div>
    <div class="card"><h3>Por componente</h3>${porTable(s.por || {}, MODE())}${s.dif && s.dif.some(x => x[1]) ? `<p class="tiny muted" style="margin:6px 0 0">Por nivel: ${s.dif.map((x, j) => x[1] ? `nivel ${j+1}: ${x[0]} de ${x[1]}` : '').filter(Boolean).join(' · ')}</p>` : ''}</div>
    <div class="grid2"><button class="btn pri" data-act="revRetry" data-i="${i}">Rehacer falladas</button><button class="btn" data-act="revAgain" data-i="${i}">Repetir con retroalimentación</button></div>
    ${tabs}${miss ? `<p class="tiny muted">${miss} preguntas de este simulacro ya no están disponibles (por ejemplo, si borró su banco personal).</p>` : ''}<div class="card">${body}</div>`;
};

/* ---------- simulacros ---------- */
const MIXP = [['d3','Solo tercer nivel',[0,0,100]],['p3','Predomina el tercer nivel (75 % nivel 3 y 25 % nivel 2)',[0,25,75]],['d23','Nivel 2 y 3, mitad y mitad',[0,50,50]],['mezcla','Los tres niveles (20 % / 40 % / 40 %)',[20,40,40]],['libre','Como venga del banco',null],['custom','Personalizada (escriba los porcentajes)',null]];
function mixSel(){ const m = S.settings.simMix; return m && m.p && Array.isArray(m.w) ? m : { p:'d3', w:[0,0,100] }; }
function mixCounts(n, w){ const t = w[0]+w[1]+w[2]; if(!t) return null; const raw = w.map(x => n*x/t), c = raw.map(Math.floor); let r = n - c[0]-c[1]-c[2];
  raw.map((x,i) => [x-c[i], i]).sort((a,b) => b[0]-a[0]).forEach(([,i]) => { if(r > 0 && w[i] > 0){ c[i]++; r--; } }); return c; }
const val = id => { const e = $('#'+id); return e ? e.value : ''; };
function simForm(){ return { n: Math.round(+val('simN')), min: Math.round(+val('simMin')), fb: val('simFb') === 'inm', p: val('simMix') || 'd3', ks: [...document.querySelectorAll('#simComps input:checked')].map(i => i.value), w: [1,2,3].map(d => clamp(Math.round(+val('simW'+d) || 0), 0, 100)) }; }
const genPool = ks => QS.filter(q => q.src !== 'e' && ks.includes(q.k));
function stratPick(pool, k, ks){
  if(k <= 0) return []; const m = MODE(); const wt = x => x === MODES[m].disc ? EXAM.DISC : EXAM[x] || 10; const W = ks.reduce((a, x) => a + wt(x), 0); let ids = [];
  ks.forEach(x => { const kk = Math.max(1, Math.round(k*wt(x)/W)); ids = ids.concat(shuffle(pool.filter(q => q.k === x).map(q => q.id)).slice(0, kk)); });
  ids = shuffle(ids).slice(0, k); if(ids.length < k){ const have = new Set(ids); ids = ids.concat(shuffle(pool.map(q => q.id).filter(x => !have.has(x))).slice(0, k-ids.length)); } return ids;
}
function runMixSim(f, c, fill){
  const pool = genPool(f.ks), by = [1,2,3].map(d => pool.filter(q => q.d === d));
  let ids = []; const short = [0,0,0];
  [0,1,2].forEach(i => { const got = stratPick(by[i], Math.min(c[i], by[i].length), f.ks); ids = ids.concat(got); short[i] = c[i] - got.length; });
  if(fill){ const near = [[1,2],[2,0],[1,0]]; [0,1,2].forEach(i => { let need = short[i]; near[i].forEach(j => { if(need <= 0) return; const have = new Set(ids); const extra = shuffle(by[j].map(q => q.id).filter(x => !have.has(x))).slice(0, need); ids = ids.concat(extra); need -= extra.length; }); }); }
  if(!ids.length) return toast('No hay preguntas para esa selección.');
  if(ids.length < f.n) toast(`El simulacro quedó de ${ids.length} preguntas: no hay más en esos componentes.`);
  startSession(groupBySit(shuffle(ids)), 'sim', { limit: f.min*60, mix: f.w.slice(), fb: f.fb, tipo:'custom' });
}
// deja juntas las preguntas que comparten situación, como en el examen
function groupBySit(ids){ const pos = {}, out = []; ids.forEach(id => { const s = QMAP[id].s; if(!(s in pos)){ pos[s] = out.length; out.push([]); } out[pos[s]].push(id); }); return out.flat(); }
// simulacro tipo examen: a lo sumo una pregunta por familia (vuelta a vuelta si no alcanzan), primero las de tercer nivel
function famPick(pool, n){
  const G = {}; pool.forEach(q => { const f = q.f || ('sit:'+q.s); (G[f] || (G[f] = [])).push(q); });
  const groups = shuffle(Object.values(G)).map(g => shuffle(g).sort((a,b) => b.d - a.d)).sort((a,b) => b[0].d - a[0].d);
  const out = []; for(let r = 0; out.length < n; r++){ let any = false; for(const g of groups){ if(out.length >= n) break; if(g[r]){ out.push(g[r]); any = true; } } if(!any) break; }
  return out;
}
function examPick(){
  const m = MODE(), plan = examOrder(m).map(k => [k, k === MODES[m].disc ? EXAM.DISC : EXAM[k]]);
  let ids = []; const info = [];
  plan.forEach(([k, n]) => { const got = famPick(genPool([k]), n); ids = ids.concat(groupBySit(shuffle(got.map(q => q.id)))); info.push([k, got.length, n]); });
  return { ids, info };
}
function updMix(){
  const el = $('#simMixInfo'); if(!el) return; const f = simForm(), P = MIXP.find(x => x[0] === f.p);
  if(P && P[2]){ [1,2,3].forEach((d,i) => { const e = $('#simW'+d); if(e) e.value = P[2][i]; }); f.w = P[2].slice(); }
  const W = $('#simMixW'); if(W) W.style.display = f.p === 'libre' ? 'none' : 'grid';
  const pool = genPool(f.ks), disp = [1,2,3].map(d => pool.filter(q => q.d === d).length);
  el.style.color = '';
  if(f.p === 'libre'){ el.innerHTML = `Disponibles en los componentes elegidos: ${disp[0]} de nivel 1 · ${disp[1]} de nivel 2 · ${disp[2]} de nivel 3.`; return; }
  const c = mixCounts(f.n || 0, f.w); if(!c){ el.textContent = 'Escriba al menos un porcentaje mayor que cero.'; el.style.color = 'var(--bad)'; return; }
  const falta = [0,1,2].filter(i => c[i] > disp[i]);
  el.innerHTML = `De ${f.n} preguntas saldrán <b>${c[0]}</b> de nivel 1, <b>${c[1]}</b> de nivel 2 y <b>${c[2]}</b> de nivel 3.<br>Disponibles: ${disp[0]} · ${disp[1]} · ${disp[2]}.` + (falta.length ? ` <b>No alcanzan las de nivel ${falta.map(i => i+1).join(' y ')}</b>: al empezar podrá completar con el nivel más cercano.` : '');
  if(falta.length) el.style.color = 'var(--warn)';
}
AFTER.sims = () => {
  ['simN','simMix'].forEach(id => { const e = $('#'+id); if(e) e.addEventListener('change', updMix); });
  [1,2,3].forEach(d => { const e = $('#simW'+d); if(e) e.addEventListener('input', () => { const s = $('#simMix'); if(s) s.value = 'custom'; updMix(); }); });
  document.querySelectorAll('#simComps input').forEach(e => e.addEventListener('change', updMix));
  updMix();
};
VIEWS.sims = () => {
  const m = MODE(), mx = mixSel(), sims = espSims(m), L = M().sims.map((s, i) => [s, i]).reverse();
  const espCard = sims.length ? `<div class="card"><h3>Simulacros de su banco personal</h3><p class="small">Salen completos, en el orden de sus situaciones y con su tiempo. Se califican por componente.</p>
      <label class="f" for="espFb">Retroalimentación</label><select id="espFb"><option value="fin">Al final, como en el examen</option><option value="inm">Inmediata, después de cada respuesta</option></select>
      ${sims.map(s => `<div class="comprow"><span><b>Simulacro ${esc(s.id)}</b><br><span class="tiny muted">${s.n} preguntas · ${s.sit} situaciones · ${fmtMin(s.min*60)}</span></span><button class="btn sm pri" data-act="startEsp" data-id="${esc(s.id)}">Empezar</button></div>`).join('')}</div>`
    : `<div class="card tight small"><b>Simulacros de su banco personal:</b> ${ESP ? 'su archivo no trae simulacros de esta área.' : 'cargue su archivo JSON para hacerlos aquí, con su tiempo y en su orden.'} <a href="#datos">Cargar mi banco de simulacros (JSON personal)</a></div>`;
  return pausedCard() + `<div class="card sky"><h3>Simulacro tipo examen</h3><p class="small">140 preguntas en 5 horas: 48 de Conocimientos pedagógicos, 12 de Lectura crítica, 12 de Razonamiento cuantitativo, 42 de ${esc(MODES[m].short)} y 26 de Prueba psicotécnica. Una pregunta por familia, primero las de tercer nivel.</p><p class="tiny" style="margin:0 0 8px">Es la distribución de los simulacros de práctica de 140 preguntas, no una estructura oficial de 2026: <a href="#sobre">qué verificar</a>.</p>
      <label class="f" for="exFb">Retroalimentación</label><select id="exFb"><option value="fin">Al final, como en el examen</option><option value="inm">Inmediata</option></select>
      <button class="btn pri full" style="margin-top:10px" data-act="startExam">Empezar el simulacro tipo examen</button></div>` + espCard +
    `<div class="card"><h3>Simulacro a su medida</h3>
      <div class="grid2"><div><label class="f" for="simN">Preguntas (mínimo 5)</label><input id="simN" type="number" min="5" max="200" value="${S.settings.simN}"></div><div><label class="f" for="simMin">Minutos</label><input id="simMin" type="number" min="5" max="300" value="${S.settings.simMin}"></div></div>
      <label class="f" for="simFb">Retroalimentación</label><select id="simFb"><option value="fin" ${S.settings.simFb?'':'selected'}>Al final</option><option value="inm" ${S.settings.simFb?'selected':''}>Inmediata</option></select>
      <label class="f" for="simMix">Mezcla de dificultad</label><select id="simMix">${MIXP.map(([v,t]) => `<option value="${v}" ${mx.p===v?'selected':''}>${t}</option>`).join('')}</select>
      <div id="simMixW" class="grid3" style="margin-top:8px">${[1,2,3].map((d,i) => `<div><label class="tiny" for="simW${d}">% nivel ${d}</label><input id="simW${d}" type="number" min="0" max="100" value="${mx.w[i]}"></div>`).join('')}</div>
      <p class="tiny" id="simMixInfo" style="margin:8px 0"></p>
      <div id="simComps" class="small">${compsOf(m).map(k => `<label style="display:flex;gap:8px;align-items:center;margin:6px 0"><input type="checkbox" value="${k}" checked style="width:auto"> ${esc(COMPN[k])}</label>`).join('')}</div>
      <button class="btn pri full" data-act="startSim">Empezar</button></div>
    <div class="card"><h3>Mis simulacros en ${esc(MODES[m].short)}</h3>${L.length ? L.map(([s, i]) => simRow(s, i)).join('') : '<p class="small muted">Todavía no ha hecho simulacros en esta área.</p>'}</div>`;
};

/* ---------- avance ---------- */
VIEWS.avance = () => {
  const m = MODE(), st = M().qs, all = Object.entries(st), n = all.reduce((a,[,s])=>a+s.n,0), ok = all.reduce((a,[,s])=>a+s.ok,0);
  const by = (fn) => { const r = {}; all.forEach(([id, s]) => { const q = QALL[id]; if(!q) return; const k = fn(q); const x = r[k] || (r[k] = [0,0]); x[0] += s.ok; x[1] += s.n; }); return r; };
  const bk = by(q => q.k), bd = by(q => q.d || 0);
  const conf = { seguro:[0,0], dudoso:[0,0], adivine:[0,0] }; all.forEach(([, s]) => { if(s.last && conf[s.last.conf]){ conf[s.last.conf][1]++; if(s.last.ok) conf[s.last.conf][0]++; } });
  const days = []; for(let i=13;i>=0;i--){ const d = addDays(today(), -i); days.push([d, M().days[d] ? M().days[d].q : 0]); } const mx = Math.max(1, ...days.map(x => x[1]));
  const bar = (a, b) => `<div class="bar ${b && a/b>=.8?'g':b && a/b>=.6?'y':'r'}" style="margin:4px 0 8px"><i style="width:${pct(a,b)}%"></i></div>`;
  return `<div class="card sky"><h3>${esc(MODES[m].t)}</h3><div class="grid3"><div class="stat"><b>${n}</b><span>respuestas</span></div><div class="stat"><b>${pct(ok,n)}%</b><span>acierto</span></div><div class="stat"><b>${M().sims.length}</b><span>simulacros</span></div></div><p class="tiny" style="margin:8px 0 0">Este avance es solo de esta área. El de las otras áreas se ve al cambiar de modo.</p></div>
    <div class="card"><h3>Por componente</h3>${compsOf(m).map(k => { const x = bk[k] || [0,0]; return `<div class="between small"><span>${esc(COMPN[k])}</span><b>${x[1] ? pct(x[0],x[1])+'% · '+x[1] : 'sin respuestas'}</b></div>${bar(x[0], x[1])}`; }).join('')}</div>
    <div class="card"><h3>Por nivel de dificultad</h3>${[1,2,3].map(d => { const x = bd[d] || [0,0]; return `<div class="between small"><span>Nivel ${d}</span><b>${x[1] ? pct(x[0],x[1])+'% · '+x[1] : '—'}</b></div>${bar(x[0], x[1])}`; }).join('')}${bd[0] ? `<div class="between small"><span>Banco personal (sin nivel)</span><b>${pct(bd[0][0],bd[0][1])}% · ${bd[0][1]}</b></div>${bar(bd[0][0], bd[0][1])}` : ''}</div>
    <div class="card"><h3>Seguridad al responder</h3><p class="tiny muted">Según su última respuesta a cada pregunta.</p>${[['seguro','Dijo «seguro»'],['dudoso','Dijo «dudoso»'],['adivine','Dijo «adiviné»']].map(([k, t]) => `<div class="between small"><span>${t}</span><b>${conf[k][1] ? pct(conf[k][0], conf[k][1])+'% de '+conf[k][1] : '—'}</b></div>`).join('')}${conf.seguro[1] >= 10 && conf.seguro[0]/conf.seguro[1] < .7 ? '<p class="small" style="color:var(--warn)">Falla más de lo que cree: cuando dice «seguro», acierta menos del 70 %. Lea las justificaciones antes de pasar a la siguiente.</p>' : ''}</div>
    <div class="card"><h3>Últimos 14 días</h3><div style="display:flex;gap:3px;align-items:flex-end;height:80px">${days.map(([d, q]) => `<div title="${esc(d)}: ${q}" style="flex:1;background:var(--water);border-radius:4px 4px 0 0;height:${Math.round(76*q/mx)+2}px"></div>`).join('')}</div><p class="tiny muted">Preguntas respondidas por día.</p></div>
    <button class="btn full" data-go="sims">Ver mis simulacros</button>`;
};

/* ---------- más ---------- */
VIEWS.mas = () => {
  const items = [['refs','Referentes para repasar',refList()+', con casos de práctica'],['sobre','Sobre el concurso','Qué se sabe de la prueba y qué verificar en cnsc.gov.co'],['banco','Banco de preguntas','Cuántas hay por componente, nivel y origen'],['datos','Cargar mi banco de simulacros (JSON personal)','Su archivo, guardado solo en este teléfono'],['datos','Copias de seguridad','Exportar e importar el avance de esta área'],['ajustes','Ajustes','Tema oscuro, tamaño de letra, borrar avance']];
  return modeCard() + items.map(([r, t, d]) => `<div class="card tight read" data-go="${r}"><b>${esc(t)}</b><div class="small muted">${esc(d)}</div></div>`).join('') + `<p class="tiny muted">Versión ${esc(APPV)} · ${esc(DATA.meta.fecha)}. Funciona sin internet una vez abierta.</p>`;
};
VIEWS.sobre = () => `<div class="card lesson">${md(DATA.sobre)}</div>`;
VIEWS.refs = () => `<p class="small">Lecturas cortas de los referentes que citan las explicaciones: qué es cada uno, lo más importante y qué tener en cuenta en el examen. Lo que no se pudo confirmar en la fuente oficial aparece marcado <span class="chip pend">verificar</span>.</p>` +
  refsOn().map(r => { const c = refCases(r.id).length, m = refCites(r.id).length;
    return `<div class="card tight read" data-go="ref-${esc(r.id)}"><b>${esc(r.t)}</b><div class="small muted">${esc(r.sub)}</div><div class="tiny muted" style="margin-top:4px">${c} ${c === 1 ? 'caso' : 'casos'} de práctica · ${m} ${m === 1 ? 'pregunta del banco lo cita' : 'preguntas del banco lo citan'} en este modo${(r.pend || []).length ? ' · ' + r.pend.length + ' por verificar' : ''}</div></div>`; }).join('') +
  (refsOn().length ? `<button class="btn full" data-act="startRefAll">Practicar 10 casos de todos los referentes</button>` : '');
VIEWS.ref = arg => { const r = REFM[arg]; if(!r || !refOn(r)) return '<p>Ese referente no está en esta versión.</p><button class="btn" data-go="refs">Ver los referentes</button>';
  return `<div class="card"><h2 style="margin:0 0 4px">${esc(r.t)}</h2>${refBody(r)}${refBtns(r)}</div><button class="btn ghost full" data-go="refs">← Todos los referentes</button>`; };
VIEWS.datos = () => {
  const m = MODE();
  const espInfo = ESP ? `<p class="small"><b>Cargado:</b> ${ESP.n} preguntas, ${ESP.nimg} con figura. Simulacros: ${ESP.sims.map(s => esc(s.id)).join(', ')}. En esta área: ${espSims(m).map(s => esc(s.id)).join(', ') || 'ninguno'}.</p><button class="btn sm red" data-act="espDel">Quitar mi banco de este teléfono</button>` : '<p class="small">Todavía no ha cargado su archivo.</p>';
  return `<div class="card"><h3>Cargar mi banco de simulacros (JSON personal)</h3><p class="small">Elija su archivo de banco de preguntas (por ejemplo, <i>Banco_preguntas_Doces.json</i>). La app toma la parte «Banco de preguntas especializadas» tal como viene, con sus imágenes, y la guarda solo en este teléfono. No se sube a ningún lado.</p>
      <input type="file" id="espFile" data-chg="espFile">${ESPMSG ? `<p class="small ${ESPMSG.ok?'':'warn'}" id="espMsg"><b>${ESPMSG.ok?'Listo:':'No se pudo cargar:'}</b> ${esc(ESPMSG.msg)}</p>` : ''}${espInfo}</div>
    <div class="card"><h3>Copia de seguridad de ${esc(MODES[m].short)}</h3><p class="small">Guarda las respuestas, el repaso y los simulacros de esta área. Cada una de las otras áreas tiene su propia copia.</p>
      <div class="grid2"><button class="btn" data-act="expDown">Descargar copia</button><button class="btn" data-act="expCopy">Copiar al portapapeles</button></div>
      <label class="f" for="impFile">Restaurar desde un archivo</label><input type="file" id="impFile" data-chg="impFile">
      <label class="f" for="impTxt">O pegue el texto de la copia</label><textarea id="impTxt"></textarea><button class="btn full" style="margin-top:8px" data-act="impPaste">Restaurar</button></div>`;
};
VIEWS.ajustes = () => `<div class="card"><h3>Tema</h3><div class="seg">${[['auto','Automático'],['claro','Claro'],['oscuro','Oscuro']].map(([v,t]) => `<button class="${S.settings.theme===v?'on':''}" data-act="theme" data-v="${v}">${t}</button>`).join('')}</div>
    <h3 style="margin-top:14px">Tamaño de letra</h3><div class="seg">${[[15,'Pequeña'],[16,'Normal'],[18,'Grande'],[20,'Muy grande']].map(([v,t]) => `<button class="${(S.settings.fs||16)===v?'on':''}" data-act="fs" data-v="${v}">${t}</button>`).join('')}</div></div>
  <div class="card"><h3>Borrar el avance de ${esc(MODES[MODE()].short)}</h3><p class="small">Borra respuestas, repaso y simulacros de esta área en este teléfono. Las otras áreas y el banco personal no se tocan.</p><button class="btn red" data-act="reset">Borrar avance de esta área</button></div>`;

/* ---------- banco personal ---------- */
let ESPMSG = null;
const mb = n => n < 102400 ? Math.max(1, Math.round(n/1024))+' KB' : (n/1048576).toLocaleString('es-CO', { maximumFractionDigits:1 })+' MB';
async function unzipJson(u8){
  // busca la primera entrada .json de un .zip (sin compresión o con deflate)
  const dv = new DataView(u8.buffer, u8.byteOffset, u8.byteLength); let eocd = -1;
  for(let i = u8.length - 22; i >= Math.max(0, u8.length - 66000); i--) if(dv.getUint32(i, true) === 0x06054b50){ eocd = i; break; }
  if(eocd < 0) throw new Error('el .zip está incompleto');
  let off = dv.getUint32(eocd + 16, true); const n = dv.getUint16(eocd + 10, true); const td = new TextDecoder();
  for(let k = 0; k < n; k++){
    if(dv.getUint32(off, true) !== 0x02014b50) break;
    const meth = dv.getUint16(off + 10, true), csz = dv.getUint32(off + 20, true), nl = dv.getUint16(off + 28, true), el = dv.getUint16(off + 30, true), cl = dv.getUint16(off + 32, true), lho = dv.getUint32(off + 42, true);
    const name = td.decode(u8.subarray(off + 46, off + 46 + nl)); off += 46 + nl + el + cl;
    if(!/\.json$/i.test(name) || /^__MACOSX\//.test(name)) continue;
    const start = lho + 30 + dv.getUint16(lho + 26, true) + dv.getUint16(lho + 28, true); const data = u8.subarray(start, start + csz);
    if(meth === 0) return data;
    if(meth !== 8) throw new Error('el .zip usa una compresión que el teléfono no abre');
    if(typeof DecompressionStream === 'undefined') throw new Error('este navegador no abre .zip; descomprímalo primero');
    return new Uint8Array(await new Response(new Blob([data]).stream().pipeThrough(new DecompressionStream('deflate-raw'))).arrayBuffer());
  }
  throw new Error('el .zip no trae ningún archivo .json');
}
async function espText(input){
  if(typeof input === 'string') return input;
  let u8 = new Uint8Array(input);
  if(!u8.length) throw new Error('el archivo llegó vacío (0 bytes). Descárguelo otra vez');
  if(u8[0] === 0x50 && u8[1] === 0x4b) u8 = await unzipJson(u8);
  if(u8[0] === 0x1f && u8[1] === 0x8b){ if(typeof DecompressionStream === 'undefined') throw new Error('el archivo está comprimido (.gz)'); u8 = new Uint8Array(await new Response(new Blob([u8]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer()); }
  let enc = 'utf-8'; if(u8[0] === 0xff && u8[1] === 0xfe) enc = 'utf-16le'; else if(u8[0] === 0xfe && u8[1] === 0xff) enc = 'utf-16be';
  return new TextDecoder(enc).decode(u8);
}
function findEsp(o, depth){
  if(!o || typeof o !== 'object' || depth > 3) return null;
  if(Array.isArray(o.preguntas) && Array.isArray(o.simulacros)) return o;
  const ks = Object.keys(o); const k = ks.find(x => /especializad/i.test(x));
  if(k){ const r = findEsp(o[k], depth + 1); if(r) return r; }
  for(const x of ks){ const r = findEsp(o[x], depth + 1); if(r) return r; }
  return null;
}
async function espLoad(input){
  let text; try{ text = await espText(input); }catch(e){ return { ok:false, msg:'No pude abrir el archivo: '+e.message+'.' }; }
  text = text.replace(/^\uFEFF/, '').trim();
  const size = (input && input.byteLength) || text.length;
  if(!text) return { ok:false, msg:'El archivo llegó vacío. Descárguelo otra vez y elíjalo de nuevo.' };
  if(text[0] === '<') return { ok:false, msg:'Ese archivo es una página web ('+mb(size)+'), no el banco. En Drive use «Descargar» y elija el archivo descargado.' };
  if(text[0] !== '{' && text[0] !== '[') return { ok:false, msg:'Ese archivo no es el banco en JSON: empieza por «'+text.slice(0, 20)+'». Elija banco-simulacros-osyc.json.' };
  let obj; try{ obj = JSON.parse(text); }catch(e){
    const cut = !/[}\]]$/.test(text);
    return { ok:false, msg: cut ? 'El archivo llegó incompleto ('+mb(size)+' leídos; el banco completo pesa unos 3,4 MB). Descárguelo otra vez cuando termine la descarga.' : 'El archivo tiene un error de formato JSON ('+mb(size)+' leídos): '+e.message+'.' };
  }
  const raw = findEsp(obj, 0);
  if(!raw) return { ok:false, msg:'El JSON se leyó bien ('+mb(size)+'), pero no trae la parte «Banco de preguntas especializadas» con sus preguntas y simulacros.' };
  const conv = espConvert(raw); if(!conv.n) return { ok:false, msg:'El archivo no trae preguntas que la app pueda leer.' };
  let keep = { simulacros: raw.simulacros, recursos: raw.recursos || {}, preguntas: raw.preguntas };
  // si ya hay un banco cargado (por ejemplo, el de la otra área), se juntan sin borrar nada
  let prev = null; try{ prev = await Store.get('esp', 'blobs'); }catch(e){}
  if(prev && Array.isArray(prev.preguntas) && Array.isArray(prev.simulacros)){
    const byId = (a, b) => { const m = new Map(); a.concat(b).forEach(x => { if(x && x.id != null) m.set(String(x.id), x); }); return [...m.values()]; };
    keep = { simulacros: byId(prev.simulacros, keep.simulacros), recursos: Object.assign({}, prev.recursos || {}, keep.recursos), preguntas: byId(prev.preguntas, keep.preguntas) };
  }
  try{ await Store.set('esp', keep, 'blobs'); }catch(e){ return { ok:false, msg:'No se pudo guardar en este teléfono: '+e.message }; }
  const all = keep === null ? conv : espConvert(keep); ESP = all; rebuildCatalog();
  const extra = all.n > conv.n ? ` En total tiene ${all.n} preguntas y los simulacros ${all.sims.map(x => x.id).join(', ')}.` : '';
  return { ok:true, msg:`Banco cargado: ${conv.n} preguntas, ${conv.sims.length} simulacros, ${conv.nimg} con figura.`+extra, n: all.n };
}
const readFile = f => f.text ? f.text() : new Promise((res, rej) => { const r = new FileReader(); r.onload = () => res(r.result); r.onerror = () => rej(r.error); r.readAsText(f); });
const readBytes = f => f.arrayBuffer ? f.arrayBuffer() : new Promise((res, rej) => { const r = new FileReader(); r.onload = () => res(r.result); r.onerror = () => rej(r.error); r.readAsArrayBuffer(f); });

/* ---------- copias de seguridad por modo ---------- */
function backup(){ const m = MODE(); return JSON.stringify({ app:'osyc-docente', modo:m, version:APPV, fecha:today(), datos:S.m[m] }); }
function restore(text){
  let o; try{ o = JSON.parse(String(text).replace(/^\uFEFF/, '').trim()); }catch(e){ return 'El texto no es una copia válida.'; }
  if(!o || o.app !== 'osyc-docente' || !o.datos) return 'Esa no es una copia de esta app.';
  if(o.modo !== MODE()) return `Esa copia es de ${MODES[o.modo] ? MODES[o.modo].short : 'otra área'}. Cambie a esa área para restaurarla.`;
  const d = o.datos, nb = blank(); MKEYS.forEach(k => { if(d[k] && typeof d[k] === 'object') nb[k] = d[k]; }); if(!Array.isArray(nb.sims)) nb.sims = [];
  S.m[MODE()] = nb; MKEYS.forEach(k => save(k)); return '';
}
function download(name, txt){ try{ const a = document.createElement('a'); a.href = URL.createObjectURL(new Blob([txt], { type:'application/json' })); a.download = name; document.body.appendChild(a); a.click(); a.remove(); }catch(e){ toast('No se pudo descargar: use «Copiar».'); } }
function copy(t){ try{ navigator.clipboard.writeText(t).then(() => toast('Copiado.'), () => toast('No se pudo copiar.')); }catch(e){ toast('No se pudo copiar.'); } }

/* ---------- cambio de modo ---------- */
async function setMode(m){
  if(!MODES[m]) return;
  if(SES && !SES.done) pauseSession(true);
  SES = null; await flush();
  S.settings.mode = m; save('settings'); rebuildCatalog(); applyTheme();
  PAUSED = null; try{ const p = await Store.get(m+':ses'); if(p && p.ids && p.ids.length) PAUSED = p; }catch(e){}
  if(['quiz','res','rev'].includes(route)) go('inicio'); render();
}

const ACT = {
  back: () => history.length > 1 ? history.back() : go('inicio'),
  setMode: d => setMode(d.v).then(() => toast('Ahora estudia '+MODES[d.v].short+'.')),
  modeSwap: () => setMode(S.settings.mode ? ({ cn:'ma', ma:'en', en:'cn' })[MODE()] : 'cn').then(() => toast('Ahora estudia '+MODES[MODE()].short+'.')),
  theme: d => { S.settings.theme = d.v; save('settings'); applyTheme(); render(); },
  fs: d => { S.settings.fs = +d.v; save('settings'); applyTheme(); render(); },
  lvl: d => { S.settings.lvl = d.v; save('settings'); render(); },
  startD3: () => startSession(adaptivePick(20, QS.filter(q => q.d === 3)), 'prac', { title:'20 de tercer nivel' }),
  startErrors: () => { const ids = QS.filter(isErr).map(q => q.id); startSession(shuffle(ids).slice(0, 30), 'prac', { title:'Mis errores' }); },
  startDue: () => { const ids = QS.filter(isDue).map(q => q.id); if(!ids.length) return toast('Nada pendiente para hoy.'); startSession(shuffle(ids).slice(0, 30), 'prac', { title:'Repaso del día' }); },
  startComp: d => { const lv = S.settings.lvl || '0'; startSession(groupBySit(adaptivePick(10, QS.filter(q => q.k === d.k && lvOK(q, lv)))), 'prac', { title: COMPS[d.k] }); },
  startCompD3: d => startSession(groupBySit(adaptivePick(10, QS.filter(q => q.k === d.k && q.d === 3))), 'prac', { title: COMPS[d.k]+' · tercer nivel' }),
  startCompEsp: d => startSession(groupBySit(adaptivePick(10, QS.filter(q => q.k === d.k && q.src === 'e'))), 'prac', { title: COMPS[d.k]+' · mis simulacros' }),
  startExam: () => { const r = examPick(); const short = r.info.filter(x => x[1] < x[2]); if(short.length) toast('Faltan preguntas en '+short.map(x => COMPS[x[0]]).join(', ')+'.');
    startSession(r.ids, 'sim', { limit: 300*60, fb: val('exFb') === 'inm', tipo:'examen', title:'Tipo examen' }); },
  startEsp: d => { const s = espSims(MODE()).find(x => x.id === d.id); if(!s) return toast('Ese simulacro no está en esta área.');
    const ids = QS.filter(q => q.src === 'e' && q.sim === s.id).sort((a,b) => a.num - b.num).map(q => q.id);
    startSession(ids, 'sim', { limit: (s.min || Math.round(ids.length*2.14))*60, fb: val('espFb') === 'inm', esp: s.id, tipo:'esp', title:'Simulacro '+s.id }); },
  startSim: () => {
    const f = simForm(); if(!(f.n >= 5)) return toast('El simulacro necesita al menos 5 preguntas.'); if(!(f.min >= 1)) return toast('Escriba los minutos.');
    S.settings.simN = f.n; S.settings.simMin = f.min; S.settings.simFb = f.fb; S.settings.simMix = { p: f.p, w: f.w }; save('settings');
    if(!f.ks.length) return toast('Elija al menos un componente.');
    if(f.p === 'libre') return startSession(groupBySit(stratPick(genPool(f.ks), f.n, f.ks)), 'sim', { limit: f.min*60, fb: f.fb, tipo:'custom' });
    const c = mixCounts(f.n, f.w); if(!c) return toast('Escriba al menos un porcentaje mayor que cero.');
    const pool = genPool(f.ks), by = [1,2,3].map(d => pool.filter(q => q.d === d).length), falta = [0,1,2].filter(i => c[i] > by[i]);
    if(falta.length){ window.__simPend = { f, c };
      modal(`<h3>No alcanzan las preguntas</h3><p class="small">En los componentes elegidos ${falta.map(i => `pidió ${c[i]} de nivel ${i+1} y hay ${by[i]}`).join('; ')}.</p><p class="small">Puede completar con el nivel más cercano, o cambiar la mezcla.</p><div class="grid2"><button class="btn pri" data-act="startSimFill">Completar y empezar</button><button class="btn" data-act="closeM">Cambiar la mezcla</button></div>`); return; }
    runMixSim(f, c, false);
  },
  startSimFill: () => { closeModal(); const p = window.__simPend; window.__simPend = null; if(p) runMixSim(p.f, p.c, true); },
  revRetry: d => { const s = M().sims[+d.i]; if(!s) return; const ids = s.q.filter(r => QMAP[r[0]] && (r[1] < 0 || !QMAP[r[0]].o[r[1]] || !QMAP[r[0]].o[r[1]].ok)).map(r => r[0]); if(!ids.length) return toast('No hay falladas en ese simulacro.'); startSession(ids, 'prac', { title:'Falladas del '+s.date }); },
  revAgain: d => { const s = M().sims[+d.i]; if(!s) return; const ids = s.q.map(r => r[0]).filter(id => QMAP[id]); startSession(ids, 'sim', { fb:true, title:'Repetición: '+simName(s), limit: s.lim || 0, tipo: s.tipo, esp: s.esp }); },
  retryWrong: () => { const ids = SES.ids.filter(id => { const a = SES.ans[id]; return !a || a.sel == null || !QMAP[id].o[a.sel].ok; }); startSession(ids, 'prac', { title:'Falladas' }); },
  pick: d => { const id = SES.ids[SES.i]; const a = SES.ans[id] || (SES.ans[id] = {}); if(a.revealed) return; a.sel = +d.k; render(); },
  conf: d => { const id = SES.ids[SES.i]; const a = SES.ans[id]; if(!a) return; a.conf = d.v; if(SES.mode === 'sim' && !SES.fb){ render(); } else ACT.check(); },
  check: () => {
    const id = SES.ids[SES.i], q = QMAP[id], a = SES.ans[id]; if(!a || a.sel == null || !a.conf) return;
    a.revealed = true; const ok = !!q.o[a.sel].ok; a.ok = ok;
    if(SES.mode !== 'sim') recordAnswer(q, a.sel, a.conf, ok);
    render();
    try{ navigator.vibrate && navigator.vibrate(ok ? 30 : [60,40,60]); }catch(e){}
  },
  nextQ: () => { if(SES.i < SES.ids.length-1){ SES.i++; render(); window.scrollTo(0,0); } },
  prevQ: () => { if(SES.i > 0){ SES.i--; render(); } },
  jump: d => { SES.i = +d.i; render(); },
  flag: () => { const id = SES.ids[SES.i]; SES.flags[id] = !SES.flags[id]; render(); },
  finish: () => { if(SES.mode === 'sim'){ const left = SES.ids.filter(id => !SES.ans[id] || SES.ans[id].sel == null).length; if(left) return confirmSheet(`Quedan ${left} sin responder. ¿Entregar?`, 'finishNow'); } finishSession(); },
  finishNow: () => { closeModal(); finishSession(); },
  pauseSes: () => { pauseSession(); go('sims'); },
  resumeSes: () => resumeSession(),
  discardSes: () => confirmSheet('¿Descartar la sesión en pausa? Se pierden sus respuestas.', 'discardNow'),
  discardNow: () => { closeModal(); sesClear(); render(); toast('Sesión descartada.'); },
  discardStart: () => { closeModal(); const p = window.__pendSes; window.__pendSes = null; sesClear(); if(p) startSession(...p); },
  closeM: () => closeModal(),
  refOpen: d => { const r = REFM[d.v]; if(!r) return; modal(`<h3 style="margin-top:0">${esc(r.t)}</h3>${refBody(r)}${refBtns(r)}<button class="btn ghost full" style="margin-top:8px" data-act="closeM">Cerrar</button>`); },
  startRef: d => { closeModal(); const r = REFM[d.v]; if(!r) return; const pool = d.w === 'm' ? refCites(r.id) : refCases(r.id);
    startSession(d.w === 'm' ? groupBySit(adaptivePick(10, pool)) : pool.map(q => q.id), 'prac', { title: (d.w === 'm' ? 'Preguntas que citan: ' : 'Casos: ') + (r.sh || r.t) }); },
  startRefAll: () => { const pool = QS.filter(q => (q.rf || []).length); startSession(groupBySit(adaptivePick(10, pool)), 'prac', { title: 'Referentes del MEN' }); },
  espDel: () => confirmSheet('¿Quitar su banco personal de este teléfono? Su avance se conserva, pero esas preguntas dejan de aparecer.', 'espDelNow'),
  espDelNow: async () => { closeModal(); await Store.del('esp', 'blobs'); ESP = null; ESPMSG = null; rebuildCatalog(); render(); toast('Banco personal quitado.'); },
  expDown: () => download('osyc-'+MODE()+'-avance-'+today()+'.json', backup()),
  expCopy: () => copy(backup()),
  impPaste: () => { const e = $('#impTxt'); const err = restore(e ? e.value : ''); if(err) return toast(err); toast('Avance restaurado.'); render(); },
  reset: () => confirmSheet('Se borrará el avance de '+MODES[MODE()].short+' en este teléfono. ¿Seguro?', 'resetNow'),
  resetNow: async () => { closeModal(); S.m[MODE()] = blank(); MKEYS.forEach(k => save(k)); sesClear(); await flush(); render(); toast('Avance borrado.'); }
};
const CHG = {
  espFile: async (el) => { const f = el.files && el.files[0]; if(!f) return; toast('Leyendo el archivo…'); let r; try{ r = await espLoad(f.arrayBuffer || typeof FileReader !== 'undefined' ? await readBytes(f) : await readFile(f)); }catch(e){ r = { ok:false, msg:'El teléfono no dejó leer el archivo ('+(e && e.message || e)+'). Si lo eligió desde Drive, descárguelo primero y elíjalo desde Descargas.' }; } ESPMSG = r; toast(r.msg); render(); },
  impFile: async (el) => { const f = el.files && el.files[0]; if(!f) return; try{ const txt = await readFile(f); let err = restore(txt);
    if(err){ let o = null; try{ o = JSON.parse(String(txt).replace(/^\uFEFF/, '').trim()); }catch(e){} if(findEsp(o, 0)){ const r = await espLoad(txt); ESPMSG = r; err = r.ok ? 'Ese archivo era su banco de simulacros, y quedó cargado: '+r.msg : r.msg; } }
    toast(err || 'Avance restaurado.'); }catch(e){ toast('No se pudo leer el archivo.'); } render(); }
};
function confirmSheet(msg, act){ modal(`<h3>${esc(msg)}</h3><div class="grid2"><button class="btn red" data-act="${act}">Sí</button><button class="btn" data-act="closeM">No</button></div>`); return false; }

document.addEventListener('click', e => {
  const a = e.target.closest('[data-act]'); const g = e.target.closest('[data-go]');
  if(a){ const f = ACT[a.dataset.act]; if(f){ e.preventDefault(); f(a.dataset, e); } return; }
  if(g){ e.preventDefault(); go(g.dataset.go); }
});
document.addEventListener('change', e => { const el = e.target.closest && e.target.closest('[data-chg]'); if(el && CHG[el.dataset.chg]) CHG[el.dataset.chg](el); });
window.addEventListener('online', render); window.addEventListener('offline', render);

/* ---------- arranque ---------- */
async function boot(){
  await Store.open();
  const st = await Store.get('settings'); if(st) S.settings = Object.assign({}, DEF_SETTINGS, st);
  for(const m of Object.keys(MODES)) for(const k of MKEYS){ const v = await Store.get(m+':'+k); if(v !== undefined && v !== null) S.m[m][k] = v; }
  try{ const raw = await Store.get('esp', 'blobs'); if(raw && Array.isArray(raw.preguntas)) ESP = espConvert(raw); }catch(e){}
  try{ const ps = await Store.get(MODE()+':ses'); if(ps && ps.ids && ps.ids.length) PAUSED = ps; }catch(e){}
  try{ if(navigator.storage && navigator.storage.persist) navigator.storage.persist(); }catch(e){}
  rebuildCatalog(); applyTheme(); parseHash(); render();
  if('serviceWorker' in navigator && (location.protocol === 'https:' || location.hostname === 'localhost')){ navigator.serviceWorker.register('sw.js').catch(()=>{}); }
}
window.__OSYC = { ACT, CHG, S, M, espLoad, refsOf, setMode, restore, backup, examPick, get QS(){ return QS; }, get QMAP(){ return QMAP; }, get SES(){ return SES; }, get PAUSED(){ return PAUSED; }, get ESP(){ return ESP; }, get route(){ return route; } };
boot();
})();
