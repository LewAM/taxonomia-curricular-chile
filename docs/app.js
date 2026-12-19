/* Taxonomía Curricular Chile — aplicación de una página (sin dependencias).
   Datos: data/taxonomia.json, generado por scripts/build_site.py desde data/. */
'use strict';
const REPO = 'https://github.com/LewAM/taxonomia-curricular-chile';
const $view = document.getElementById('view');
const GRADES = [1, 2, 3, 4, 5, 6];
const VIEWS = {familias: 'Familias', docentes: 'Docentes', estudiantes: 'Estudiantes'};
let D, byId, preds, succs, subj, oaTopics;

const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;'}[c]));
const store = {
  get(k, d) { try { const v = localStorage.getItem(k); return v === null ? d : JSON.parse(v); } catch (e) { return d; } },
  set(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) { /* sin almacenamiento */ } }
};
const gradeName = g => `${g}° básico`;
const code = k => k.replace(/^(\w\w)(\d\d)\.OA\.(\d\d)$/, '$1$2 OA $3');
const tlink = t => `<a href="#/tema/${esc(t.id)}">${esc(t.n)}</a>`;
const style = s => `style="--c:${subj[s].color}"`;

fetch('data/taxonomia.json').then(r => r.json()).then(data => {
  D = data;
  subj = Object.fromEntries(D.subjects.map(s => [s.c, s]));
  byId = Object.fromEntries(D.topics.map(t => [t.id, t]));
  preds = {}; succs = {}; oaTopics = {};
  D.topics.forEach(t => { preds[t.id] = []; succs[t.id] = []; t.oa.forEach(o => (oaTopics[o] ||= []).push(t)); });
  D.edges.forEach(([t, p, h, r]) => { preds[t].push({id: p, hard: !!h, r}); succs[p].push({id: t, hard: !!h, r}); });
  window.addEventListener('hashchange', route);
  route();
}).catch(() => { $view.innerHTML = '<p>No se pudo cargar el mapa. Revisa tu conexión y recarga la página.</p>'; });

function route() {
  const parts = location.hash.replace(/^#\/?/, '').split('/').map(decodeURIComponent);
  const [r, a, b, c] = parts;
  let title = 'Taxonomía Curricular Chile';
  if (r === 'bloque' && subj[a] && GRADES.includes(+b)) { title = renderBlock(a, +b, VIEWS[c] ? c : store.get('vista', 'docentes')); }
  else if (r === 'tema' && byId[a]) { title = renderTopic(byId[a]); }
  else if (r === 'datos') { title = renderData(); }
  else if (r === 'acerca') { title = renderAbout(); }
  else { title = renderHome(); }
  document.title = title + ' — Taxonomía Curricular Chile';
  const cur = r === 'datos' ? '#/datos' : r === 'acerca' ? '#/acerca' : '#/';
  document.querySelectorAll('.top nav a').forEach(a => { if (a.getAttribute('href') === cur) a.setAttribute('aria-current', 'page'); else a.removeAttribute('aria-current'); });
  window.scrollTo(0, 0);
  if (r) document.getElementById('main').focus({preventScroll: true});
}

/* ---------- inicio: el horario ---------- */
function blockTopics(s, g) { return D.topics.filter(t => t.s === s && t.g === g); }
function blockOas(s, g) { return Object.keys(D.oas).filter(k => D.oas[k].s === s && D.oas[k].g === g); }

function renderHome() {
  const rows = D.subjects.map(s => {
    const cells = GRADES.map(g => {
      const oas = blockOas(s.c, g).length;
      if (!oas) return `<td><span class="vacio" title="En las Bases Curriculares, ${esc(s.name)} es obligatorio desde 5° básico">desde 5°</span></td>`;
      const n = blockTopics(s.c, g).length;
      return `<td><a href="#/bloque/${s.c}/${g}" aria-label="${esc(s.name)}, ${gradeName(g)}: ${n ? n + ' micro-temas' : 'en preparación'}">
        <b>${n || '…'}</b><small>${n ? 'micro-temas' : 'en preparación'}</small></a></td>`;
    }).join('');
    return `<tr ${style(s.c)}><th scope="row">${esc(s.short)}</th>${cells}</tr>`;
  }).join('');
  const nT = D.topics.length, nE = D.edges.length, nO = Object.keys(D.oas).length;
  const covered = new Set(D.topics.flatMap(t => t.oa)).size;
  $view.innerHTML = `
  <div class="col">
    <h1>Lo que se aprende en Chile, de 1° a 6° básico</h1>
    <p class="lede">Cada Objetivo de Aprendizaje oficial, dividido en ideas pequeñas que se pueden enseñar y conectado con lo que hay que saber antes.</p>
  </div>
  <div class="horario-wrap">
    <table class="horario">
      <caption>Elige un ramo y un curso</caption>
      <thead><tr><td></td>${GRADES.map(g => `<th scope="col">${g}°</th>`).join('')}</tr></thead>
      <tbody>${rows}</tbody>
    </table>
  </div>
  <p class="note">${nT.toLocaleString('es-CL')} micro-temas, ${nE.toLocaleString('es-CL')} conexiones, ${covered} de ${nO} objetivos oficiales cubiertos.</p>

  <div class="search">
    <label for="q">Buscar un tema</label>
    <input id="q" type="search" autocomplete="off" placeholder="Por ejemplo: fracciones, fotosíntesis, comprensión lectora">
    <ul class="results" id="res" aria-live="polite"></ul>
  </div>

  <h2>¿Para quién es?</h2>
  <div class="doors">
    ${door('familias', 'Familias', 'Preguntas para hacer en casa y señales de que tu hijo o hija ya domina cada tema.')}
    ${door('docentes', 'Docentes', 'El texto oficial de cada OA, sus micro-temas y lo que conviene revisar antes de la unidad.')}
    ${door('estudiantes', 'Estudiantes', 'Tu camino: marca lo que ya sabes y descubre qué viene después.')}
    <a href="#/datos"><strong>Desarrolladores</strong>Datos abiertos en JSON para apps, tutores e investigación.</a>
  </div>`;
  document.querySelectorAll('[data-vista]').forEach(a => a.addEventListener('click', () => store.set('vista', a.dataset.vista)));
  const q = document.getElementById('q'), res = document.getElementById('res');
  const norm = s => s.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase();
  q.addEventListener('input', () => {
    const v = norm(q.value.trim());
    if (v.length < 3) { res.innerHTML = ''; return; }
    const hits = D.topics.filter(t => norm(t.n + ' ' + t.d).includes(v)).slice(0, 25);
    res.innerHTML = hits.length ? hits.map(t => `<li><a href="#/tema/${esc(t.id)}"><span class="subjtag" ${style(t.s)}>${esc(subj[t.s].short)} ${t.g}°</span> ${esc(t.n)}</a></li>`).join('')
      : '<li class="note">No hay temas con esas palabras. Prueba con otra.</li>';
  });
  return 'Inicio';
}
function door(v, label, text) {
  return `<a href="#/" data-vista="${v}" onclick="document.querySelector('.horario caption').scrollIntoView();document.querySelector('.horario a')?.focus();return false;"><strong>${label}</strong>${text}</a>`;
}

/* ---------- bloque: ramo × curso, en tres vistas ---------- */
function renderBlock(s, g, vista) {
  store.set('vista', vista);
  const S = subj[s], topics = blockTopics(s, g), oas = blockOas(s, g);
  const pick = `
  <div class="pickers noprint">
    <label>Ramo<select id="pS">${D.subjects.map(x => `<option value="${x.c}" ${x.c === s ? 'selected' : ''}>${esc(x.name)}</option>`).join('')}</select></label>
    <label>Curso<select id="pG">${GRADES.map(x => `<option value="${x}" ${x === g ? 'selected' : ''}>${gradeName(x)}</option>`).join('')}</select></label>
  </div>
  <div class="tabs noprint" role="tablist" aria-label="Vista">${Object.entries(VIEWS).map(([k, l]) =>
    `<button role="tab" aria-selected="${k === vista}" data-v="${k}">${l}</button>`).join('')}</div>`;
  let body;
  if (!oas.length) body = `<p class="pending">En las Bases Curriculares, ${esc(S.name)} es obligatorio desde 5° básico, así que no tiene objetivos oficiales para este curso. Elige 5° o 6°.</p>`;
  else if (!topics.length) body = `<div class="pending"><p><strong>Este bloque está en preparación.</strong> Mientras tanto, aquí están los ${oas.length} objetivos oficiales.</p></div>` + oasList(oas, []);
  else body = vista === 'familias' ? viewFamily(s, g, topics) : vista === 'estudiantes' ? viewStudent(s, g, topics) : viewTeacher(s, g, topics, oas);
  $view.innerHTML = `
    <p class="crumbs noprint"><a href="#/">Horario</a></p>
    <h1><span class="subjtag" ${style(s)}>${esc(S.name)}</span>, ${gradeName(g)}</h1>
    <p class="note">${topics.length} micro-temas a partir de ${oas.length} objetivos oficiales.</p>
    ${pick}${body}`;
  const go = (S2, G2, V2) => { location.hash = `#/bloque/${S2}/${G2}/${V2}`; };
  document.getElementById('pS').addEventListener('change', e => {
    const ns = e.target.value; let ng = g; if (!blockOas(ns, ng).length) ng = 5; go(ns, ng, vista);
  });
  document.getElementById('pG').addEventListener('change', e => go(s, +e.target.value, vista));
  document.querySelectorAll('.tabs button').forEach(b => b.addEventListener('click', () => go(s, g, b.dataset.v)));
  bindView();
  return `${S.name} ${gradeName(g)}`;
}

function byEje(list, keyOf) {
  const m = new Map(); list.forEach(x => { const k = keyOf(x); if (!m.has(k)) m.set(k, []); m.get(k).push(x); }); return m;
}
function oasList(oas, topics) {
  return [...byEje(oas, k => D.oas[k].e)].map(([e, ks]) => `<section class="eje"><h2 class="h3">${esc(e)}</h2>${ks.map(k =>
    `<div class="oa"><div class="code">${code(k)}</div><p class="official">${esc(D.oas[k].t)}</p></div>`).join('')}</section>`).join('');
}
function prereqLine(p, t) {
  const P = byId[p.id]; const other = P.g !== t.g || P.s !== t.s;
  const where = other ? ` <span class="prev">(${P.s !== t.s ? esc(subj[P.s].short) + ' ' : ''}${P.g}°)</span>` : '';
  return `<li>${tlink(P)}${where}: ${p.hard ? 'necesario' : 'de apoyo'}. ${esc(p.r)}</li>`;
}

function viewTeacher(s, g, topics, oas) {
  const shown = new Set();
  const html = [...byEje(oas, k => D.oas[k].e)].map(([e, ks]) => `<section class="eje" ${style(s)}><h3>${esc(e)}</h3>${ks.map(k => {
    const ts = (oaTopics[k] || []).filter(t => t.s === s && t.g === g);
    const items = ts.map(t => {
      if (shown.has(t.id)) return `<p class="note">También: ${tlink(t)}</p>`;
      shown.add(t.id);
      const pr = preds[t.id];
      return `<div class="topic"><h4>${tlink(t)}</h4><div class="kind">${t.ty === 'CONCEPTUAL' ? 'Conceptual' : 'Procedimental'}</div>
        <p>${esc(t.d)}</p>${pr.length ? `<details><summary>Revisar antes (${pr.length})</summary><ul class="needs">${pr.map(p => prereqLine(p, t)).join('')}</ul></details>` : '<p class="note">Punto de partida: no requiere temas previos del mapa.</p>'}</div>`;
    }).join('');
    return `<div class="oa"><div class="code">${code(k)}</div><p class="official">${esc(D.oas[k].t)}</p>${items}</div>`;
  }).join('')}</section>`).join('');
  return `<p class="noprint"><button class="btn" onclick="window.print()">Imprimir</button></p>` + html;
}

function viewFamily(s, g, topics) {
  const name = store.get('nombre', '');
  const html = [...byEje(topics, t => t.e)].map(([e, ts]) => `<section class="eje" ${style(s)}><h3>${esc(e)}</h3>${ts.map(t => {
    const hard = preds[t.id].filter(p => p.hard);
    return `<div class="topic"><h4>${tlink(t)}</h4><p>${esc(t.d)}</p>
      <div class="prompt"><strong>Pregunta para hacer en casa:</strong> <span data-q="${esc(t.q)}"></span></div>
      <details><summary>Señales de que lo domina</summary><ul class="signals">${t.ev.map(x => `<li>${esc(x)}</li>`).join('')}</ul></details>
      ${hard.length ? `<p class="note">Si le cuesta, repasen antes: ${hard.map(p => tlink(byId[p.id])).join(', ')}.</p>` : ''}</div>`;
  }).join('')}</section>`).join('');
  return `<div class="col"><p>Estas son las ideas que se trabajan en este curso. Haz las preguntas en una conversación tranquila, no como examen. Si una le cuesta, mira primero lo que necesita antes.</p>
    <div class="namebox"><label for="nm">Nombre de tu hijo o hija</label><input id="nm" value="${esc(name)}" placeholder="Opcional"></div></div>` + html;
}

function viewStudent(s, g, topics) {
  const ids = new Set(topics.map(t => t.id));
  const depth = {}; const dep = id => depth[id] ?? (depth[id] = 1 + Math.max(-1, ...preds[id].filter(p => ids.has(p.id)).map(p => dep(p.id))));
  const ordered = [...topics].sort((a, b) => dep(a.id) - dep(b.id));
  return `<div class="col"><p>Este es tu camino en ${esc(subj[s].name)}. Marca lo que ya sabes. Te mostramos qué te conviene aprender después. Tus marcas se guardan solo en este dispositivo.</p>
    <div class="progress" aria-hidden="true"><div id="bar"></div></div><p class="note" id="prog"></p>
    <ol class="path" id="path">${ordered.map(t => `<li data-id="${esc(t.id)}"><input type="checkbox" id="k-${esc(t.id)}">
      <div><label for="k-${esc(t.id)}">${esc(t.n)}</label> <span class="flag"></span>
      <details><summary>¿Qué es?</summary><p>${esc(t.d)}</p><p><a href="#/tema/${esc(t.id)}">Ver más</a></p></details></div></li>`).join('')}</ol></div>`;
}

function bindView() {
  const nm = document.getElementById('nm');
  const fillQ = () => document.querySelectorAll('[data-q]').forEach(el => {
    const n = (nm && nm.value.trim()) || 'tu hijo o hija'; el.textContent = el.dataset.q.replace(/\{\{name\}\}/g, n);
  });
  if (nm) { nm.addEventListener('input', () => { store.set('nombre', nm.value.trim()); fillQ(); }); fillQ(); }
  const path = document.getElementById('path');
  if (path) {
    const known = store.get('sabe', {});
    const refresh = () => {
      const lis = [...path.children]; let k = 0, nextSet = false;
      lis.forEach(li => {
        const id = li.dataset.id, cb = li.querySelector('input'), isK = !!known[id];
        cb.checked = isK; li.classList.toggle('known', isK); if (isK) k++;
        const ready = !isK && preds[id].filter(p => p.hard && byId[p.id].s === byId[id].s && byId[p.id].g === byId[id].g).every(p => known[p.id]);
        const isNext = ready && !nextSet; if (isNext) nextSet = true;
        li.classList.toggle('next', isNext);
        li.querySelector('.flag').textContent = isK ? '¡Ya lo sabes!' : isNext ? 'Tu siguiente paso' : '';
      });
      document.getElementById('bar').style.width = (100 * k / lis.length) + '%';
      document.getElementById('prog').textContent = `Ya sabes ${k} de ${lis.length}.`;
    };
    path.addEventListener('change', e => { const id = e.target.closest('li').dataset.id; if (e.target.checked) known[id] = 1; else delete known[id]; store.set('sabe', known); refresh(); });
    refresh();
  }
}

/* ---------- ficha de un tema ---------- */
function renderTopic(t) {
  const S = subj[t.s];
  const report = `${REPO}/issues/new?` + new URLSearchParams({
    title: `Error en: ${t.n} (${t.id})`,
    body: `Tema: ${t.n}\nID: ${t.id}\nRamo: ${S.name}, ${gradeName(t.g)}\n\n¿Qué está mal y cómo debería ser?\n\n`
  });
  const pr = preds[t.id], su = succs[t.id];
  $view.innerHTML = `
  <p class="crumbs"><a href="#/">Horario</a> › <a href="#/bloque/${t.s}/${t.g}">${esc(S.short)} ${t.g}°</a></p>
  <article class="sheet">
    <p class="subjtag" ${style(t.s)}>${esc(S.name)}, ${gradeName(t.g)}, ${esc(t.e)}</p>
    <h1>${esc(t.n)}</h1>
    <p class="note">${t.ty === 'CONCEPTUAL' ? 'Conceptual: comprender qué es y por qué' : 'Procedimental: saber hacerlo'}</p>
    <p>${esc(t.d)}</p>
    <h2 class="h3">Objetivo oficial</h2>
    ${t.oa.map(k => `<div class="oa"><div class="code">${code(k)}</div><p class="official">${esc(D.oas[k].t)}</p></div>`).join('')}
    <h2 class="h3">Señales de que lo domina</h2><ul>${t.ev.map(x => `<li>${esc(x)}</li>`).join('')}</ul>
    <div class="prompt"><strong>Pregunta para hacer en casa:</strong> ${esc(t.q.replace(/\{\{name\}\}/g, store.get('nombre', '') || 'tu hijo o hija'))}</div>
    <div class="links2">
      <section><h2 class="h3">Necesita antes</h2>${pr.length ? `<ul class="needs">${pr.map(p => prereqLine(p, t)).join('')}</ul>` : '<p class="note">Es un punto de partida.</p>'}</section>
      <section><h2 class="h3">Abre el camino a</h2>${su.length ? `<ul class="needs">${su.map(x => { const T = byId[x.id]; return `<li>${tlink(T)} <span class="note">(${esc(subj[T.s].short)} ${T.g}°)</span></li>`; }).join('')}</ul>` : '<p class="note">Ningún tema del mapa depende de este por ahora.</p>'}</section>
    </div>
    <p style="margin-top:1.5rem;display:flex;gap:.6rem;flex-wrap:wrap"><a class="btn" href="explorer-3d.html#${esc(t.id)}">Ver en el cono 3D</a>
    <a class="btn primary" href="${report}" target="_blank" rel="noopener">Reportar un error</a></p>
    <p class="note">Para reportar se abre GitHub (necesitas una cuenta gratuita). Cuéntanos qué está mal y cómo debería ser.</p>
  </article>`;
  return t.n;
}

/* ---------- datos abiertos ---------- */
function renderData() {
  const raw = f => `${REPO.replace('github.com', 'raw.githubusercontent.com')}/main/${f}`;
  $view.innerHTML = `<div class="col">
  <h1>Datos abiertos</h1>
  <p class="lede">Todo el mapa en JSON, listo para apps, tutores con IA e investigación.</p>
  <p lang="en"><em>In English:</em> an open learning graph of Chile's national curriculum, grades 1–6. Every official learning objective is broken into micro-topics and linked to its prerequisites. Free to use and build on.</p>
  <h2 class="h3">Archivos</h2>
  <ul>
    <li><a href="${raw('data/curriculum-standards.json')}">curriculum-standards.json</a>: los ${Object.keys(D.oas).length} OA oficiales, texto verbatim.</li>
    <li><a href="${raw('data/topics.json')}">topics.json</a>: ${D.topics.length.toLocaleString('es-CL')} micro-temas con evidencias y pregunta para familias.</li>
    <li><a href="${raw('data/dependencies.json')}">dependencies.json</a>: ${D.edges.length.toLocaleString('es-CL')} conexiones de prerrequisito, con fuerza y razón.</li>
    <li><a href="data/taxonomia.json">taxonomia.json</a>: versión compacta que usa este sitio.</li>
  </ul>
  <h2 class="h3">Formato</h2>
  <p>Sigue el esquema de <a href="https://github.com/withmarbleapp/os-taxonomy">os-taxonomy</a>. Cada micro-tema tiene <code>id</code>, <code>name</code>, <code>description</code>, <code>type</code> (CONCEPTUAL o PROCEDURAL), tres <code>evidence</code>, un <code>assessmentPrompt</code> y los <code>standards</code> (OA) que cubre. Cada conexión dice qué tema depende de cuál (<code>topicId</code> ← <code>prerequisiteId</code>), si es <code>hard</code> (necesaria) o <code>soft</code> (de apoyo) y por qué.</p>
  <h2 class="h3">Cómo se hizo</h2>
  <p>El texto de los OA se extrajo automáticamente del PDF oficial del Mineduc. La división en micro-temas y las conexiones se prepararon con IA siguiendo el método de <a href="${REPO}/blob/main/PIPELINE.md">PIPELINE.md</a>, y se validan con un script que revisa referencias, cobertura y que no haya ciclos. Todavía no tienen revisión docente.</p>
  <h2 class="h3">Licencias</h2>
  <p>Texto de los OA: © Ministerio de Educación de Chile, publicado abiertamente. Micro-temas, conexiones y sitio: datos abiertos de este proyecto; úsalos citando la fuente.</p>
  <p><a class="btn" href="${REPO}">Ver el repositorio en GitHub</a></p></div>`;
  return 'Datos abiertos';
}

function renderAbout() {
  $view.innerHTML = `<div class="col">
  <h1>Acerca de este mapa</h1>
  <p class="lede">Un mapa abierto de lo que se aprende en la educación básica chilena, para que cualquiera pueda ver qué viene antes y qué viene después.</p>
  <p>Toma los Objetivos de Aprendizaje oficiales de 1° a 6° básico y divide cada uno en micro-temas: ideas pequeñas que se pueden enseñar y comprobar. Luego conecta cada micro-tema con lo que hay que saber antes, dentro del mismo curso, entre cursos y entre ramos.</p>
  <h2 class="h3">Inspiración</h2>
  <p>Este proyecto nace de <a href="https://github.com/withmarbleapp/os-taxonomy">os-taxonomy</a>, la taxonomía abierta de <a href="https://withmarble.com">Marble</a>, que mapeó lo que se aprende en primaria y lo publicó en abierto. Mira su mapa en <a href="https://withmarble.com/curriculum">withmarble.com/curriculum</a>. Usamos su formato de datos, no sus datos. ¡Gracias, Marble!</p>
  <h2 class="h3">Estado: borrador</h2>
  <p>Los micro-temas y las conexiones se prepararon con ayuda de IA a partir del texto oficial. Pueden tener errores. Si encuentras uno, entra al tema y usa «Reportar un error». Cada reporte mejora el mapa para todos.</p>
  <h2 class="h3">Fuente oficial</h2>
  <p><a href="https://www.curriculumnacional.cl/recursos/bases-curriculares-1-6-basico">Bases Curriculares 1° a 6° básico</a>, Ministerio de Educación de Chile, Decretos 433 y 439 de 2012. Son las bases vigentes. Si el Consejo Nacional de Educación aprueba una actualización, la agregaremos como una capa nueva.</p></div>`;
  return 'Acerca de';
}
