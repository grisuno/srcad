# `srcad.verifier`

> Source: [srcad/verifier.py:1](../../srcad/verifier.py#L1) | language `py` | coverage 8.3% | [API index](../index.md)

External verification: the universe executes, an independent spec judges.

## Contents

- **Classes:** [`GridReplayer`](#gridreplayer)
- **Functions:** [`decode_region`](#decode_region), [`inject_bits`](#inject_bits), [`run_program`](#run_program), [`expected_output`](#expected_output), [`truth_table`](#truth_table), [`verify_architecture`](#verify_architecture), [`glider_architecture`](#glider_architecture), [`selftest`](#selftest)
- **Constants:** [`SPECS`](#specs)

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_srcad_verifier_py__run_program(["run_program"])
    n_srcad_verifier_py__decode_region(["decode_region"])
    n_srcad_verifier_py__inject_bits(["inject_bits"])
    n_srcad_verifier_py__verify_architecture(["verify_architecture"])
    n_srcad_verifier_py__truth_table(["truth_table"])
    n_srcad_verifier_py__selftest(["selftest"])
    n_srcad_verifier_py__GridReplayer___init__(["GridReplayer.__init__"])
    n_srcad_verifier_py__glider_architecture(["glider_architecture"])
    n_srcad_verifier_py__GridReplayer_grid_at(["GridReplayer.grid_at"])
    n_srcad_conway_py__evolve["conway.evolve"]
    n_srcad_conway_py__stamp["conway.stamp"]
    n_srcad_verifier_py__run_program --> n_srcad_verifier_py__decode_region
    n_srcad_verifier_py__run_program --> n_srcad_verifier_py__inject_bits
    n_srcad_verifier_py__verify_architecture --> n_srcad_verifier_py__run_program
    n_srcad_verifier_py__verify_architecture --> n_srcad_verifier_py__truth_table
    n_srcad_verifier_py__selftest --> n_srcad_verifier_py__GridReplayer___init__
    n_srcad_verifier_py__selftest --> n_srcad_verifier_py__glider_architecture
    n_srcad_verifier_py__selftest --> n_srcad_verifier_py__run_program
    n_srcad_verifier_py__GridReplayer_grid_at -.-> n_srcad_conway_py__evolve
    n_srcad_verifier_py__inject_bits -.-> n_srcad_conway_py__stamp
    n_srcad_verifier_py__glider_architecture -.-> n_srcad_conway_py__evolve
```

## Classes

<a id="gridreplayer"></a>

### `GridReplayer`

`class` | [srcad/verifier.py:24](../../srcad/verifier.py#L24)

```python
class GridReplayer
```

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`__init__`](#gridreplayer-__init__) | constructor |  |
| [`grid_at`](#gridreplayer-grid_at) | method |  |

<a id="gridreplayer-__init__"></a>

#### `GridReplayer.__init__`

`constructor` | [srcad/verifier.py:25](../../srcad/verifier.py#L25)

```python
def __init__(self, grid, wrap: bool = False)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `grid` |  |  |  |
| `wrap` | `bool` | `False` |  |

*Called by:* [`FunctionalProbe.evaluate`](srcad.functional.py.md#functionalprobe-evaluate), [`selftest`](#selftest)

<a id="gridreplayer-grid_at"></a>

#### `GridReplayer.grid_at`

`method` | [srcad/verifier.py:30](../../srcad/verifier.py#L30)

```python
def grid_at(self, gen: int)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `gen` | `int` |  |  |

*Calls:* [`evolve`](srcad.conway.py.md#evolve)

---

## Functions

<a id="decode_region"></a>

### `decode_region`

`function` | [srcad/verifier.py:34](../../srcad/verifier.py#L34)

```python
def decode_region(grid, region, mode: str = 'parity')
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `grid` |  |  |  |
| `region` |  |  |  |
| `mode` | `str` | `'parity'` |  |

**Raises**

- `ValueError`: (raised in the body, not documented)

*Called by:* [`run_program`](#run_program)

---

<a id="inject_bits"></a>

### `inject_bits`

`function` | [srcad/verifier.py:49](../../srcad/verifier.py#L49)

```python
def inject_bits(grid, port, bits, pattern, spacing=None)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `grid` |  |  |  |
| `port` |  |  |  |
| `bits` |  |  |  |
| `pattern` |  |  |  |
| `spacing` |  | `None` |  |

*Calls:* [`stamp`](srcad.conway.py.md#stamp)

*Called by:* [`run_program`](#run_program)

---

<a id="run_program"></a>

### `run_program`

`function` | [srcad/verifier.py:64](../../srcad/verifier.py#L64)

```python
def run_program(replayer, architecture: dict, input_bits, settle=None, gen=None)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `replayer` |  |  |  |
| `architecture` | `dict` |  |  |
| `input_bits` |  |  |  |
| `settle` |  | `None` |  |
| `gen` |  | `None` |  |

*Calls:* [`decode_region`](#decode_region), [`inject_bits`](#inject_bits)

*Called by:* [`FunctionalProbe.evaluate`](srcad.functional.py.md#functionalprobe-evaluate), [`ExecutionSession.run`](srcad.replay.py.md#executionsession-run), [`selftest`](#selftest), [`verify_architecture`](#verify_architecture)

---

<a id="expected_output"></a>

### `expected_output`

`function` | [srcad/verifier.py:99](../../srcad/verifier.py#L99)

```python
def expected_output(program: dict)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `program` | `dict` |  |  |

*Called by:* [`ExecutionSession.run`](srcad.replay.py.md#executionsession-run)

---

<a id="truth_table"></a>

### `truth_table`

`function` | [srcad/verifier.py:109](../../srcad/verifier.py#L109)

```python
def truth_table(fn, nbits: int)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `fn` |  |  |  |
| `nbits` | `int` |  |  |

*Called by:* [`verify_architecture`](#verify_architecture)

---

<a id="verify_architecture"></a>

### `verify_architecture`

`function` | [srcad/verifier.py:117](../../srcad/verifier.py#L117)

```python
def verify_architecture(replayer, architecture: dict, spec: str, nbits: int, settle=None)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `replayer` |  |  |  |
| `architecture` | `dict` |  |  |
| `spec` | `str` |  |  |
| `nbits` | `int` |  |  |
| `settle` |  | `None` |  |

*Calls:* [`run_program`](#run_program), [`truth_table`](#truth_table)

*Called by:* [`main`](verify.py.md#main)

---

<a id="glider_architecture"></a>

### `glider_architecture`

`function` | [srcad/verifier.py:133](../../srcad/verifier.py#L133)

```python
def glider_architecture(origin=(10, 10), travel: int = 8)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `origin` |  | `(10, 10)` |  |
| `travel` | `int` | `8` |  |

*Calls:* [`evolve`](srcad.conway.py.md#evolve)

*Called by:* [`selftest`](#selftest), [`main`](verify.py.md#main)

---

<a id="selftest"></a>

### `selftest`

`function` | [srcad/verifier.py:157](../../srcad/verifier.py#L157)

```python
def selftest()
```

*Calls:* [`GridReplayer.__init__`](#gridreplayer-__init__), [`glider_architecture`](#glider_architecture), [`run_program`](#run_program)

*Called by:* [`main`](verify.py.md#main)

---

## Constants

<a id="specs"></a>

### `SPECS`

`constant` | [srcad/verifier.py:11](../../srcad/verifier.py#L11)

```python
SPECS
```

---
