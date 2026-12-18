import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from swarm_lab.core import FIELDS, compute, grafico_svg, normalize, score_of, verdict
from swarm_lab.server import handle
from swarm_lab.web import PAGE_HTML


class TestCore(unittest.TestCase):
    def test_demo_score(self):
        ms = compute()
        self.assertAlmostEqual(score_of(ms), 50.9524, places=2)
        self.assertEqual(verdict(score_of(ms)), "mid")

    def test_clamp_and_defaults(self):
        out = normalize({FIELDS[0]["key"]: 1e9})
        self.assertEqual(out[FIELDS[0]["key"]], FIELDS[0]["hi"])
        self.assertEqual(out[FIELDS[1]["key"]], FIELDS[1]["d"])

    def test_grafico_deterministic(self):
        self.assertEqual(grafico_svg(), grafico_svg())
        self.assertIn("<svg", grafico_svg())

    def test_trilingual(self):
        for key in ['inputs', 'results', 'demo', 'cautious', 'bold', 'score', 'good', 'mid', 'bad', 'notes', 'footer', 'api', 'live', 'slogan', 'about', 'note1', 'note2', 'disc', 'f_agents', 'f_radius_m', 'f_speed_ms', 'f_separation_w', 'f_alignment_w', 'f_cohesion_w', 'm_neighbors', 'm_order', 'm_collision_risk', 'm_flock_ms', 'm_score']:
            self.assertEqual(PAGE_HTML.count('"' + key + '":'), 3, key)
        for s in ("localStorage", 'data-lang="en"', 'data-lang="pt"', 'data-lang="es"'):
            self.assertIn(s, PAGE_HTML)
        for name in ("README.md", "README.pt-BR.md", "README.es.md"):
            with open(name, encoding="utf-8") as fh:
                txt = fh.read()
            for link in ("README.md", "README.pt-BR.md", "README.es.md", "assets/demo.gif"):
                self.assertIn(link, txt)

    def test_api(self):
        status, _, body = handle("GET", "/api/health")
        self.assertEqual(status, 200)
        self.assertIn(b'"porta": 20100', body)
        status, _, body = handle("POST", "/api/simulate", b"{}")
        self.assertEqual(status, 200)
        self.assertIn(b'"score"', body)
        status, _, _ = handle("POST", "/api/simulate", b"nope")
        self.assertEqual(status, 400)


if __name__ == "__main__":
    unittest.main()
