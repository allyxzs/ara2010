[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

# <img src="assets/logo.svg" width="42" alt="logo"> ARA 2010 — Swarm Robotics Simulator

> Três regras simples, um enxame que voa junto.

## O que faz

Simula as regras do enxame — separação, alinhamento e coesão — estimando vizinhos, parâmetro de ordem, risco de colisão e velocidade do bando.

Alinhamento cria ordem; coesão demais sem separação cria colisões. A página anima boids reais com exatamente estes três pesos.

The web interface is fully trilingual (English by default, Português, Español) with a visible selector and saved preference.

## Entradas

| Campo | | Valor demo |
|---|---|---|
| `agents` | Robôs no enxame | 60  |
| `radius_m` | Raio do enxame | 6 m |
| `speed_ms` | Velocidade de cruzeiro | 1.2 m/s |
| `separation_w` | Peso da separação | 1.5  |
| `alignment_w` | Peso do alinhamento | 1.0  |
| `cohesion_w` | Peso da coesão | 0.8  |

## Métricas

| Métrica | | Resultado demo |
|---|---|---|
| `neighbors` | Vizinhos médios detectados | 5.9  |
| `order` | Parâmetro de ordem | 0.476  |
| `collision_risk` | Risco de colisão | 33.3 % |
| `flock_ms` | Velocidade efetiva do bando | 0.92 m/s |
| `score` | Nota do enxame | 51.0 /100 |

## Demo (determinística, offline)

```console
$ ./bin/ara2010 demo
neighbors: 5.9
order: 0.476
collision_risk: 33.3 %
flock_ms: 0.92 m/s
score: 51.0 /100
verdict: mid
```

## Print da interface

![print](assets/print.png)

## Gráfico

![grafico](assets/grafico.svg)

## Como rodar

Zero dependências, só biblioteca padrão. O servidor escuta só em **127.0.0.1:20100**.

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

## Testes

`make check` roda os testes (incluindo as conferências trilíngues EN/PT/ES), regenera o gráfico e compara byte a byte, e executa a demo e o comando principal no exemplo.

## Privacidade

Local e privado: sem nuvem, sem telemetria, sem requisições externas. Seu cenário nunca sai desta máquina.

## Limites honestos

Modelo de brinquedo para intuição; enxames reais têm ruído de sensor, atrasos e limites de comunicação.

## Licença

MIT © 2026 allyxzs. Veja [LICENSE](LICENSE).
