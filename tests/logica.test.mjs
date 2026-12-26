// node --test tests/
import test from 'node:test';
import assert from 'node:assert/strict';
import { existsSync } from 'node:fs';
import { PREGUNTAS } from '../data/preguntas.js';
import { DIVISIONES } from '../data/clubes.js';
import { buscar, preguntasDe, tabla, puesto, divisionDe, superaA, hoy, finDelDia, norm, ARCHIVO, POR_DIA, ESTRENO, PISOS } from '../logica.js';

test('cada pregunta tiene un solo Marichal, los cinco niveles y nombres sin repetir', () => {
  assert.equal(new Set(PREGUNTAS.map((q) => q.id)).size, PREGUNTAS.length);
  assert.equal(PREGUNTAS.length % POR_DIA, 0);
  for (const { id, q, r } of PREGUNTAS) {
    assert.match(q, /\*.+\*/, id);
    assert.equal(r.filter((x) => x[1] === 4).length, 1, id);
    assert.deepEqual([...new Set(r.map((x) => x[1]))].sort(), [0, 1, 2, 3, 4], id);
    assert.equal(new Set(r.map((x) => norm(x[0]))).size, r.length, id);
  }
});
test('criterio: se puntúa por lo recordado que es el jugador y no se piden jugadores de cuadros chicos', () => {
  const nivel = (id, n) => PREGUNTAS.find((q) => q.id === id).r.find((r) => r[0] === n)[1];
  assert.equal(nivel('clasico-2023', 'Christian Ebere'), 0);
  assert.equal(nivel('clasico-2023', 'Francisco Calvo'), 1);
  assert.equal(nivel('clasico-2023', 'Maximiliano Silvera'), 1);
  assert.equal(nivel('clasico-2023', 'José Neris'), 4);
  assert.equal(nivel('gol-penarol-2024', 'Damián García'), 2);
  for (const { id } of PREGUNTAS) {
    assert.doesNotMatch(id, /^(le-hizo-a(?!-dos)|goleadores|historico|temporadas|cinco-clubes|mas-de)/);
    if (id.startsWith('gol-') && !id.startsWith('gol-unico-')) assert.match(id, /^gol-(nacional|penarol)-|^gol-(danubio-2014|liverpool-2023)$/);
    if (/^(gol-unico|penal|doblete|seguidas|clasico-\D|7-goles|3-goles|goleada|nuevos-[np]|saltadas|junto-a|otra-camiseta|le-hizo-a-dos)/.test(id)) assert.match(id, /nacional|penarol|historico/);
  }
});
test('escribir el nombre tal cual siempre acierta esa respuesta', () => {
  for (const { id, r } of PREGUNTAS) r.forEach(([n], i) => assert.deepEqual(buscar(n, r), { i }, `${id}: ${n}`));
});
test('buscar: tildes, apellido, tipeo, ambiguos y errores', () => {
  const r = [['Luis Suárez', 0, ['Lucho']], ['Nicolás de la Cruz', 1], ['Darío Rodríguez', 2], ['Cristian Rodríguez', 3, ['Cebolla']], ['Ana Pérez', 2, ['Ana Gómez']], ['Eva Pérez', 2, ['Eva Gómez', 'Gómez']], ['Leo Gómez', 4]];
  assert.deepEqual(buscar('suarez', r), { i: 0 });
  assert.deepEqual(buscar('LUCHO', r), { i: 0 });
  assert.deepEqual(buscar('De La Cruz', r), { i: 1 });
  assert.deepEqual(buscar('suares', r), { quizas: [0] });
  assert.deepEqual(buscar('cebolla', r), { i: 3 });
  assert.deepEqual(buscar('rodriguez', r), { varios: [2, 3] });
  assert.deepEqual(buscar('gomez', r), { varios: [5, 6] });
  assert.deepEqual(buscar('rodrigez', r), { quizas: [2, 3] });
  assert.deepEqual(buscar('zuarez', r), { quizas: [0] });
  assert.deepEqual(buscar('Suraez', r), { quizas: [0] });
  assert.deepEqual(buscar('bentancurt', [['Ruben Bentancourt', 0], ['Rodrigo Bentancur', 1]]), { quizas: [0, 1] });
  assert.equal(buscar('juarez', r), null);
  assert.equal(buscar('x', r), null);
  assert.equal(buscar('messi', r), null);
});
test('no se repite ninguna pregunta entre los días que se pueden jugar', () => {
  for (let d = ESTRENO; d < ESTRENO + 200; d++) {
    const ids = Array.from({ length: ARCHIVO + 1 }, (_, k) => preguntasDe(d + k, PREGUNTAS)).flat().map((q) => q.id);
    assert.equal(new Set(ids).size, ids.length);
  }
});
test('el día cambia a la medianoche de Uruguay', () => {
  const t = Date.UTC(2026, 11, 27, 3); // 00:00 en Montevideo
  assert.equal(hoy(t) - hoy(t - 1), 1);
  assert.equal(finDelDia(hoy(t - 1)), t);
});
test('tabla: 12 por división (con vos en la D), sin repetidos, ordenada y con escudo', () => {
  for (const d of DIVISIONES) {
    assert.equal(d.clubes.length, d.id === 'd' ? 11 : 12, d.id);
    assert.ok(existsSync(new URL(`../assets/divisiones/${d.id}.png`, import.meta.url)), d.id);
  }
  const t = tabla(ESTRENO, DIVISIONES);
  assert.equal(new Set(t.map((c) => c.id)).size, t.length);
  t.forEach((c, i) => { assert.ok(!i || t[i - 1].pts > c.pts, c.id); assert.equal(divisionDe(c.pts), c.div);
    assert.ok(existsSync(new URL(`../assets/escudos/${c.id}.png`, import.meta.url)), 'falta escudo ' + c.id); });
  assert.deepEqual(puesto(700, t), { div: 'lib', puesto: 1 });
  assert.ok(puesto(685, t).puesto > 1, 'sin los siete Marichales no hay campeón');
  assert.equal(puesto(0, t).puesto, 12);
  assert.ok(superaA(0) === 0 && superaA(700) >= 99);
  assert.ok(PISOS.lib > PISOS.a);
});
