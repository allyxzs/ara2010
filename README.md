[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

# <img src="assets/logo.svg" width="42" alt="logo"> ARA 2010 — Swarm Robotics Simulator

> Three simple rules, one flocking swarm.

## What it does

Simulates swarm rules — separation, alignment and cohesion — estimating neighbors, order parameter, collision risk and flock speed for a group of simple robots.

Alignment creates order; too much cohesion without separation creates collisions. The web page animates real boids with exactly these three weights.

The web interface is fully trilingual (English by default, Português, Español) with a visible selector and saved preference.

## Inputs

| Field | | Demo value |
|---|---|---|
| `agents` | Robots in swarm | 60  |
| `radius_m` | Swarm radius | 6 m |
| `speed_ms` | Cruise speed | 1.2 m/s |
| `separation_w` | Separation weight | 1.5  |
| `alignment_w` | Alignment weight | 1.0  |
| `cohesion_w` | Cohesion weight | 0.8  |

## Metrics

| Metric | | Demo result |
|---|---|---|
| `neighbors` | Avg neighbors sensed | 5.9  |
| `order` | Order parameter | 0.476  |
| `collision_risk` | Collision risk | 33.3 % |
| `flock_ms` | Effective flock speed | 0.92 m/s |
| `score` | Swarm score | 51.0 /100 |

## Demo (deterministic, offline)

```console
$ ./bin/ara2010 demo
neighbors: 5.9
order: 0.476
collision_risk: 33.3 %
flock_ms: 0.92 m/s
score: 51.0 /100
verdict: mid
```

## Screenshot

![print](assets/print.png)

## Chart

![grafico](assets/grafico.svg)

## Run it

Zero dependencies, standard library only. The server binds **127.0.0.1:20100** only.

```console
./bin/ara2010 demo
./bin/ara2010 simulate exemplo/cenario.json
./bin/ara2010 grafico assets/grafico.svg
./bin/ara2010 serve        # http://127.0.0.1:20100
./bin/ara2010 --version
```

## JSON API

- `GET /api/health` → `{"ok":true,"agente":"ara2010","porta":20100}`
- `GET /api/demo` → demo scenario result as JSON
- `POST /api/simulate` → JSON body with the input fields above; missing fields use demo defaults, values are clamped to safe ranges

## Tests

`make check` runs the test suite (including trilingual EN/PT/ES checks), regenerates the chart and diffs it byte for byte, and runs the demo plus the main command on the example.

## Privacy

Local and private: no cloud, no telemetry, no external requests. Your scenario never leaves this machine.

## Honest limits

Toy model for intuition; real swarms add sensing noise, delays and communication limits.

## License

MIT © 2026 allyxzs. See [LICENSE](LICENSE).
