<p align="center"><img src="assets/demo.gif" alt="ARA 1862 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1862 logo" width="120"></p>

# ARA 1862 — Scenic Railway Atlas

**Ferrocarriles panorámicos por temporada — pendientes, viaductos y cuándo reservar.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1862/actions/workflows/ci.yml/badge.svg)

## Qué hace

ARA 1862 es un atlas de ferrocarriles panorámicos: para un mes elegido puntúa cada ruta por temporada (pico, hombro o fuera), calcula pendiente y densidad de túneles/viaductos y señala rutas que exigen reserva anticipada o cruzan gran altitud.

- Héroe de viaducto de montaña con un tren cruzando los arcos
- Puntuación de temporada por ruta para el mes elegido
- Pendiente (‰), estructuras por 10 km, avisos de antelación de reserva
- Interfaz trilingüe EN (predeterminado) / PT / ES con preferencia guardada
- CLI + API JSON local, demo determinista sin conexión, gráfico SVG del propio código

## Interfaz

![ARA 1862](assets/print.png)

## Gráfico generado por el propio código

![chart](assets/grafico.svg)

## Ejecutar localmente

Sin dependencias externas. Solo biblioteca estándar. (Python)

```bash
./bin/ara1862 demo
./bin/ara1862 atlas exemplo/routes.json
./bin/ara1862 grafico assets/grafico.svg
./bin/ara1862 serve   # http://127.0.0.1:18620
make check
```

## Demo determinista

```text
ARA 1862 — Scenic Railway Atlas (demo, 2026-12-18) · month Jun
- Glacier Line               145 km · gradient 12.6‰ · 17.3 structures/10km · alt 2253 m · score 9.60 tag_peak
- Fjord Edge Railway          96 km · gradient  9.0‰ · 3.3 structures/10km · alt 864 m · score 9.20 tag_peak
- Coastal Cliff Railway       92 km · gradient  7.0‰ · 5.3 structures/10km · alt 420 m · score 8.80 tag_peak
- Highland Moor Line         264 km · gradient  3.4‰ · 1.4 structures/10km · alt 512 m · score 7.20 tag_shoulder
- Canyon Switchback          118 km · gradient 12.3‰ · 2.6 structures/10km · alt 1980 m · score 4.62 tag_off
- Volcano Rim Line           403 km · gradient  5.2‰ · 2.7 structures/10km · alt 1740 m · score 4.35 tag_off
6 routes · 1118 km of track · highest 2253 m · best now Glacier Line
warnings: warn_book, warn_altitude
```

## Entrada de ejemplo

Consulta [`exemplo/`](exemplo/) — datos ficticios y fijos (fecha de referencia 2026-12-18), totalmente sin conexión.

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1862","porta":18620}` |
| GET | `/api/demo` | resumen de la demo determinista |
| POST | `/api/atlas` | puntuar rutas panorámicas para un mes (JSON) |

## Pruebas

```bash
make check
```

Las pruebas cubren el núcleo de dominio, la API HTTP y la interfaz trilingüe (diccionarios EN/PT/ES con claves idénticas, selector de idioma, tres README enlazados).

## Privacidad

Todo se ejecuta en tu máquina: el servidor escucha solo en `127.0.0.1`, sin telemetría, sin CDN y sin llamadas de red externas. Tus datos nunca salen del ordenador.

## Límites honestos

Solo ayuda de atlas, a partir de los datos que introduces: horarios, operación estacional, obras y ventanas de reserva cambian — no busca datos ferroviarios en vivo, confirma con la operadora antes de viajar.

## Licencia

MIT — consulta [LICENSE](LICENSE).
