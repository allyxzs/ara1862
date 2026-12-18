"""CLI for ARA 1862 Scenic Railway Atlas."""
from __future__ import annotations
import json
import sys

from .core import DEMO, atlas

VERSION = "1.0.0"
PORTA = 18620


def print_result(r: dict) -> None:
    print(f"ARA 1862 — Scenic Railway Atlas (demo, 2026-12-18) · month {r['month_name']}")
    for i in r["items"]:
        print(f"- {i['name']:<24} {i['length_km']:>5.0f} km · gradient {i['gradient']:>4.1f}‰ · "
              f"{i['structures']:.1f} structures/10km · alt {i['max_altitude_m']:.0f} m · score {i['score']:.2f} {i['tag']}")
    print(f"{len(r['items'])} routes · {r['total_km']:.0f} km of track · highest {r['highest_m']:.0f} m · best now {r['best_now']}")
    if r["warnings"]:
        print("warnings:", ", ".join(r["warnings"]))


def grafico_svg(r: dict) -> str:
    rows = [(i["name"], i["score"]) for i in r["items"]]
    mx = max([v for _, v in rows] + [1.0])
    h = 70 + len(rows) * 44
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 {h}" font-family="sans-serif">',
           f'<rect width="760" height="{h}" fill="#0a1120"/>',
           '<text x="28" y="38" fill="#e8eefc" font-size="21" font-weight="bold">ARA 1862 — season score by route (June)</text>']
    for idx, (label, v) in enumerate(rows):
        y = 62 + idx * 44
        bw = int(430 * v / mx)
        out.append(f'<text x="28" y="{y + 17}" fill="#a9b8d8" font-size="14">{label}</text>')
        out.append(f'<rect x="230" y="{y}" width="{bw}" height="22" rx="7" fill="#fb923c"/>')
        out.append(f'<text x="{242 + bw}" y="{y + 17}" fill="#e8eefc" font-size="14" font-weight="bold">{v:.1f}</text>')
    out.append("</svg>")
    return "\n".join(out) + "\n"


def main(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    cmd = args[0] if args else "demo"
    try:
        if cmd in ("--version", "version"):
            print("ara1862", VERSION)
        elif cmd == "demo":
            print_result(atlas(DEMO))
        elif cmd == "atlas":
            if len(args) < 2:
                print("usage: ara1862 atlas exemplo/routes.json", file=sys.stderr)
                return 2
            with open(args[1], encoding="utf-8") as fh:
                print_result(atlas(json.load(fh)))
        elif cmd == "grafico":
            out = args[1] if len(args) > 1 else "assets/grafico.svg"
            with open(out, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(grafico_svg(atlas(DEMO)))
            print("wrote", out)
        elif cmd == "serve":
            from .server import serve
            serve(PORTA)
        else:
            print("commands: demo | atlas <file.json> | grafico [path] | serve | --version", file=sys.stderr)
            return 2
    except (ValueError, KeyError, OSError, json.JSONDecodeError) as exc:
        print("error:", exc, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
