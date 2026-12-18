[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

# <img src="assets/logo.svg" width="42" alt="logo"> ARA 2010 — Swarm Robotics Simulator

> Tres reglas simples, un enjambre que vuela unido.

## Qué hace

Simula las reglas del enjambre — separación, alineación y cohesión — estimando vecinos, parámetro de orden, riesgo de colisión y velocidad de la bandada.

La alineación crea orden; demasiada cohesión sin separación crea colisiones. La página anima boids reales con exactamente estos tres pesos.

The web interface is fully trilingual (English by default, Português, Español) with a visible selector and saved preference.

## Entradas

| Campo | | Valor demo |
|---|---|---|
| `agents` | Robots en el enjambre | 60  |
| `radius_m` | Radio del enjambre | 6 m |
| `speed_ms` | Velocidad de crucero | 1.2 m/s |
| `separation_w` | Peso de separación | 1.5  |
| `alignment_w` | Peso de alineación | 1.0  |
| `cohesion_w` | Peso de cohesión | 0.8  |

## Métricas

| Métrica | | Resultado demo |
|---|---|---|
| `neighbors` | Vecinos medios detectados | 5.9  |
| `order` | Parámetro de orden | 0.476  |
| `collision_risk` | Riesgo de colisión | 33.3 % |
| `flock_ms` | Velocidad efectiva | 0.92 m/s |
| `score` | Nota del enjambre | 51.0 /100 |

## Demo (determinista, sin conexión)

```console
$ ./bin/ara2010 demo
neighbors: 5.9
order: 0.476
collision_risk: 33.3 %
flock_ms: 0.92 m/s
score: 51.0 /100
verdict: mid
```

## Captura de pantalla

![print](assets/print.png)

## Gráfico

![grafico](assets/grafico.svg)

## Cómo ejecutarlo

Cero dependencias, solo biblioteca estándar. El servidor escucha solo en **127.0.0.1:20100**.

```console
./bin/ara2010 demo
./bin/ara2010 simulate exemplo/cenario.json
./bin/ara2010 grafico assets/grafico.svg
./bin/ara2010 serve        # http://127.0.0.1:20100
./bin/ara2010 --version
```

## API JSON

- `GET /api/health` → `{"ok":true,"agente":"ara2010","porta":20100}`
- `GET /api/demo` → demo scenario result as JSON
- `POST /api/simulate` → JSON body with the input fields above; missing fields use demo defaults, values are clamped to safe ranges

## Pruebas

`make check` ejecuta las pruebas (incluidas las comprobaciones trilingües EN/PT/ES), regenera el gráfico y lo compara byte a byte, y ejecuta la demo y el comando principal en el ejemplo.

## Privacidad

Local y privado: sin nube, sin telemetría, sin peticiones externas. Tu escenario nunca sale de esta máquina.

## Límites honestos

Modelo de juguete para intuición; los enjambres reales añaden ruido, retrasos y límites de comunicación.

## Licencia

MIT © 2026 allyxzs. Ver [LICENSE](LICENSE).
