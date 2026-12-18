import json
import os
import re
import sys
import threading
import unittest
import urllib.request

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from scenic_railway.core import DEMO, atlas, season_factor
from scenic_railway.cli import grafico_svg
from scenic_railway.server import make_server
from scenic_railway.web import PAGE

ROOT = os.path.join(os.path.dirname(__file__), "..")


class CoreTest(unittest.TestCase):
    def test_demo(self):
        r = atlas(DEMO)
        self.assertEqual(len(r["items"]), 6)
        self.assertEqual(r["best_now"], "Glacier Line")
        self.assertEqual(r["highest_m"], 2253)
        self.assertIn("warn_book", r["warnings"])
        self.assertIn("warn_altitude", r["warnings"])

    def test_season_factor(self):
        self.assertEqual(season_factor(6, [6, 7]), (1.0, "tag_peak"))
        self.assertEqual(season_factor(5, [6, 7]), (0.8, "tag_shoulder"))
        self.assertEqual(season_factor(1, [12, 2]), (0.8, "tag_shoulder"))
        self.assertEqual(season_factor(3, [6, 7]), (0.55, "tag_off"))

    def test_errors(self):
        with self.assertRaises(ValueError):
            atlas({"month": 13, "routes": DEMO["routes"]})
        with self.assertRaises(ValueError):
            atlas({"month": 6, "routes": []})

    def test_grafico_matches_file(self):
        with open(os.path.join(ROOT, "assets", "grafico.svg"), encoding="utf-8") as fh:
            self.assertEqual(fh.read(), grafico_svg(atlas(DEMO)))


class WebTest(unittest.TestCase):
    def test_trilingual(self):
        for s in ['"en":{', '"pt":{', '"es":{', 'data-lang="en"', 'data-lang="pt"', 'data-lang="es"', "localStorage"]:
            self.assertIn(s, PAGE)
        blocks = re.findall(r'"(en|pt|es)":\{([^}]*)\}', PAGE)
        self.assertEqual(len(blocks), 3)
        keys = [",".join(re.findall(r'"([A-Za-z_]+)":', b[1])) for b in blocks]
        self.assertEqual(keys[0], keys[1])
        self.assertEqual(keys[0], keys[2])
        for f in ["README.md", "README.pt-BR.md", "README.es.md"]:
            with open(os.path.join(ROOT, f), encoding="utf-8") as fh:
                txt = fh.read()
            for link in ["README.md", "README.pt-BR.md", "README.es.md"]:
                self.assertIn(link, txt)

    def test_api(self):
        srv = make_server(0)
        port = srv.server_address[1]
        t = threading.Thread(target=srv.serve_forever, daemon=True)
        t.start()
        try:
            with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/health") as resp:
                h = json.load(resp)
            self.assertEqual(h, {"ok": True, "agente": "ara1862", "porta": 18620})
            req = urllib.request.Request(f"http://127.0.0.1:{port}/api/atlas",
                                         data=json.dumps(DEMO).encode(),
                                         headers={"Content-Type": "application/json"})
            with urllib.request.urlopen(req) as resp:
                payload = json.load(resp)
            self.assertEqual(len(payload["items"]), 6)
        finally:
            srv.shutdown()


if __name__ == "__main__":
    unittest.main()
