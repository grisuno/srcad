# `srcad.recorder`

> Source: [srcad/recorder.py:1](../../srcad/recorder.py#L1) | language `py` | coverage 20.0% | [API index](../index.md)

Records a candidate evolution into an SRR ROM.

## Contents

- **Classes:** [`BasicEventDetector`](#basiceventdetector)
- **Functions:** [`record_candidate`](#record_candidate)

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_srcad_recorder_py__record_candidate(["record_candidate"])
    n_srcad_recorder_py__BasicEventDetector___init__(["BasicEventDetector.__init__"])
    n_srcad_metrics_py__summarize["metrics.summarize"]
    n_srcad_rom_py__ROMWriter___init__["rom.ROMWriter.__init__"]
    n_srcad_rom_py__ROMWriter_add_checkpoint["rom.ROMWriter.add_checkpoint"]
    n_srcad_rom_py__ROMWriter_add_event["rom.ROMWriter.add_event"]
    n_srcad_rom_py__ROMWriter_add_metrics["rom.ROMWriter.add_metrics"]
    n_srcad_rom_py__ROMWriter_close["rom.ROMWriter.close"]
    n_srcad_rom_py__ROMWriter_set_architecture["rom.ROMWriter.set_architecture"]
    n_srcad_rom_py__ROMWriter_set_discovery["rom.ROMWriter.set_discovery"]
    n_srcad_rom_py__ROMWriter_set_seed["rom.ROMWriter.set_seed"]
    n_srcad_rom_py__ROMWriter_set_validation["rom.ROMWriter.set_validation"]
    n_srcad_recorder_py__record_candidate --> n_srcad_recorder_py__BasicEventDetector___init__
    n_srcad_recorder_py__record_candidate -.-> n_srcad_metrics_py__summarize
    n_srcad_recorder_py__record_candidate -.-> n_srcad_rom_py__ROMWriter___init__
    n_srcad_recorder_py__record_candidate -.-> n_srcad_rom_py__ROMWriter_add_checkpoint
    n_srcad_recorder_py__record_candidate -.-> n_srcad_rom_py__ROMWriter_add_event
    n_srcad_recorder_py__record_candidate -.-> n_srcad_rom_py__ROMWriter_add_metrics
    n_srcad_recorder_py__record_candidate -.-> n_srcad_rom_py__ROMWriter_close
    n_srcad_recorder_py__record_candidate -.-> n_srcad_rom_py__ROMWriter_set_architecture
    n_srcad_recorder_py__record_candidate -.-> n_srcad_rom_py__ROMWriter_set_discovery
    n_srcad_recorder_py__record_candidate -.-> n_srcad_rom_py__ROMWriter_set_seed
    n_srcad_recorder_py__record_candidate -.-> n_srcad_rom_py__ROMWriter_set_validation
```

## Classes

<a id="basiceventdetector"></a>

### `BasicEventDetector`

`class` | [srcad/recorder.py:18](../../srcad/recorder.py#L18)

```python
class BasicEventDetector
```

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`__init__`](#basiceventdetector-__init__) | constructor |  |
| [`__call__`](#basiceventdetector-__call__) | method |  |

<a id="basiceventdetector-__init__"></a>

#### `BasicEventDetector.__init__`

`constructor` | [srcad/recorder.py:19](../../srcad/recorder.py#L19)

```python
def __init__(self, interval: int = 25, history: int = 8, quiet_delta: float = 0.0005)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `interval` | `int` | `25` |  |
| `history` | `int` | `8` |  |
| `quiet_delta` | `float` | `0.0005` |  |

*Called by:* [`record_candidate`](#record_candidate)

<a id="basiceventdetector-__call__"></a>

#### `BasicEventDetector.__call__`

`method` | [srcad/recorder.py:29](../../srcad/recorder.py#L29)

```python
def __call__(self, gen, grid, prev, row)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `gen` |  |  |  |
| `grid` |  |  |  |
| `prev` |  |  |  |
| `row` |  |  |  |

---

## Functions

<a id="record_candidate"></a>

### `record_candidate`

`function` | [srcad/recorder.py:69](../../srcad/recorder.py#L69)

```python
def record_candidate(path, seed, generations: int, checkpoint_interval: int = 50, discovery: dict | None = None, architecture: dict | None = None, validation: dict | None = None, event_interval: int = 25, engine_meta: dict | None = None, wrap: bool = False)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `path` |  |  |  |
| `seed` |  |  |  |
| `generations` | `int` |  |  |
| `checkpoint_interval` | `int` | `50` |  |
| `discovery` | `dict \| None` | `None` |  |
| `architecture` | `dict \| None` | `None` |  |
| `validation` | `dict \| None` | `None` |  |
| `event_interval` | `int` | `25` |  |
| `engine_meta` | `dict \| None` | `None` |  |
| `wrap` | `bool` | `False` |  |

*Calls:* [`summarize`](srcad.metrics.py.md#summarize), [`BasicEventDetector.__init__`](#basiceventdetector-__init__), [`ROMWriter.__init__`](srcad.rom.py.md#romwriter-__init__), [`ROMWriter.add_checkpoint`](srcad.rom.py.md#romwriter-add_checkpoint), [`ROMWriter.add_event`](srcad.rom.py.md#romwriter-add_event), [`ROMWriter.add_metrics`](srcad.rom.py.md#romwriter-add_metrics), [`ROMWriter.close`](srcad.rom.py.md#romwriter-close), [`ROMWriter.set_architecture`](srcad.rom.py.md#romwriter-set_architecture), [`ROMWriter.set_discovery`](srcad.rom.py.md#romwriter-set_discovery), [`ROMWriter.set_seed`](srcad.rom.py.md#romwriter-set_seed), [`ROMWriter.set_validation`](srcad.rom.py.md#romwriter-set_validation)

*Called by:* [`main`](discover.py.md#main), [`main`](verify.py.md#main)

---
