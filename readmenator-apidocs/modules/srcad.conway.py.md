# `srcad.conway`

> Source: [srcad/conway.py:1](../../srcad/conway.py#L1) | language `py` | coverage 42.9% | [API index](../index.md)

Batched Conway's Game of Life engine (B3/S23) on numpy arrays.

## Contents

- **Functions:** [`step`](#step), [`evolve`](#evolve), [`random_seed`](#random_seed), [`batch_random`](#batch_random), [`stamp`](#stamp), [`extract`](#extract)
- **Constants:** [`GLIDER`](#glider), [`BLINKER`](#blinker), [`BLOCK`](#block)

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_srcad_conway_py__evolve(["evolve"])
    n_srcad_conway_py__step(["step"])
    n_srcad_conway_py__evolve --> n_srcad_conway_py__step
```

## Functions

<a id="step"></a>

### `step`

`function` | [srcad/conway.py:8](../../srcad/conway.py#L8)

```python
def step(grid, wrap: bool = False)
```

Advance one generation.

Accepts (H, W) or (N, H, W) boolean arrays.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `grid` |  |  |  |
| `wrap` | `bool` | `False` |  |

*Called by:* [`evolve`](#evolve)

---

<a id="evolve"></a>

### `evolve`

`function` | [srcad/conway.py:25](../../srcad/conway.py#L25)

```python
def evolve(grid, generations: int, wrap: bool = False)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `grid` |  |  |  |
| `generations` | `int` |  |  |
| `wrap` | `bool` | `False` |  |

*Calls:* [`step`](#step)

*Called by:* [`GridReplayer.grid_at`](srcad.verifier.py.md#gridreplayer-grid_at), [`glider_architecture`](srcad.verifier.py.md#glider_architecture)

---

<a id="random_seed"></a>

### `random_seed`

`function` | [srcad/conway.py:32](../../srcad/conway.py#L32)

```python
def random_seed(height: int, width: int, density: float = 0.3, rng=None)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `height` | `int` |  |  |
| `width` | `int` |  |  |
| `density` | `float` | `0.3` |  |
| `rng` |  | `None` |  |

---

<a id="batch_random"></a>

### `batch_random`

`function` | [srcad/conway.py:37](../../srcad/conway.py#L37)

```python
def batch_random(n: int, height: int, width: int, density: float = 0.3, rng=None)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `n` | `int` |  |  |
| `height` | `int` |  |  |
| `width` | `int` |  |  |
| `density` | `float` | `0.3` |  |
| `rng` |  | `None` |  |

*Called by:* [`DiscoveryEngine.__init__`](srcad.discovery.py.md#discoveryengine-__init__), [`DiscoveryEngine.resize`](srcad.discovery.py.md#discoveryengine-resize)

---

<a id="stamp"></a>

### `stamp`

`function` | [srcad/conway.py:42](../../srcad/conway.py#L42)

```python
def stamp(grid, pattern, x: int, y: int)
```

OR a 2D pattern into a grid at (x, y), clipped to bounds.

Works batched.

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `grid` |  |  |  |
| `pattern` |  |  |  |
| `x` | `int` |  |  |
| `y` | `int` |  |  |

*Called by:* [`inject_bits`](srcad.verifier.py.md#inject_bits)

---

<a id="extract"></a>

### `extract`

`function` | [srcad/conway.py:56](../../srcad/conway.py#L56)

```python
def extract(grid, x: int, y: int, h: int, w: int)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `grid` |  |  |  |
| `x` | `int` |  |  |
| `y` | `int` |  |  |
| `h` | `int` |  |  |
| `w` | `int` |  |  |

---

## Constants

<a id="glider"></a>

### `GLIDER`

`constant` | [srcad/conway.py:61](../../srcad/conway.py#L61)

```python
GLIDER = np.array([[0, 1, 0], [0, 0, 1], [1, 1, 1]], dtype=bool)
```

---

<a id="blinker"></a>

### `BLINKER`

`constant` | [srcad/conway.py:62](../../srcad/conway.py#L62)

```python
BLINKER = np.array([[1, 1, 1]], dtype=bool)
```

---

<a id="block"></a>

### `BLOCK`

`constant` | [srcad/conway.py:63](../../srcad/conway.py#L63)

```python
BLOCK = np.array([[1, 1], [1, 1]], dtype=bool)
```

---
