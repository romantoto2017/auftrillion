# Auftrillion

Juego diario de fútbol uruguayo: siete consignas por día; cuanto más rara la respuesta, más puntos. Es una página estática, sin servidor ni dependencias.

## Probarlo

```bash
python3 -m http.server 8000
```

Y abrir `http://localhost:8000`. Pruebas (Node 22):

```bash
node --test tests/logica.test.mjs
```

## Cómo está armado

- `logica.js`: puntos, divisiones, búsqueda de respuestas y elección de las consignas del día (cambia a la medianoche de Uruguay).
- `app.js`, `style.css`: pantallas y dibujos.
- `data/preguntas.js`: el banco. Cada siete consignas es un día y, al terminarse, vuelve a empezar. Para no cambiar los días ya jugados, sumá consignas **al final**.
- `data/clubes.js`: los clubes de cada división. Hay que actualizarlo una vez por año.
- `tools/sprites.py`: pasa las imágenes de `fuentes/` a pixel art.
- `tools/banco/`: genera el banco (`cd tools/banco && python3 gen2.py export`). Ojo: reordena todos los días.

El nivel de cada respuesta sale de una fórmula (goles, club, partidos, fama), no de votos. Los porcentajes de la pantalla final también son estimados.

## Fuentes y licencias

- Goles por partido, tablas y selección: [RSSSF](https://www.rsssf.org) (Francisco Fernández, Luis Fernando Passo Alpuin, Karel Stokkermans, Maxim Olenev y otros).
- Planteles, técnicos y clubes: [Wikipedia en español](https://es.wikipedia.org), CC BY-SA 4.0. El banco derivado se comparte con la misma licencia.
- Escudos de la Libertadores: paquete `football-badges` (MIT). Los escudos son marcas de cada club.
- Letras Pixelify Sans y Jersey 15: SIL Open Font License 1.1.
