# SRCAD

**Self-Referential Cellular Architecture Discovery** — descubrir arquitecturas
computacionales que emergen dentro del Juego de la Vida de Conway y archivarlas
como ROMs reproducibles y verificables.

![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)
![NumPy](https://img.shields.io/badge/numpy-%23013243.svg?style=for-the-badge&logo=numpy&logoColor=white)
![Pygame](https://img.shields.io/badge/pygame-2.6-green?style=for-the-badge)
![Lean](https://img.shields.io/badge/Lean_4-formal-blue?style=for-the-badge)
[![License: AGPL-NOAI-1.0](https://img.shields.io/badge/License-AGPL--NOAI--1.0-red.svg)](LICENSE)

> Licencia: AGPLv3 + NO Anthropic + NO OpenAI + NO Google/Alphabet + NO xAI/Grok
> (`AGPL-NOAI-1.0`). Ver [`LICENSE`](LICENSE) y
> [`docs/AGPL-NOAI-1.0.md`](docs/AGPL-NOAI-1.0.md).

El sustrato, el espacio de búsqueda y el entorno de validación son el mismo
autómata: Conway B3/S23. No se entrena una red externa que produzca un circuito;
se busca una configuración `C0` cuya órbita bajo `F_GoL` contenga una
organización funcional, y esa organización se prueba ejecutándose dentro del
mismo universo celular.

## Protocolo

```
semilla C0 ──F_GoL──▶ evolución ──▶ candidato ──▶ ROM .srr
                                                     │
                          ┌──────────────────────────┴──────────────────┐
                          ▼                                             ▼
                  replay histórico                          ejecución con entradas nuevas
                  (C0 → C1 → ... → CT)                      (puertos espaciales + spec externa)
```

- **El universo ejecuta.**
- **Un verificador externo decide**: tabla de verdad canónica, doble settle y
  región señuelo. Un banner `FOUND` solo aparece cuando el veredicto externo es
  positivo; nunca por heurística.

## Instalación

```bash
./install.sh            # crea .venv con testme_lean
# o, con las dependencias del sistema ya presentes:
python3 -c "import numpy, pygame, scipy, pytest"
```

Requiere Python 3.14, numpy, pygame, scipy y pytest. La verificación formal
requiere Lean 4 (elan) y `testme_lean`.

## Uso

Todos los comandos viven en el `Makefile`:

```bash
make help               # ver todos los atajos
make run                # vista en vivo multi-universo
make run U=256 GRID=64  # cientos de universos
make train              # descubrimiento headless → ROM .srr
make play               # reproducir la ROM más reciente
make demo               # demo verificada de un cable glider
make test               # pytest
make test-lean          # pytest + kernel de Lean
make test-all           # ambas suites
```

Teclas en la vista en vivo: `[`/`]` universos, `+`/`-` velocidad, `B` borde
score/especie, `V` probe FOUND on/off, `S` guardar ROM, `H` ayuda, `ESC` salir.

## Estructura

```
conway/
├── Makefile               # atajos run/train/test/demo
├── discover.py            # búsqueda headless → ROM .srr
├── play.py                # reproductor de ROM / vista en vivo
├── verify.py              # verificación externa por puertos
├── srcad/
│   ├── conway.py          # motor B3/S23 batched (numpy)
│   ├── metrics.py         # estabilidad, coherencia, entropía, cristalización
│   ├── discovery.py       # buscador evolutivo + memoria episódica
│   ├── rom.py             # formato SRR (writer/reader)
│   ├── recorder.py        # grabación de candidatos
│   ├── replay.py          # replay con seek + sesiones bifurcadas
│   ├── verifier.py        # puertos, inyección, decodificación, specs
│   ├── functional.py      # probe de compuertas para el banner FOUND
│   └── formal.py          # referencia pura traducible a Lean
├── app/                   # renderer, live, player, main (pygame)
├── tests/                 # pytest + leyes TestMe
├── Lean/                  # proyecto Lean 4 (runtime Testme vendorizado)
└── dataset/               # ROMs generadas (ignorado por git)
```

## ROM `.srr`

Cada descubrimiento es un zip con evidencia científica: `manifest.json` con
hashes SHA-256, semilla empaquetada, checkpoints periódicos, métricas por
generación, eventos, arquitectura de puertos y resultados de validación. El
replay es determinista: misma semilla + B3/S23 + frontera ⇒ misma trayectoria.
No se guardan imágenes: se guarda lo necesario para reconstruir el universo.

## Verificación formal

TestMe traduce funciones puras de Python a Lean 4 y el kernel comprueba cada
`@law`:

```bash
make test-lean
```

Hoy se verifican leyes concretas sobre la referencia formal (`srcad/formal.py`):
still-life, período del blinker, NAND/XOR y paridad, además de un puente pytest
que compara esa referencia con el motor numpy en grids aleatorios.

Límite honesto: el kernel no reduce bucles compilados a `let rec` sobre `Value`,
así que la referencia formal es de tamaño fijo (5×5) y sin bucles. Demostrar una
CPU completa requiere un modelo Lean de la arquitectura descubierta y un
refinement proof contra el intérprete de referencia; eso es trabajo futuro, no
una ley por función.

## Estado

v0.1. Hay descubrimiento guiado por cristalización, ROMs reproducibles,
reproductor con viaje temporal, vista de cientos de universos y verificación
externa por puertos. Todavía **no** hay una CPU ni siquiera una compuerta
universal verificada: el probe funcional puede cantar `FOUND` para una spec de
2 entradas con `p(azar) ≈ 1/256` por doble settle, y cada hallazgo se guarda como
ROM para inspección independiente.

[![ko-fi](https://ko-fi.com/img/githubbutton_sm.svg)](https://ko-fi.com/Y8Y2Z73AV)
