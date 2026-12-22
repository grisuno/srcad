# `srcad.replay`

> Source: [srcad/replay.py:1](../../srcad/replay.py#L1) | language `py` | coverage 22.2% | [API index](../index.md)

Deterministic replay with seeking, plus branching execution sessions.

## Contents

- **Classes:** [`Replayer`](#replayer), [`ExecutionSession`](#executionsession)

## Type Diagram

```mermaid
classDiagram
    direction LR
    class Replayer
    Replayer : __init__()
    Replayer : grid_at()
    Replayer : invalidate()
    class ExecutionSession
    ExecutionSession : __init__()
    ExecutionSession : run()
    ExecutionSession : save()
```

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_srcad_replay_py__ExecutionSession___init__(["ExecutionSession.__init__"])
    n_srcad_replay_py__Replayer_grid_at(["Replayer.grid_at"])
    n_srcad_replay_py__ExecutionSession_run(["ExecutionSession.run"])
    n_srcad_verifier_py__expected_output["verifier.expected_output"]
    n_srcad_verifier_py__run_program["verifier.run_program"]
    n_srcad_replay_py__ExecutionSession___init__ --> n_srcad_replay_py__Replayer_grid_at
    n_srcad_replay_py__ExecutionSession_run -.-> n_srcad_verifier_py__expected_output
    n_srcad_replay_py__ExecutionSession_run -.-> n_srcad_verifier_py__run_program
```

## Classes

<a id="replayer"></a>

### `Replayer`

`class` | [srcad/replay.py:14](../../srcad/replay.py#L14)

```python
class Replayer
```

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`__init__`](#replayer-__init__) | constructor |  |
| [`grid_at`](#replayer-grid_at) | method |  |
| [`invalidate`](#replayer-invalidate) | method |  |

<a id="replayer-__init__"></a>

#### `Replayer.__init__`

`constructor` | [srcad/replay.py:15](../../srcad/replay.py#L15)

```python
def __init__(self, rom: ROM)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `rom` | `ROM` |  |  |

*Called by:* [`run_player`](app.player.py.md#run_player), [`main`](verify.py.md#main)

<a id="replayer-grid_at"></a>

#### `Replayer.grid_at`

`method` | [srcad/replay.py:20](../../srcad/replay.py#L20)

```python
def grid_at(self, gen: int)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `gen` | `int` |  |  |

*Called by:* [`run_player`](app.player.py.md#run_player), [`ExecutionSession.__init__`](#executionsession-__init__)

<a id="replayer-invalidate"></a>

#### `Replayer.invalidate`

`method` | [srcad/replay.py:35](../../srcad/replay.py#L35)

```python
def invalidate(self)
```

---

<a id="executionsession"></a>

### `ExecutionSession`

`class` | [srcad/replay.py:40](../../srcad/replay.py#L40)

```python
class ExecutionSession
```

A branch off a ROM: inject a program and run it without touching evidence.

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`__init__`](#executionsession-__init__) | constructor |  |
| [`run`](#executionsession-run) | method |  |
| [`save`](#executionsession-save) | method |  |

<a id="executionsession-__init__"></a>

#### `ExecutionSession.__init__`

`constructor` | [srcad/replay.py:43](../../srcad/replay.py#L43)

```python
def __init__(self, replayer: Replayer, architecture: dict, base_gen: int | None = None)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `replayer` | `Replayer` |  |  |
| `architecture` | `dict` |  |  |
| `base_gen` | `int \| None` | `None` |  |

*Calls:* [`Replayer.grid_at`](#replayer-grid_at)

<a id="executionsession-run"></a>

#### `ExecutionSession.run`

`method` | [srcad/replay.py:56](../../srcad/replay.py#L56)

```python
def run(self, program: dict)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `program` | `dict` |  |  |

*Calls:* [`expected_output`](srcad.verifier.py.md#expected_output), [`run_program`](srcad.verifier.py.md#run_program)

<a id="executionsession-save"></a>

#### `ExecutionSession.save`

`method` | [srcad/replay.py:80](../../srcad/replay.py#L80)

```python
def save(self, path)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `path` |  |  |  |

---
