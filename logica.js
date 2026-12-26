// Reglas del juego, sin DOM: las usan app.js y los tests.
export const NIVELES = [
  { id: 'suarez', nombre: 'Luis Suárez', pts: 10, emoji: '⬜' },
  { id: 'canario', nombre: 'Canario Álvarez', pts: 30, emoji: '🟩' },
  { id: 'cristoforo', nombre: 'Cristóforo', pts: 60, emoji: '🟨' },
  { id: 'keke', nombre: 'Keke Almeida', pts: 85, emoji: '🟪' },
  { id: 'marichal', nombre: 'Marichal', pts: 100, emoji: '🏆' },
];
export const POR_DIA = 7, SEGUNDOS = 25, SILBATO = 15, ARCHIVO = 21;

// Uruguay es UTC-3 todo el año (sin horario de verano desde 2015).
const DIA_MS = 864e5, UTC3 = 3 * 36e5;
export const ESTRENO = Date.UTC(2026, 11, 5) / DIA_MS; // 21 días antes del lanzamiento, para llenar el archivo
export const hoy = (ms = Date.now()) => Math.floor((ms - UTC3) / DIA_MS);
export const finDelDia = (dia) => (dia + 1) * DIA_MS + UTC3;
export const fecha = (dia) => new Date(dia * DIA_MS).toISOString().slice(0, 10);

// Agregar preguntas al final del banco no cambia los días que caen antes de la primera vuelta.
export const preguntasDe = (dia, banco) =>
  Array.from({ length: POR_DIA }, (_, i) => banco[((dia - ESTRENO) * POR_DIA + i) % banco.length]);

export const norm = (s) => s.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase()
  .replace(/['’.]/g, '').replace(/[^a-z0-9]+/g, ' ').trim();

// Cambiar, sacar, poner o dar vuelta dos letras vecinas cuenta como un error.
function distancia(a, b) {
  const d = Array.from({ length: a.length + 1 }, (_, i) => [i]);
  for (let j = 1; j <= b.length; j++) d[0][j] = j;
  for (let i = 1; i <= a.length; i++) for (let j = 1; j <= b.length; j++) {
    d[i][j] = Math.min(d[i - 1][j] + 1, d[i][j - 1] + 1, d[i - 1][j - 1] + (a[i - 1] !== b[j - 1]));
    if (i > 1 && j > 1 && a[i - 1] === b[j - 2] && a[i - 2] === b[j - 1]) d[i][j] = Math.min(d[i][j], d[i - 2][j - 2] + 1);
  }
  return d[a.length][b.length];
}
// La primera letra tiene que sonar igual: si no, "Suárez" valdría por "Juárez".
const SUENA = { b: 'v', c: 's', z: 's', k: 'c', q: 'c', g: 'j' };
const arranca = (a, b) => a[0] === b[0] || (SUENA[a[0]] || a[0]) === (SUENA[b[0]] || b[0]) || a.replace(/^h/, '')[0] === b.replace(/^h/, '')[0];

/** respuestas: [nombre, nivel, alias?[]]. Devuelve {i} si acertó, {varios:[i…]} si le sirve a más de uno, {quizas:[i…]} si parece mal escrito, o null */
export function buscar(texto, respuestas) {
  const t = norm(texto);
  if (t.length < 2) return null;
  const completas = respuestas.map(([n, , al = []]) => [n, ...al].map(norm));
  const exacta = completas.findIndex(([n]) => n === t);
  if (exacta >= 0) return { i: exacta };
  // Apodo, nombre completo o cualquier final del nombre ("De la Cruz", "Cruz").
  const finales = completas.map(([n]) => n.split(' ').map((_, i, p) => p.slice(i).join(' ')));
  const ids = completas.flatMap((c, i) => c.includes(t) || finales[i].includes(t) ? [i] : []);
  if (ids.length) return ids.length === 1 ? { i: ids[0] } : { varios: ids };
  const tope = t.length >= 12 ? 3 : t.length >= 8 ? 2 : t.length >= 4 ? 1 : 0;
  if (!tope || /\d/.test(t)) return null;
  let mejor = tope + 1, cerca = [];
  completas.forEach((c, i) => {
    const d = Math.min(...[...c, ...finales[i]].filter((k) => arranca(k, t) && Math.abs(k.length - t.length) <= tope).map((k) => distancia(t, k)), Infinity);
    if (d < mejor) { mejor = d; cerca = [i]; } else if (d === mejor && d <= tope) cerca.push(i);
  });
  return cerca.length ? { quizas: cerca } : null;
}

// Cada división arranca donde termina la anterior. 700 (siete Marichales) es la única forma de salir campeón de América.
export const PISOS = { d: 0, c: 80, b: 160, a: 265, lib: 440 };
const TECHOS = { d: 75, c: 155, b: 260, a: 430, lib: 690 };

function azar(semilla) { // mulberry32
  return () => {
    semilla = (semilla + 0x6d2b79f5) | 0;
    let t = Math.imul(semilla ^ (semilla >>> 15), 1 | semilla);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

/** Tabla completa del día, de arriba (Libertadores) a abajo (la D). */
export function tabla(dia, divisiones) {
  const r = azar(dia);
  return divisiones.flatMap((div) => {
    const piso = PISOS[div.id] + (div.id === 'd' ? 5 : 0), techo = TECHOS[div.id], n = div.clubes.length;
    const clubes = div.clubes.map((c) => [r(), c]).sort((a, b) => a[0] - b[0]).map((x) => x[1]);
    return clubes.map((club, i) => ({ ...club, div: div.id, pts: Math.round(techo - ((techo - piso) * i) / (n - 1)) }));
  });
}

export const divisionDe = (pts) => ['lib', 'a', 'b', 'c', 'd'].find((d) => pts >= PISOS[d]);
/** Puesto dentro de la división; a igual puntaje quedás arriba del club. */
export function puesto(pts, tab) {
  const div = divisionDe(pts);
  return { div, puesto: 1 + tab.filter((c) => c.div === div && c.pts > pts).length };
}

// shortcut: sin servidor no hay puntajes reales, esto es un modelo del jugador típico; cambiar cuando haya backend.
const PROB = [[0, .13], [10, .23], [30, .26], [60, .23], [85, .12], [100, .03]];
export const ESTIMADO = (() => {
  let dist = new Map([[0, 1]]);
  for (let k = 0; k < POR_DIA; k++) {
    const sig = new Map();
    for (const [s, p] of dist) for (const [v, q] of PROB) sig.set(s + v, (sig.get(s + v) || 0) + p * q);
    dist = sig;
  }
  return dist;
})();
export const PROMEDIO = Math.round([...ESTIMADO].reduce((t, [s, p]) => t + s * p, 0));
export const superaA = (pts) => Math.min(99, Math.floor(100 * [...ESTIMADO].reduce((t, [s, p]) => t + (s < pts ? p : 0), 0)));
export const reparto = () => {
  const r = { lib: 0, a: 0, b: 0, c: 0, d: 0 };
  for (const [s, p] of ESTIMADO) r[divisionDe(s)] += p * 100;
  return r;
};
