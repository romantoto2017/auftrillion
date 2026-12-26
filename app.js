import { NIVELES, POR_DIA, SEGUNDOS, SILBATO, ARCHIVO, PROMEDIO, PISOS, hoy, finDelDia, fecha, preguntasDe, buscar, tabla, puesto,
  divisionDe, superaA, reparto } from './logica.js';
import { DIVISIONES } from './data/clubes.js';
import { PREGUNTAS } from './data/preguntas.js';
import { HINCHADA } from './data/hinchada.js';

const $ = (s, r = document) => r.querySelector(s);
const app = $('#app'), quieto = matchMedia('(prefers-reduced-motion:reduce)');
const DIV = Object.fromEntries(DIVISIONES.map((d) => [d.id, d]));

/* ---------- guardado ---------- */
const leer = (k, def) => { try { return JSON.parse(localStorage.getItem('auf:' + k)) ?? def; } catch { return def; } };
const guardar = (k, v) => { try { localStorage.setItem('auf:' + k, JSON.stringify(v)); } catch { /* modo privado: se juega igual */ } };
// partida: { a: [[nivel, indiceRespuesta] | [-1]], fin: ms límite de la consigna abierta, silbato: ya usado }
// Cambiar el prefijo cada vez que se reordene el banco: los índices guardados dejan de servir.
const PARTIDA = 'v2-dia';
const partida = (dia) => leer(PARTIDA + dia, { a: [], fin: 0, silbato: false });
const puntos = (a) => a.reduce((t, [n]) => t + (n < 0 ? 0 : NIVELES[n].pts), 0);

/* ---------- dibujos ---------- */
function icono(n) {
  if (n === 4) return '<img class="ico" src="assets/marichal-dorado.png" alt="">';
  const r = (x, y, w, h, c) => `<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="${c}"/>`;
  const col = `var(--${n < 0 ? 'rojo' : NIVELES[n].id})`;
  let s;
  if (n === 3) { // la lupa del ojeador
    s = r(7, 1, 6, 1, col) + r(5, 2, 2, 2, col) + r(13, 2, 2, 2, col) + r(4, 4, 1, 5, col) + r(15, 4, 1, 5, col) + r(5, 9, 2, 2, col)
      + r(13, 9, 2, 2, col) + r(7, 11, 6, 1, col) + r(15, 11, 2, 2, '#d08a3c') + r(17, 13, 3, 2, '#d08a3c')
      + r(8, 4, 4, 5, '#fff') + r(7, 5, 6, 3, '#fff') + r(9, 5, 2, 2, '#10182c');
  } else {
    s = r(1, 1, 20, 13, '#17233f');
    for (let x = 3; x < 20; x += 3) s += r(x, 2, 1, 11, '#2c3c63');
    for (let y = 4; y < 13; y += 3) s += r(2, y, 18, 1, '#2c3c63');
    s += r(1, 1, 20, 1, col) + r(1, 1, 1, 13, col) + r(20, 1, 1, 13, col) + r(0, 14, 22, 2, '#1f8a4c');
    const [x, y] = [[9, 8], [15, 9], [15, 2]][n] ?? [0, 0];
    if (n < 0) for (let i = 0; i < 6; i++) s += r(8 + i, 4 + i, 1, 1, '#ff6a7d') + r(13 - i, 4 + i, 1, 1, '#ff6a7d');
    else s += r(x + 1, y, 3, 5, '#fff') + r(x, y + 1, 5, 3, '#fff') + r(x + 2, y + 2, 1, 1, '#10182c') + r(x + 1, y + 4, 1, 1, '#10182c') + r(x + 4, y + 1, 1, 1, '#10182c');
    if (n === 1) s += r(12, 7, 2, 1, '#fff') + r(11, 5, 1, 1, '#fff'); // la estela del rebote
  }
  return `<svg class="ico" viewBox="0 0 22 16" shape-rendering="crispEdges" aria-hidden="true">${s}</svg>`;
}
const ESCUDO_VOS = `<svg width="32" height="32" viewBox="0 0 12 12" shape-rendering="crispEdges" aria-hidden="true"><path d="M1 1h10v6h-1v2H9v1H7v1H5v-1H3V9H2V7H1z" fill="#fff"/><path d="M2 2h8v5H9v2H7v1H5V9H3V7H2z" fill="#0b1833"/><path d="M2 2h2v1h1v1h1v1h1v1h1v1h1v1H8v1H7V8H6V7H5V6H4V5H3V4H2z" fill="#fff"/></svg>`;

let tribunaViva;
/** Estadio de noche con la Torre de los Homenajes. Se dibuja chiquito y el CSS lo agranda. */
function fondo() {
  const cv = $('#fondo'), g = cv.getContext('2d'), k = 4, w = cv.width = Math.ceil(innerWidth / k), h = cv.height = Math.ceil(innerHeight / k);
  const f = (x, y, a, b, c) => { g.fillStyle = c; g.fillRect(Math.round(x), Math.round(y), a, b); };
  const tribuna = Math.round(h * .26), cancha = Math.round(h * .74), rnd = Math.random;
  f(0, 0, w, h, '#0a1730'); f(0, 0, w, h * .1, '#081227');
  for (let i = 0; i < w / 5; i++) f(rnd() * w, rnd() * tribuna, 1, 1, '#42557f');
  const t = Math.round(w * (w > 200 ? .84 : .87)); // la Torre
  const t0 = t; f(t, tribuna - 44, 8, 44, '#22375f'); f(t + 3, tribuna - 52, 2, 52, '#2e4775'); f(t - 5, tribuna - 25, 18, 3, '#2e4775'); f(t - 3, tribuna - 30, 14, 2, '#2e4775');
  for (let y = tribuna - 40; y < tribuna; y += 5) f(t + 2, y, 1, 2, '#6b7ea6');
  f(t + 5, tribuna - 57, 7, 5, '#dbe9f7'); f(t + 5, tribuna - 56, 7, 1, '#4b9fd8'); f(t + 5, tribuna - 54, 7, 1, '#4b9fd8'); f(t + 5, tribuna - 57, 2, 2, '#ffb81c');
  f(0, tribuna, w, cancha - tribuna, '#0e1a36');
  // Cada tramo de tribuna tiene los colores de una hinchada. Va en un lienzo aparte, para poder hacer la ola.
  const hinchadas = [['#d8283f', '#2852b8', '#e8edf5'], ['#ffc72c', '#20202a', '#ffc72c'], ['#d8283f', '#2852b8', '#e8edf5'], ['#6f3fa0', '#e8edf5'], ['#6fc3f2', '#e8edf5'], ['#1f8a4c', '#e8edf5'], ['#2c58a8', '#17233f']];
  const tramo = 26, alto = cancha - tribuna - 6, gente = document.createElement('canvas'), gg = gente.getContext('2d');
  gente.width = w; gente.height = alto; gg.globalAlpha = .26;
  for (let y = 1; y < alto; y += 2) for (let x = 0; x < w; x++) {
    if (x % tramo < 2 || rnd() < .45) continue;
    const c = hinchadas[Math.floor(x / tramo) % hinchadas.length]; gg.fillStyle = c[Math.floor(rnd() * c.length)]; gg.fillRect(x, y, 1, 1);
  }
  tribunaViva = (t) => {
    f(0, tribuna - 3, w, 3, '#0a1730'); f(t0, tribuna - 3, 8, 3, '#22375f'); f(0, tribuna, w, alto + 1, '#0e1a36');
    const ola = (t / 28) % (w * 2.2) - 20;
    for (let x = 0; x < w; x += 2) {
      const d = Math.abs(x - ola), salta = d < 14 ? 3 - Math.floor(d / 5) : Math.sin(x * 1.7 + t / 170) > .72 ? 1 : 0;
      g.drawImage(gente, x, 0, 2, alto, x, tribuna + 1 - salta, 2, alto);
    }
    if (rnd() < .5) f(rnd() * w, tribuna + 2 + rnd() * (alto - 4), 1, 1, '#fff'); // flash de una cámara
  };
  tribunaViva(0);
  for (let x = 0; x < w; x += 24) f(x, cancha - 4, 24, 4, (x / 24) % 2 ? '#dbe9f7' : '#4b9fd8'); // carteles celestes
  g.globalAlpha = .55; f(0, cancha - 4, w, 4, '#0a1730'); g.globalAlpha = 1;
  for (let y = cancha, i = 0; y < h; y += 9, i++) f(0, y, w, 9, i % 2 ? '#0e3b30' : '#0c332b');
  f(0, cancha, w, 1, '#8fb3a5');
}

/* ---------- sonido ---------- */
let audio, suena = leer('sonido', true), cancion, subeBaja;
const clips = {};
/** El navegador solo deja sonar después de un toque: recién ahí se crea el audio. */
function abrirAudio() {
  if (!suena) return;
  try { audio ??= new AudioContext(); if (audio.state === 'suspended') audio.resume(); } catch { /* sin audio */ }
}
function nota(...hz) {
  if (!suena || !audio) return;
  hz.forEach((f, i) => {
    const o = audio.createOscillator(), g = audio.createGain(), t = audio.currentTime + i * .09;
    o.type = 'square'; o.frequency.value = f; g.gain.setValueAtTime(.04, t); g.gain.exponentialRampToValueAtTime(.0001, t + .13);
    o.connect(g).connect(audio.destination); o.start(t); o.stop(t + .14);
  });
}
const clip = (n) => clips[n] ??= fetch(`assets/audio/${n}.mp3`).then((r) => r.arrayBuffer()).then((b) => audio.decodeAudioData(b)).catch(() => { delete clips[n]; });
async function tocar(n, vol = .5, salida) {
  if (!suena || !audio) return;
  const b = await clip(n);
  if (!b || !suena) return;
  const s = audio.createBufferSource(), g = audio.createGain();
  s.buffer = b; g.gain.value = vol; s.connect(g).connect(salida ?? audio.destination); s.start();
  return s;
}
/** La hinchada canta todo el partido: bajito mientras pensás, más fuerte en la tabla. */
const volumen = (v) => { volumen.v = v; subeBaja?.gain.setTargetAtTime(v, audio.currentTime, .4); };
volumen.v = .3;
async function hinchada() {
  if (cancion || !suena || !audio) return;
  cancion = true; // reservado mientras baja el mp3
  if (!subeBaja) { subeBaja = audio.createGain(); subeBaja.gain.value = volumen.v; subeBaja.connect(audio.destination); }
  const otras = HINCHADA.filter((c) => c.archivo !== hinchada.ultima);
  let k = Math.random() * otras.reduce((t, c) => t + c.peso, 0);
  const c = otras.find((x) => (k -= x.peso) < 0) ?? otras[0];
  hinchada.ultima = c.archivo;
  cancion = await tocar(c.archivo, 1, subeBaja);
  if (cancion) cancion.onended = () => { cancion = null; setTimeout(hinchada, 1500); };
}
const callar = () => { if (cancion?.stop) { cancion.onended = null; cancion.stop(); } cancion = null; };
for (const e of ['pointerup', 'keydown']) addEventListener(e, () => { abrirAudio(); hinchada(); });
document.addEventListener('visibilitychange', () => { if (document.hidden) audio?.suspend(); else if (suena) audio?.resume(); });
const btnSonido = $('#sonido');
const pintarSonido = () => { btnSonido.textContent = 'Sonido: ' + (suena ? 'sí' : 'no'); btnSonido.setAttribute('aria-pressed', suena); };
btnSonido.onclick = () => { suena = !suena; guardar('sonido', suena); pintarSonido(); if (suena) { abrirAudio(); hinchada(); nota(660); } else callar(); };

/* ---------- Marichal suelto por la pantalla ---------- */
const mascota = $('#mascota');
const pintarMascota = () => {
  const oro = leer('dorado', -1) === hoy();
  document.body.classList.toggle('dorado', oro);
  $('img', mascota).src = `assets/cabra${oro ? '-dorado' : ''}.png`;
};
const ANCHO = 108;
let cabraX = innerWidth * .6, embiste = null;
const mirar = (d) => { $('img', mascota).style.scale = d < 0 ? '-1 1' : '1 1'; };
function pasear() {
  let meta = cabraX, antes = 0, pausa = 0;
  const paso = (t) => {
    const dt = Math.min(50, t - antes); antes = t;
    if (t > pausa && !embiste) {
      const d = meta - cabraX;
      if (Math.abs(d) < 3) { meta = Math.random() * Math.max(0, innerWidth - ANCHO); pausa = t + Math.random() * 1600; }
      else { cabraX += Math.sign(d) * dt * .055; mirar(d); }
    }
    cabraX = Math.max(0, Math.min(cabraX, innerWidth - ANCHO));
    mascota.style.transform = `translateX(${cabraX}px)`;
    if (!quieto.matches) requestAnimationFrame(paso);
  };
  requestAnimationFrame(paso);
}
/** La cabra corre hasta abajo del cartel, toma impulso y le pega el cabezazo. `alPegar` corre justo en el golpe. */
function cabezazo(cartel, alPegar) {
  embiste?.cancel();
  const f = cartel.getBoundingClientRect(), piso = innerHeight - 10 - 96, x = Math.max(0, Math.min(f.left + f.width / 2 - 75, innerWidth - ANCHO));
  const golpe = f.bottom - piso - 8, en = (y, giro) => `translate(${x}px,${y}px) rotate(${giro}deg)`;
  mirar(x - cabraX || 1); tocar('cabezazo', .5);
  const lado = x < cabraX ? -1 : 1, pega = 620, total = 1050;
  const anim = embiste = mascota.animate([
    { transform: `translateX(${cabraX}px)`, easing: 'cubic-bezier(.77,0,.175,1)' },
    { transform: en(golpe + 70, 0), offset: 330 / total, easing: 'ease-out' },
    { transform: en(golpe + 92, 14 * lado), offset: 500 / total, easing: 'cubic-bezier(.5,0,1,.6)' },
    { transform: en(golpe, -16 * lado), offset: pega / total, easing: 'ease-out' },
    { transform: en(golpe + 26, -4 * lado), offset: 730 / total, easing: 'cubic-bezier(.5,0,.8,.6)' },
    { transform: `translateX(${x}px)` }], total);
  cabraX = x;
  anim.onfinish = anim.oncancel = () => { if (embiste === anim) embiste = null; };
  setTimeout(() => {
    if (cartel.isConnected) alPegar();
  }, pega);
}

/* ---------- movimiento ---------- */
const SALE = 'cubic-bezier(.23,1,.32,1)', PASA = 'cubic-bezier(.77,0,.175,1)', REBOTA = 'cubic-bezier(.34,1.56,.64,1)';
const espera = (ms) => new Promise((r) => setTimeout(r, ms));
/** Cuadraditos que saltan desde un punto y caen. */
function chispas(x, y, n, colores, fuerza = 1) {
  if (quieto.matches) return;
  const caja = $('#chispas');
  for (let i = 0; i < n; i++) {
    const c = document.createElement('i'), a = Math.random() * Math.PI * 2, v = (40 + Math.random() * 90) * fuerza, dx = Math.cos(a) * v * 1.5, dy = Math.sin(a) * v - 40, l = 4 + Math.floor(Math.random() * 3) * 3;
    c.style.cssText = `left:${x}px;top:${y}px;width:${l}px;height:${l}px;background:${colores[i % colores.length]}`;
    caja.append(c);
    c.animate([{ transform: 'none', easing: 'ease-out' }, { transform: `translate(${dx * .7}px,${dy}px) rotate(180deg)`, offset: .4, easing: 'cubic-bezier(.5,0,.8,.6)' },
      { transform: `translate(${dx}px,${dy + 190 * fuerza}px) rotate(420deg)`, opacity: 0 }], 650 + Math.random() * 500).onfinish = () => c.remove();
  }
}
/** Un número que corre de a hasta b. */
function contarHasta(el, a, b, ms, poner = (v) => v) {
  if (quieto.matches || a === b) { el.textContent = poner(b); return; }
  let t0;
  const paso = (t) => {
    if (!el.isConnected) return;
    t0 ??= t; const k = Math.min(1, (t - t0) / ms); el.textContent = poner(Math.round(a + (b - a) * (1 - (1 - k) ** 3)));
    if (k < 1) requestAnimationFrame(paso);
  };
  requestAnimationFrame(paso);
}
const rayos = (n) => { $('#rayos').className = n >= 2 ? `ver t${n}` : ''; };
/** Cada palabra entra un toque después que la anterior. */
const palabras = (q) => { let i = 0; return q.split(/(\*.+?\*)/).map((t) => { const h = t.replace(/\*/g, '').replace(/\S+/g, (w) => `<span style="--d:${Math.round(260 * (1 - .93 ** i++))}ms">${w}</span>`); return t[0] === '*' ? `<em>${h}</em>` : h; }).join(''); };

/* ---------- pantallas ---------- */
let tick, diaVisto = hoy(), escena = 0;
/** clase: cómo entra la pantalla (ver style.css). `escena` cambia para que lo que quedó animándose sepa que ya no va. */
const mostrar = (html, clase = '') => {
  clearInterval(tick); escena++; app.className = clase; app.innerHTML = html; $('#inicio').hidden = clase === 'portada'; rayos(0); scrollTo(0, 0);
};
const lindo = (dia) => new Date(dia * 864e5).toLocaleDateString('es-UY', { weekday: 'short', day: 'numeric', month: 'short', timeZone: 'UTC' });

function inicio() {
  const d = hoy(), p = partida(d), termino = p.a.length === POR_DIA, empezo = p.a.length || p.fin;
  mostrar(`<h1 aria-label="Auftrillion">${[...'Auftrillion'].map((l, i) => `<span aria-hidden="true" style="--d:${i * 38 - i * i}ms">${l}</span>`).join('')}</h1><p class="sub">De la D a la Libertadores</p>
    <p>Siete consignas de fútbol uruguayo, ${SEGUNDOS} segundos cada una. Toda respuesta correcta suma, y cuanto más rara, más subís en la tabla.</p>
    <button class="btn" id="arranca">${termino ? 'Ver mi resultado' : empezo ? 'Seguí el partido' : 'Arrancá'}</button>
    <div class="dato"><span>Fecha del ${fecha(d).split('-').reverse().join('/')}</span><span>${termino ? puntos(p.a) + ' pts' : 'Arrancás en la D'}</span></div>
    <button class="btn sec" id="archivo">Jugá un día anterior</button>
    <section class="panel"><h2>Cómo suman las respuestas</h2><ul class="niveles">${NIVELES.map((n, i) => `<li>${icono(i)}<span>${n.nombre}</span><b class="t${i}">${n.pts}</b></li>`).join('')}</ul></section>
    <section class="panel"><h2>Cómo se juega</h2><p>Cada día hay siete consignas, las mismas para todos.</p><ul>
      <li>Podés probar todas las veces que quieras hasta que se acabe el tiempo.</li>
      <li>Vale el apellido solo. Si hay dos iguales, te pedimos el nombre.</li>
      <li>En cada consigna hay un único Marichal, que vale 100.</li>
      <li>Una vez por partido, el silbato te da ${SILBATO} segundos más.</li>
      <li>Si sacás un Marichal, queda dorado por el resto del día.</li></ul></section>`, 'portada');
  volumen(.35);
  $('#arranca').onclick = () => jugar(d);
  $('#archivo').onclick = archivo;
}

function archivo() {
  const d = hoy();
  mostrar(`<h1>Fechas pasadas</h1><p class="sub">Los últimos ${ARCHIVO} días</p><div class="dias">${Array.from({ length: ARCHIVO }, (_, i) => d - 1 - i).map((x, i) => {
    const p = partida(x); return `<button data-d="${x}" style="--d:${Math.round(320 * (1 - .9 ** i))}ms">${lindo(x)}<small>${p.a.length === POR_DIA ? puntos(p.a) + ' pts' : p.a.length || p.fin ? 'Sin terminar' : 'Jugar'}</small></button>`;
  }).join('')}</div>`, 'fechas');
  app.querySelectorAll('[data-d]').forEach((b) => { b.onclick = () => jugar(+b.dataset.d); });
}

const pasos = (a, act) => `<div class="pasos" role="img" aria-label="Consigna ${Math.min(act + 1, POR_DIA)} de ${POR_DIA}">${Array.from({ length: POR_DIA }, (_, i) =>
  `<i class="${i < a.length ? (a[i][0] < 0 ? 'mal' : 'ya t' + a[i][0]) : i === act ? 'act' : ''}"></i>`).join('')}</div>`;
const consigna = (q) => q.replace(/\*(.+?)\*/g, '<em>$1</em>');

function jugar(dia) {
  const p = partida(dia);
  if (p.a.length >= POR_DIA) return final(dia);
  const q = preguntasDe(dia, PREGUNTAS)[p.a.length];
  if (!p.fin) { p.fin = Date.now() + SEGUNDOS * 1000; guardar(PARTIDA + dia, p); } // recargar no devuelve tiempo
  mostrar(`<div class="arriba">${pasos(p.a, p.a.length)}<div id="reloj" role="timer"></div></div>
    <div class="tiempo" aria-hidden="true"><i></i></div>
    <h2 class="consigna">${palabras(q.q)}</h2>
    <form class="patear"><input id="resp" aria-label="Tu respuesta" placeholder="Tu respuesta" autocomplete="off" autocorrect="off" spellcheck="false" enterkeyhint="go" maxlength="60"><button>Patear</button></form>
    <p id="aviso" role="alert"></p><div id="elegir"></div>
    ${p.silbato ? '' : `<button class="chico" id="silbato">Silbato: +${SILBATO} s</button>`}`, 'consignas');
  volumen(.14);
  const input = $('#resp'), aviso = $('#aviso'), reloj = $('#reloj');
  input.focus();
  const total = (SEGUNDOS + SILBATO) * 1000, barra = $('.tiempo i');
  const correr = () => { const q = p.fin - Date.now(); barra.getAnimations().forEach((x) => x.cancel()); barra.animate([{ transform: `scaleX(${q / (p.silbato ? total : SEGUNDOS * 1000)})` }, { transform: 'scaleX(0)' }], { duration: Math.max(1, q), fill: 'forwards' }); };
  correr();
  const cerrar = (r) => { clearInterval(tick); p.a.push(r); p.fin = 0; guardar(PARTIDA + dia, p); resultado(dia, p); };
  let ultimo;
  const contar = () => {
    const s = Math.ceil((p.fin - Date.now()) / 1000);
    if (s <= 0) return cerrar([-1]);
    if (s !== ultimo) { ultimo = s; reloj.textContent = s; reloj.classList.toggle('apuro', s <= 5); if (s <= 5) { nota(330); if (!quieto.matches) reloj.animate([{ transform: 'scale(1.35)' }, { transform: 'none' }], { duration: 300, easing: SALE }); } }
  };
  tick = setInterval(contar, 200); contar();
  $('form', app).onsubmit = (e) => {
    e.preventDefault();
    if (!input.value.trim() || Date.now() >= p.fin) return;
    const r = buscar(input.value, q.r), patear = (i) => { if (Date.now() < p.fin) { input.value = q.r[i][0]; cerrar([q.r[i][1], i]); } };
    if (r?.i >= 0) return patear(r.i);
    aviso.textContent = r ? '' : 'Afuera. Esa no está en la lista, probá otra.';
    opciones($('#elegir'), r, q, input.value.trim(), patear);
    if (!r) { nota(160, 120); input.classList.remove('mal-tiro'); void input.offsetWidth; input.classList.add('mal-tiro'); }
    if (!r || !matchMedia('(pointer: coarse)').matches) input.select(); // select() volvería a abrir el teclado
  };
  input.oninput = () => { aviso.textContent = ''; $('#elegir').innerHTML = ''; };
  const sil = $('#silbato');
  if (sil) sil.onclick = () => { if (Date.now() >= p.fin) return; p.silbato = true; p.fin += SILBATO * 1000; guardar(PARTIDA + dia, p); nota(1400, 1400, 1700); sil.remove(); contar(); correr(); input.focus();
    const c = reloj.getBoundingClientRect(); chispas(c.left + c.width / 2, c.top + 26, 14, ['#ffb81c', '#fff'], .7);
    if (!quieto.matches) reloj.animate([{ transform: 'scale(1.5)' }, { transform: 'none' }], { duration: 420, easing: REBOTA }); };
}

/** Panel para elegir entre homónimos o corregir un nombre mal escrito. `usar(i)` recibe la respuesta elegida. */
function opciones(caja, r, q, escrito, usar) {
  const ids = r?.varios || r?.quizas || [];
  caja.innerHTML = ids.length ? `<div class="opciones" role="group" aria-label="${r.varios ? '¿Cuál de estos?' : '¿No querrás decir?'}"><h3>${r.varios ? '¿Cuál de estos?' : '¿No querrás decir…?'}</h3>
    ${ids.map((i) => `<button type="button" data-i="${i}">${q.r[i][0]}</button>`).join('')}${r.quizas ? '<p>Pusiste <s></s></p>' : ''}</div>` : '';
  if (r?.quizas) $('s', caja).textContent = escrito; // textContent: lo que escribe el jugador nunca va como HTML
  caja.querySelectorAll('button').forEach((b) => { b.onclick = () => usar(+b.dataset.i); });
  if (!ids.length) return;
  if (matchMedia('(pointer: coarse)').matches) document.activeElement?.blur(); // cierra el teclado, que si no tapa el panel
  caja.firstElementChild.scrollIntoView({ block: 'nearest' });
}

const yo = (pts, pos, cl = 'fila yo') => `<div class="${cl}"><span>${pos}</span>${ESCUDO_VOS}<b>Yo</b><span>${pts}</span></div>`;
function filas(dia, pts, conPromedio) {
  const tab = tabla(dia, DIVISIONES), mio = puesto(pts, tab);
  return DIVISIONES.map((dv) => {
    const f = tab.filter((c) => c.div === dv.id).map((c) => ({ pts: c.pts, html: (n) => `<div class="fila"><span>${n}</span><img src="assets/escudos/${c.id}.png" alt=""><b>${c.nombre}</b><span>${c.pts}</span></div>` }));
    if (dv.id === mio.div) f.splice(mio.puesto - 1, 0, { pts, html: (n) => yo(pts, n) });
    if (conPromedio && dv.id === divisionDe(PROMEDIO)) {
      let i = f.findIndex((x) => x.pts < PROMEDIO); if (i < 0) i = f.length;
      f.splice(i, 0, { prom: true, html: () => `<div class="fila prom"><span></span><b>Jugador promedio (estimado)</b><span>${PROMEDIO}</span></div>` });
    }
    let n = 0;
    return `<div class="div"><img src="assets/divisiones/${dv.id}.png" alt="">${dv.nombre}</div>` + f.map((x) => x.html(x.prom ? 0 : ++n)).join('');
  }).join('');
}
const centrar = (cuerpo) => { const y = $('.yo', cuerpo); return Math.max(0, Math.min(y.offsetTop - (cuerpo.clientHeight - 48) / 2, cuerpo.scrollHeight - cuerpo.clientHeight)); };

const COLOR = ['#c3cad6', '#3ddc6f', '#ffe14a', '#b57bff', '#ffb81c'];
async function resultado(dia, p) {
  const [n, idx] = p.a.at(-1), q = preguntasDe(dia, PREGUNTAS)[p.a.length - 1], pts = puntos(p.a), previos = puntos(p.a.slice(0, -1));
  const tab = tabla(dia, DIVISIONES), ahora = puesto(pts, tab), antes = puesto(previos, tab), ultima = p.a.length === POR_DIA;
  const subio = ahora.div !== antes.div, gana = n < 0 ? 0 : NIVELES[n].pts;
  if (n === 4) { guardar('dorado', hoy()); pintarMascota(); }
  mostrar(`<div class="arriba" style="margin-bottom:16px">${pasos(p.a, p.a.length)}</div>
    <div class="marco"><div class="tabla"><div class="cuerpo" tabindex="0" aria-label="Tabla de posiciones">${filas(dia, previos)}</div></div></div>
    <div class="carta t${n} ${n === 4 ? 'gol' : ''}" role="status">${icono(n)}<div><h3>${n < 0 ? 'Se terminó el tiempo' : NIVELES[n].nombre}</h3>${n < 0 ? 'Esta no suma.' : q.r[idx][0]}${n === 4 && q.nota ? `<br><small>${q.nota}</small>` : ''}</div><b>+${gana}</b></div>
    <div class="estado"><b>${p.a.length} de ${POR_DIA}</b><span><span id="van">${previos}</span> pts</span><span>${ahora.puesto}° en ${DIV[ahora.div].corto}</span></div>
    <button class="btn" id="sigue">${ultima ? 'Final del partido' : 'Siguiente consigna'}</button>`, 'tablero');
  $('#sigue').onclick = () => (ultima ? final(dia) : jugar(dia));
  $('#sigue').focus({ preventScroll: true });
  volumen(.3);
  const mia = escena, sigo = () => escena === mia;
  const cuerpo = $('.cuerpo'), desde = centrar(cuerpo), abajo = $('.yo', cuerpo).offsetTop - desde;
  cuerpo.innerHTML = filas(dia, pts);
  const hasta = centrar(cuerpo), arriba = $('.yo', cuerpo).offsetTop - hasta;
  const asc = () => subio && festejo(ahora.div);
  if (n < 0) tocar('uh', .5);
  if (quieto.matches || !gana) {
    cuerpo.scrollTop = hasta; $('#van').textContent = pts;
    if (n === 4) await telon(q.r[idx][0]);
    if (sigo()) asc();
    return;
  }
  // Tu fila queda quieta y la tabla baja por detrás. Contra los bordes la tabla no se mueve: ahí sube la fila (`falta`).
  const real = $('.yo', cuerpo); real.style.visibility = 'hidden';
  $('.tabla').insertAdjacentHTML('beforeend', yo(previos, antes.puesto, 'fila flota'));
  const flota = $('.flota'), marco = $('.marco'), falta = abajo - arriba; flota.style.top = arriba + 'px'; flota.style.translate = `0 ${falta}px`;
  cuerpo.scrollTop = desde;
  if (n === 4) { await telon(q.r[idx][0]); if (!sigo()) return; }
  // El cartel del nivel aparece abajo de tu fila, lo empujan y él te empuja a vos.
  marco.insertAdjacentHTML('beforeend', `<div class="cartel t${n}" style="top:${arriba + 60}px" aria-hidden="true">${icono(n)}<span>${NIVELES[n].nombre}</span><b>+${gana}</b></div>`);
  const cartel = $('.cartel'); cartel.style.translate = flota.style.translate;
  cartel.animate([{ transform: 'translateY(90px) scale(.9)', opacity: 0 }, { transform: 'none', opacity: 1 }], { duration: 300, easing: REBOTA });
  nota(...[[392], [392, 494], [392, 494, 587], [392, 494, 587, 784], [523, 659, 784, 1047]][n]);
  const largo = Math.min(1700, 600 + Math.abs(desde - hasta) * .8);
  const empujar = () => {
    if (!sigo()) return;
    const c = cartel.getBoundingClientRect(), x = c.left + c.width / 2;
    nota(110, 82); if (n >= 3) tocar('gol', n === 4 ? .8 : .45);
    chispas(x, c.top, [8, 14, 22, 32, 50][n], n === 4 ? ['#ffb81c', '#d8283f', '#fff3c4'] : [COLOR[n], '#fff'], .6 + n * .15);
    rayos(n);
    if (n >= 1) $('.tabla').insertAdjacentHTML('beforeend', `<i class="barrido t${n}"></i>`);
    if (n >= 3) marco.animate([{ transform: 'none' }, { transform: 'translate(-6px,4px)' }, { transform: 'translate(5px,-3px)' }, { transform: 'translate(-3px,2px)' }, { transform: 'none' }], 260);
    // golpe, queda apretado contra la fila mientras sube la tabla, y al final se suelta
    cartel.classList.add('empuja');
    cartel.animate([{ transform: 'none' }, { transform: 'translateY(-14px)' }], { duration: 110, easing: SALE, fill: 'forwards' });
    flota.animate([{ transform: 'none' }, { transform: `translateY(${-14 - n * 3}px) scale(1.02)`, offset: .3 }, { transform: 'none' }], { duration: 420, easing: SALE });
    contarHasta(flota.lastElementChild, previos, pts, largo); contarHasta($('#van'), previos, pts, largo);
    let t0, humo = 0;
    const mover = (t) => {
      if (!sigo()) return;
      t0 ??= t;
      const k = Math.min(1, (t - t0) / largo), e = 1 - (1 - k) ** 4;
      cuerpo.scrollTop = desde + (hasta - desde) * e;
      cartel.style.translate = flota.style.translate = `0 ${falta * (1 - e)}px`;
      if (k > .5) flota.firstElementChild.textContent = ahora.puesto;
      if (k < .55 && t - humo > 90 - n * 12) { humo = t; const b = cartel.getBoundingClientRect(); chispas(b.left + Math.random() * b.width, b.bottom, 1 + (n > 2), [COLOR[n]], .35); }
      if (k < 1) return requestAnimationFrame(mover);
      flota.remove(); real.style.visibility = '';
      cartel.animate([{ transform: 'translateY(-14px)', opacity: 1 }, { transform: 'translateY(46px)', opacity: 0 }], { duration: 240, easing: SALE, fill: 'forwards' }).onfinish = () => cartel.remove();
      $('.carta').animate([{ transform: 'none' }, { transform: 'scale(1.04)', offset: .35 }, { transform: 'none' }], { duration: 320, easing: SALE });
      asc();
    };
    requestAnimationFrame(mover);
  };
  await espera(140);
  if (!sigo()) return;
  if (subio || ahora.puesto < antes.puesto) return cabezazo(cartel, empujar);
  cartel.animate([{ transform: 'none' }, { transform: 'translateY(26px)', easing: 'cubic-bezier(.5,0,1,.6)' }, { transform: 'none' }], { duration: 420, delay: 160 }).onfinish = empujar;
}

/** Tapa la pantalla con `html` hasta que se toque o pasen `ms`. Se resuelve al cerrarse. */
const tapa = $('#festejo');
let cerrarTapa = () => {};
function tapar(html, clase, ms) {
  cerrarTapa();
  return new Promise((listo) => {
    tapa.innerHTML = html; tapa.className = 'ver ' + clase;
    const fin = setTimeout(() => cerrarTapa(), ms);
    cerrarTapa = () => {
      cerrarTapa = () => {}; clearTimeout(fin);
      const a = tapa.animate([{ opacity: 1 }, { opacity: 0 }], 180);
      a.onfinish = () => { if (tapa.className === 'ver ' + clase) { tapa.className = ''; tapa.innerHTML = ''; } };
      listo();
    };
  });
}
tapa.onclick = () => cerrarTapa();
addEventListener('keydown', (e) => { if (tapa.className && !e.repeat) { e.preventDefault(); cerrarTapa(); } });
const papelitos = (cols, n = 36) => Array.from({ length: n }, (_, i) => `<i class="papel" style="left:${Math.random() * 100}%;background:${cols[i % cols.length]};animation-delay:${Math.random() * .9}s"></i>`).join('');

function festejo(div) {
  tocar('gol', .35);
  return tapar(`<div class="luz"></div><img src="assets/divisiones/${div}.png" alt="" class="placa"><strong>¡Ascenso!</strong><span>Subiste a ${DIV[div].corto}</span>${papelitos(['#ffb81c', '#6fc3f2', '#fff', '#d8283f'])}`, 'ascenso', 2100);
}
/** El Marichal: se cierra el telón, se abre, sale la cara y se cuentan los 100. */
function telon(quien) {
  const fin = tapar(`<div class="luz"></div><img src="assets/marichal-dorado.png" alt=""><strong>Marichal</strong><span>${quien}</span><b id="cien">+0</b>
    <div class="tela izq"></div><div class="tela der"></div><div class="cenefa"></div>`, 'telon', quieto.matches ? 1800 : 4300);
  const cien = $('#cien');
  if (quieto.matches) { cien.textContent = '+100'; return fin; }
  nota(98); setTimeout(() => { if (cien.isConnected) tocar('telon', .6); }, 640);
  setTimeout(() => {
    if (!cien.isConnected) return;
    nota(523, 659, 784, 1047); contarHasta(cien, 0, 100, 800, (v) => '+' + v);
  }, 1750);
  setTimeout(() => {
    if (!cien.isConnected) return;
    const c = cien.getBoundingClientRect(); tocar('gol', .7);
    cien.animate([{ transform: 'none' }, { transform: 'scale(1.35)', offset: .3 }, { transform: 'none' }], { duration: 420, easing: SALE });
    chispas(c.left + c.width / 2, c.top + c.height / 2, 60, ['#ffb81c', '#d8283f', '#fff3c4', '#ffd95e'], 1.7);
  }, 2580);
  return fin;
}

function final(dia) {
  const p = partida(dia), pts = puntos(p.a), tab = tabla(dia, DIVISIONES), m = puesto(pts, tab), qs = preguntasDe(dia, PREGUNTAS);
  const campeon = pts === 700, rep = reparto(), max = Math.max(...Object.values(rep));
  const texto = () => `Auftrillion ${fecha(dia).split('-').reverse().join('/')}\n${pts} pts, ${m.puesto}° en ${DIV[m.div].corto}\n${p.a.map(([n]) => (n < 0 ? '❌' : NIVELES[n].emoji)).join('')}\n${location.href.split(/[?#]/)[0]}`;
  mostrar(`<h1>${campeon ? '¡Campeón de América!' : 'Final del partido'}</h1><div class="puntazo" aria-label="${pts} puntos"><span id="total">0</span> pts</div>
    <p>Terminaste <b>${m.puesto}° en ${DIV[m.div].corto}</b>, por encima del ${superaA(pts)}% de los jugadores según nuestra estimación.</p>
    <div class="tabla"><div class="cuerpo" tabindex="0" aria-label="Tabla final">${filas(dia, pts, true)}</div></div>
    <section class="panel"><h2>¿Dónde termina la gente?</h2><div class="reparto">${DIVISIONES.map((d) => `<div class="${d.id === m.div ? 'aca' : ''}"><span>${d.id === 'lib' ? 'Libertadores' : d.corto.replace('la ', 'La ')}</span><i style="width:${rep[d.id] / max * 100}%"></i><span>${rep[d.id] < 1 ? '<1' : Math.round(rep[d.id])}%</span></div>`).join('')}</div>
      <p class="nota">Promedio: ${PROMEDIO} pts. Son números estimados, no de partidas reales.</p></section>
    <section class="panel"><h2>Las siete consignas</h2>${qs.map((q, i) => repaso(q, p.a[i], i)).join('')}</section>
    <button class="btn" id="copiar" style="margin-top:26px">Copiar resultado</button>
    <button class="btn sec" id="archivo" style="margin-top:18px">Jugá un día anterior</button>
    <div class="cuenta"><h2>Próximo partido en</h2><b id="falta"></b></div>`, 'cierre');
  volumen(.35); contarHasta($('#total'), 0, pts, 1100);
  const cuerpo = $('.cuerpo'), hasta = centrar(cuerpo), mia = escena;
  if (quieto.matches) cuerpo.scrollTop = hasta;
  else { // recorre la tabla desde la D hasta tu puesto
    const abajo = cuerpo.scrollHeight - cuerpo.clientHeight; let t0; cuerpo.scrollTop = abajo;
    const subir = (t) => {
      if (escena !== mia) return;
      t0 ??= t; const k = Math.min(1, (t - t0) / 1300); cuerpo.scrollTop = abajo + (hasta - abajo) * (1 - (1 - k) ** 4);
      if (k < 1) return requestAnimationFrame(subir);
      if (pts >= PISOS.a) { const c = $('.yo', cuerpo).getBoundingClientRect(); chispas(c.left + c.width / 2, c.top, 40, ['#ffb81c', '#fff', '#6fc3f2'], 1.2); }
    };
    requestAnimationFrame(subir);
    const ver = new IntersectionObserver((es) => es.forEach((e) => { if (e.isIntersecting) { e.target.classList.add('visto'); ver.unobserve(e.target); } }), { threshold: .25 });
    app.querySelectorAll('.panel').forEach((x) => { x.classList.add('espera'); ver.observe(x); });
  }
  $('#archivo').onclick = archivo;
  $('#copiar').onclick = async (e) => {
    try { await navigator.clipboard.writeText(texto()); e.target.textContent = '¡Copiado!'; }
    catch { e.target.outerHTML = '<textarea class="otra" rows="5" readonly aria-label="Tu resultado para copiar"></textarea>'; const t = $('textarea'); t.value = texto(); t.select(); }
  };
  app.querySelectorAll('.otra').forEach((inp) => {
    inp.oninput = () => {
      const q = qs[inp.dataset.i], t = inp.value.trim(), r = t.length > 2 ? buscar(t, q.r) : null, v = inp.nextElementSibling, n = r?.i >= 0 ? q.r[r.i][1] : -1;
      v.className = 'veredicto' + (n >= 0 ? ' t' + n : '');
      v.textContent = t.length < 3 ? '' : !r ? 'No está en la lista.' : n >= 0 ? `${q.r[r.i][0]}: ${NIVELES[n].nombre}, ${NIVELES[n].pts} pts` : '';
      if (r && n < 0) opciones(v, r, q, t, (i) => { inp.value = q.r[i][0]; inp.oninput(); inp.focus(); });
    };
  });
  const reloj = () => { const s = Math.max(0, Math.floor((finDelDia(hoy()) - Date.now()) / 1000)); $('#falta').textContent = [s / 3600, s / 60 % 60, s % 60].map((x) => String(Math.floor(x)).padStart(2, '0')).join(':'); };
  tick = setInterval(reloj, 1000); reloj();
}

function repaso(q, [n, idx], i) {
  return `<details><summary>${icono(n)}<div>${consigna(q.q)}<b>${n < 0 ? 'Sin respuesta' : q.r[idx][0]}</b></div><span class="t${n}">${n < 0 ? 0 : NIVELES[n].pts}</span></summary>
    <input class="otra" data-i="${i}" aria-label="¿Pensaste otra?" placeholder="¿Pensaste otra?" autocomplete="off"><div class="veredicto" role="status"></div>
    ${[4, 3, 2, 1, 0].map((t) => { const l = q.r.map((r, j) => [r, j]).filter(([r]) => r[1] === t); return l.length ? `<div class="grupo t${t}"><header>${icono(t)}<h3>${NIVELES[t].nombre}</h3><span>${NIVELES[t].pts}</span></header><div class="chips">${l.map(([r, j]) => `<span class="${j === idx ? 'mia' : ''}">${r[0]}</span>`).join('')}</div>${t === 4 && q.nota ? `<p class="nota">${q.nota}</p>` : ''}</div>` : ''; }).join('')}</details>`;
}

/* ---------- arranque ---------- */
$('#inicio').onclick = inicio;
addEventListener('resize', fondo);
// Si la pestaña queda abierta de un día para el otro, la portada se renueva sola.
setInterval(() => { if (hoy() !== diaVisto) { diaVisto = hoy(); pintarMascota(); if ($('#arranca')) inicio(); } }, 5000);
setInterval(() => { if (!quieto.matches && !document.hidden) tribunaViva(performance.now()); }, 120);
fondo(); pintarSonido(); pintarMascota(); pasear(); inicio();
