# `srcad.formal`

> Source: [srcad/formal.py:1](../../srcad/formal.py#L1) | language `py` | coverage 12.5% | [API index](../index.md)

Pure-Python reference semantics, translatable to Lean by TestMe.

## Contents

- **Functions:** [`gate_nand`](#gate_nand), [`gate_xor`](#gate_xor), [`parity3`](#parity3), [`cell5`](#cell5), [`next_cell5`](#next_cell5), [`life_step_5x5`](#life_step_5x5), [`life_step2_5x5`](#life_step2_5x5)

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_srcad_formal_py__next_cell5(["next_cell5"])
    n_srcad_formal_py__cell5(["cell5"])
    n_srcad_formal_py__life_step_5x5(["life_step_5x5"])
    n_srcad_formal_py__life_step2_5x5(["life_step2_5x5"])
    n_srcad_formal_py__next_cell5 --> n_srcad_formal_py__cell5
    n_srcad_formal_py__life_step_5x5 --> n_srcad_formal_py__next_cell5
    n_srcad_formal_py__life_step2_5x5 --> n_srcad_formal_py__life_step_5x5
```

## Functions

<a id="gate_nand"></a>

### `gate_nand`

`function` | [srcad/formal.py:6](../../srcad/formal.py#L6)

```python
def gate_nand(a: int, b: int) -> int
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `a` | `int` |  |  |
| `b` | `int` |  |  |

**Returns:** `int`

---

<a id="gate_xor"></a>

### `gate_xor`

`function` | [srcad/formal.py:12](../../srcad/formal.py#L12)

```python
def gate_xor(a: int, b: int) -> int
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `a` | `int` |  |  |
| `b` | `int` |  |  |

**Returns:** `int`

---

<a id="parity3"></a>

### `parity3`

`function` | [srcad/formal.py:16](../../srcad/formal.py#L16)

```python
def parity3(a: int, b: int, c: int) -> int
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `a` | `int` |  |  |
| `b` | `int` |  |  |
| `c` | `int` |  |  |

**Returns:** `int`

---

<a id="cell5"></a>

### `cell5`

`function` | [srcad/formal.py:20](../../srcad/formal.py#L20)

```python
def cell5(cells: list[int], r: int, c: int) -> int
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `cells` | `list[int]` |  |  |
| `r` | `int` |  |  |
| `c` | `int` |  |  |

**Returns:** `int`

*Called by:* [`next_cell5`](#next_cell5)

---

<a id="next_cell5"></a>

### `next_cell5`

`function` | [srcad/formal.py:26](../../srcad/formal.py#L26)

```python
def next_cell5(cells: list[int], r: int, c: int) -> int
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `cells` | `list[int]` |  |  |
| `r` | `int` |  |  |
| `c` | `int` |  |  |

**Returns:** `int`

*Calls:* [`cell5`](#cell5)

*Called by:* [`life_step_5x5`](#life_step_5x5)

---

<a id="life_step_5x5"></a>

### `life_step_5x5`

`function` | [srcad/formal.py:37](../../srcad/formal.py#L37)

```python
def life_step_5x5(cells: list[int]) -> list[int]
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `cells` | `list[int]` |  |  |

**Returns:** `list[int]`

*Calls:* [`next_cell5`](#next_cell5)

*Called by:* [`life_step2_5x5`](#life_step2_5x5)

---

<a id="life_step2_5x5"></a>

### `life_step2_5x5`

`function` | [srcad/formal.py:47](../../srcad/formal.py#L47)

```python
def life_step2_5x5(cells: list[int]) -> list[int]
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `cells` | `list[int]` |  |  |

**Returns:** `list[int]`

*Calls:* [`life_step_5x5`](#life_step_5x5)

---
