# `srcad.metrics`

> Source: [srcad/metrics.py:1](../../srcad/metrics.py#L1) | language `py` | coverage 14.3% | [API index](../index.md)

Crystallization metrics over Game of Life configurations.

## Contents

- **Functions:** [`alive_fraction`](#alive_fraction), [`change_fraction`](#change_fraction), [`block_entropy`](#block_entropy), [`spatial_coherence`](#spatial_coherence), [`crystallization`](#crystallization), [`summarize`](#summarize)

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_srcad_metrics_py__summarize(["summarize"])
    n_srcad_metrics_py__alive_fraction(["alive_fraction"])
    n_srcad_metrics_py__block_entropy(["block_entropy"])
    n_srcad_metrics_py__change_fraction(["change_fraction"])
    n_srcad_metrics_py__crystallization(["crystallization"])
    n_srcad_metrics_py__spatial_coherence(["spatial_coherence"])
    n_srcad_metrics_py__summarize --> n_srcad_metrics_py__alive_fraction
    n_srcad_metrics_py__summarize --> n_srcad_metrics_py__block_entropy
    n_srcad_metrics_py__summarize --> n_srcad_metrics_py__change_fraction
    n_srcad_metrics_py__summarize --> n_srcad_metrics_py__crystallization
    n_srcad_metrics_py__summarize --> n_srcad_metrics_py__spatial_coherence
```

## Functions

<a id="alive_fraction"></a>

### `alive_fraction`

`function` | [srcad/metrics.py:13](../../srcad/metrics.py#L13)

```python
def alive_fraction(grid)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `grid` |  |  |  |

*Called by:* [`summarize`](#summarize)

---

<a id="change_fraction"></a>

### `change_fraction`

`function` | [srcad/metrics.py:17](../../srcad/metrics.py#L17)

```python
def change_fraction(a, b)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `a` |  |  |  |
| `b` |  |  |  |

*Called by:* [`summarize`](#summarize)

---

<a id="block_entropy"></a>

### `block_entropy`

`function` | [srcad/metrics.py:23](../../srcad/metrics.py#L23)

```python
def block_entropy(grid, block: int = 8)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `grid` |  |  |  |
| `block` | `int` | `8` |  |

*Called by:* [`summarize`](#summarize)

---

<a id="spatial_coherence"></a>

### `spatial_coherence`

`function` | [srcad/metrics.py:37](../../srcad/metrics.py#L37)

```python
def spatial_coherence(grid)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `grid` |  |  |  |

*Called by:* [`summarize`](#summarize)

---

<a id="crystallization"></a>

### `crystallization`

`function` | [srcad/metrics.py:48](../../srcad/metrics.py#L48)

```python
def crystallization(alive, delta, entropy, coherence, alive_target: float = 0.15, alive_width: float = 0.15, entropy_target: float = 0.35, entropy_width: float = 0.3)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `alive` |  |  |  |
| `delta` |  |  |  |
| `entropy` |  |  |  |
| `coherence` |  |  |  |
| `alive_target` | `float` | `0.15` |  |
| `alive_width` | `float` | `0.15` |  |
| `entropy_target` | `float` | `0.35` |  |
| `entropy_width` | `float` | `0.3` |  |

*Called by:* [`summarize`](#summarize)

---

<a id="summarize"></a>

### `summarize`

`function` | [srcad/metrics.py:74](../../srcad/metrics.py#L74)

```python
def summarize(grid, prev=None, block: int = 8)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `grid` |  |  |  |
| `prev` |  | `None` |  |
| `block` | `int` | `8` |  |

*Calls:* [`alive_fraction`](#alive_fraction), [`block_entropy`](#block_entropy), [`change_fraction`](#change_fraction), [`crystallization`](#crystallization), [`spatial_coherence`](#spatial_coherence)

*Called by:* [`DiscoveryEngine.step`](srcad.discovery.py.md#discoveryengine-step), [`record_candidate`](srcad.recorder.py.md#record_candidate)

---
