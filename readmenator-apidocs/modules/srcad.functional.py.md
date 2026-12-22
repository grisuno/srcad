# `srcad.functional`

> Source: [srcad/functional.py:1](../../srcad/functional.py#L1) | language `py` | coverage 20.0% | [API index](../index.md)

Functional probing: does an emergent configuration implement a known gate?

## Contents

- **Classes:** [`FunctionalProbe`](#functionalprobe)

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_srcad_functional_py__FunctionalProbe_evaluate(["FunctionalProbe.evaluate"])
    n_srcad_functional_py__FunctionalProbe_architecture(["FunctionalProbe.architecture"])
    n_srcad_verifier_py__GridReplayer___init__["verifier.GridReplayer.__init__"]
    n_srcad_verifier_py__run_program["verifier.run_program"]
    n_srcad_functional_py__FunctionalProbe_evaluate --> n_srcad_functional_py__FunctionalProbe_architecture
    n_srcad_functional_py__FunctionalProbe_evaluate -.-> n_srcad_verifier_py__GridReplayer___init__
    n_srcad_functional_py__FunctionalProbe_evaluate -.-> n_srcad_verifier_py__run_program
```

## Classes

<a id="functionalprobe"></a>

### `FunctionalProbe`

`class` | [srcad/functional.py:10](../../srcad/functional.py#L10)

```python
class FunctionalProbe
```

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`__init__`](#functionalprobe-__init__) | constructor |  |
| [`architecture`](#functionalprobe-architecture) | method |  |
| [`evaluate`](#functionalprobe-evaluate) | method |  |

<a id="functionalprobe-__init__"></a>

#### `FunctionalProbe.__init__`

`constructor` | [srcad/functional.py:11](../../srcad/functional.py#L11)

```python
def __init__(self, specs=('and', 'or', 'xor', 'nand', 'nor', 'xnor'), settle: int = 32, settle_delta: int = 8, margin: int = 6, port_size: int = 5, decoy_shift: int | None = None)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `specs` |  | `('and', 'or', 'xor', 'nand', 'nor', 'xnor')` |  |
| `settle` | `int` | `32` |  |
| `settle_delta` | `int` | `8` |  |
| `margin` | `int` | `6` |  |
| `port_size` | `int` | `5` |  |
| `decoy_shift` | `int \| None` | `None` |  |

*Called by:* [`run_live`](app.live.py.md#run_live)

<a id="functionalprobe-architecture"></a>

#### `FunctionalProbe.architecture`

`method` | [srcad/functional.py:29](../../srcad/functional.py#L29)

```python
def architecture(self, shape, settle=None, out_shift: int = 0)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `shape` |  |  |  |
| `settle` |  | `None` |  |
| `out_shift` | `int` | `0` |  |

*Called by:* [`FunctionalProbe.evaluate`](#functionalprobe-evaluate)

<a id="functionalprobe-evaluate"></a>

#### `FunctionalProbe.evaluate`

`method` | [srcad/functional.py:48](../../srcad/functional.py#L48)

```python
def evaluate(self, seed)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `seed` |  |  |  |

*Calls:* [`FunctionalProbe.architecture`](#functionalprobe-architecture), [`GridReplayer.__init__`](srcad.verifier.py.md#gridreplayer-__init__), [`run_program`](srcad.verifier.py.md#run_program)

---
