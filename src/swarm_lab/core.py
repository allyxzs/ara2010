"""ARA 2010 Swarm Robotics Simulator — core model.

Simulates swarm rules — separation, alignment and cohesion — estimating neighbors, order parameter, collision risk and flock speed for a group of simple robots.
Alignment creates order; too much cohesion without separation creates collisions.
"""
import math
from dataclasses import dataclass

AGENT = "ara2010"
PORT = 20100
VERSION = "1.0.0"
FIELDS = [{'key': 'agents', 'en': 'Robots in swarm', 'pt': 'Robôs no enxame', 'es': 'Robots en el enjambre', 'd': 60, 'lo': 5, 'hi': 300, 'step': 5, 'unit': ''}, {'key': 'radius_m', 'en': 'Swarm radius', 'pt': 'Raio do enxame', 'es': 'Radio del enjambre', 'd': 6, 'lo': 1, 'hi': 30, 'step': 0.5, 'unit': 'm'}, {'key': 'speed_ms', 'en': 'Cruise speed', 'pt': 'Velocidade de cruzeiro', 'es': 'Velocidad de crucero', 'd': 1.2, 'lo': 0.2, 'hi': 5, 'step': 0.1, 'unit': 'm/s'}, {'key': 'separation_w', 'en': 'Separation weight', 'pt': 'Peso da separação', 'es': 'Peso de separación', 'd': 1.5, 'lo': 0, 'hi': 3, 'step': 0.1, 'unit': ''}, {'key': 'alignment_w', 'en': 'Alignment weight', 'pt': 'Peso do alinhamento', 'es': 'Peso de alineación', 'd': 1.0, 'lo': 0, 'hi': 3, 'step': 0.1, 'unit': ''}, {'key': 'cohesion_w', 'en': 'Cohesion weight', 'pt': 'Peso da coesão', 'es': 'Peso de cohesión', 'd': 0.8, 'lo': 0, 'hi': 3, 'step': 0.1, 'unit': ''}]


@dataclass
class Metric:
    key: str
    label: str
    unit: str
    dec: int
    value: float


def mn(a, b): return min(a, b)
def mx(a, b): return max(a, b)
def sq(x): return math.sqrt(x)
def tn(x): return math.tan(x)
def cl(x, a, b): return max(a, min(b, x))
def ab(x): return abs(x)


def normalize(raw=None):
    """Fill demo defaults and clamp every field to its safe range."""
    raw = raw or {}
    out = {}
    for f in FIELDS:
        v = raw.get(f["key"], f["d"])
        if not isinstance(v, (int, float)) or isinstance(v, bool) or not math.isfinite(v):
            v = f["d"]
        out[f["key"]] = cl(float(v), f["lo"], f["hi"])
    return out


def compute(raw=None):
    """Evaluate the domain model. The web page animates real boids with exactly these three weights."""
    values = normalize(raw)
    agents = values["agents"]
    radius_m = values["radius_m"]
    speed_ms = values["speed_ms"]
    separation_w = values["separation_w"]
    alignment_w = values["alignment_w"]
    cohesion_w = values["cohesion_w"]
    return [
        Metric("neighbors", "Avg neighbors sensed", "", 1, mx(0.0,(agents-1.0)*0.10*(radius_m/6.0))),
        Metric("order", "Order parameter", "", 3, cl(alignment_w/(alignment_w+0.6*separation_w+0.2),0.0,1.0)),
        Metric("collision_risk", "Collision risk", "%", 1, cl(100.0*cohesion_w/(cohesion_w+separation_w+0.1)*mx(0.2,60.0/mx(5.0,agents)),0.0,100.0)),
        Metric("flock_ms", "Effective flock speed", "m/s", 2, speed_ms*(0.55+0.45*cl(alignment_w/(alignment_w+0.6*separation_w+0.2),0.0,1.0))),
        Metric("score", "Swarm score", "/100", 1, cl(100.0*cl(alignment_w/(alignment_w+0.6*separation_w+0.2),0.0,1.0)-0.35*cl(100.0*cohesion_w/(cohesion_w+separation_w+0.1)*mx(0.2,60.0/mx(5.0,agents)),0.0,100.0)+15.0,0.0,100.0)),
    ]


def score_of(metrics):
    return next(m.value for m in metrics if m.key == "score")


def verdict(score):
    return "good" if score >= 65 else ("mid" if score >= 40 else "bad")


def result(raw=None):
    metrics = compute(raw)
    return {"agente": AGENT, "input": normalize(raw),
            "metrics": {m.key: m.value for m in metrics},
            "score": score_of(metrics), "verdict": verdict(score_of(metrics))}


def grafico_svg():
    """Deterministic demo chart, byte-for-byte reproducible."""
    metrics = compute()
    maxv = max([abs(m.value) for m in metrics] + [1.0])
    h = 70 + len(metrics) * 44
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 {h}" width="760" height="{h}">'
           f'<rect width="760" height="{h}" rx="18" fill="#0b0f16"/>'
           f'<text x="24" y="36" fill="#f8fafc" font-size="20" font-family="sans-serif" font-weight="bold">ARA 2010 — Swarm Robotics Simulator (demo)</text>']
    for i, m in enumerate(metrics):
        wdt = max(4, int(430 * abs(m.value) / maxv))
        y = 58 + i * 44
        out.append(f'<text x="24" y="{y + 17}" fill="#cbd5e1" font-size="14" font-family="sans-serif">{m.label}</text>'
                   f'<rect x="250" y="{y}" width="{wdt}" height="24" rx="7" fill="#4ade80"/>'
                   f'<text x="{258 + wdt}" y="{y + 17}" fill="#f8fafc" font-size="14" font-family="monospace">{m.value:.{m.dec}f} {m.unit}</text>')
    out.append("</svg>")
    return "\n".join(out) + "\n"
