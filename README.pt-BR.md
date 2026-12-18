<p align="center"><img src="assets/demo.gif" alt="ARA 1862 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1862 logo" width="120"></p>

# ARA 1862 — Scenic Railway Atlas

**Ferrovias panorâmicas por estação — gradientes, viadutos e quando reservar.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1862/actions/workflows/ci.yml/badge.svg)

## O que faz

O ARA 1862 é um atlas de ferrovias panorâmicas: para um mês escolhido pontua cada rota pela estação (pico, ombro ou fora), calcula gradiente e densidade de túneis/viadutos e sinaliza rotas que exigem reserva antecipada ou cruzam alta altitude.

- Herói de viaduto de montanha com trem cruzando os arcos
- Pontuação de estação por rota para o mês escolhido
- Gradiente (‰), estruturas por 10 km, avisos de antecedência de reserva
- Interface trilíngue EN (padrão) / PT / ES com preferência salva
- CLI + API JSON local, demo determinística offline, gráfico SVG do próprio código

## Interface

![ARA 1862](assets/print.png)

## Gráfico gerado pelo próprio código

![chart](assets/grafico.svg)

## Rodar localmente

Sem dependências externas. Só biblioteca padrão. (Python)

```bash
./bin/ara1862 demo
./bin/ara1862 atlas exemplo/routes.json
./bin/ara1862 grafico assets/grafico.svg
./bin/ara1862 serve   # http://127.0.0.1:18620
make check
```

## Demo determinística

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

## Entrada de exemplo

Veja [`exemplo/`](exemplo/) — dados fictícios e fixos (data de referência 2026-12-18), totalmente offline.

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1862","porta":18620}` |
| GET | `/api/demo` | resumo da demo determinística |
| POST | `/api/atlas` | pontuar rotas panorâmicas para um mês (JSON) |

## Testes

```bash
make check
```

Os testes cobrem o núcleo de domínio, a API HTTP e a interface trilíngue (dicionários EN/PT/ES com chaves idênticas, seletor de idioma, três READMEs linkados).

## Privacidade

Tudo roda na sua máquina: o servidor escuta só em `127.0.0.1`, sem telemetria, sem CDN e sem chamadas de rede externas. Suas entradas nunca saem do computador.

## Limites honestos

Apenas ajuda de atlas, a partir dos dados que você digita: horários, operação sazonal, obras e janelas de reserva mudam — não busca dados ferroviários ao vivo, confirme com a operadora antes de viajar.

## Licença

MIT — veja [LICENSE](LICENSE).
