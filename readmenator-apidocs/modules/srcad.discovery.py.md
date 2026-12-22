# `srcad.discovery`

> Source: [srcad/discovery.py:1](../../srcad/discovery.py#L1) | language `py` | coverage 7.1% | [API index](../index.md)

Evolutionary discovery engine with episodic (MAP-Elites style) memory.

## Contents

- **Classes:** [`EpisodicArchive`](#episodicarchive), [`DiscoveryEngine`](#discoveryengine)

## Type Diagram

```mermaid
classDiagram
    direction LR
    class EpisodicArchive
    EpisodicArchive : __init__()
    EpisodicArchive : key()
    EpisodicArchive : offer()
    EpisodicArchive : sample()
    EpisodicArchive : best()
    EpisodicArchive : top()
    class DiscoveryEngine
    DiscoveryEngine : __init__()
    DiscoveryEngine : species_count()
    DiscoveryEngine : step()
    DiscoveryEngine : resize()
    DiscoveryEngine : snapshot()
```

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_srcad_discovery_py__EpisodicArchive_offer(["EpisodicArchive.offer"])
    n_srcad_discovery_py__EpisodicArchive_key(["EpisodicArchive.key"])
    n_srcad_discovery_py__DiscoveryEngine___init__(["DiscoveryEngine.__init__"])
    n_srcad_discovery_py__EpisodicArchive___init__(["EpisodicArchive.__init__"])
    n_srcad_discovery_py__DiscoveryEngine_snapshot(["DiscoveryEngine.snapshot"])
    n_srcad_discovery_py__DiscoveryEngine_species_count(["DiscoveryEngine.species_count"])
    n_srcad_conway_py__batch_random["conway.batch_random"]
    n_srcad_discovery_py__DiscoveryEngine_step(["DiscoveryEngine.step"])
    n_srcad_metrics_py__summarize["metrics.summarize"]
    n_srcad_discovery_py__DiscoveryEngine_resize(["DiscoveryEngine.resize"])
    n_srcad_discovery_py__EpisodicArchive_offer --> n_srcad_discovery_py__EpisodicArchive_key
    n_srcad_discovery_py__DiscoveryEngine___init__ --> n_srcad_discovery_py__EpisodicArchive___init__
    n_srcad_discovery_py__DiscoveryEngine_snapshot --> n_srcad_discovery_py__DiscoveryEngine_species_count
    n_srcad_discovery_py__DiscoveryEngine___init__ -.-> n_srcad_conway_py__batch_random
    n_srcad_discovery_py__DiscoveryEngine_step -.-> n_srcad_metrics_py__summarize
    n_srcad_discovery_py__DiscoveryEngine_resize -.-> n_srcad_conway_py__batch_random
```

## Classes

<a id="episodicarchive"></a>

### `EpisodicArchive`

`class` | [srcad/discovery.py:13](../../srcad/discovery.py#L13)

```python
class EpisodicArchive
```

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`__init__`](#episodicarchive-__init__) | constructor |  |
| [`key`](#episodicarchive-key) | method |  |
| [`offer`](#episodicarchive-offer) | method |  |
| [`sample`](#episodicarchive-sample) | method |  |
| [`best`](#episodicarchive-best) | method |  |
| [`top`](#episodicarchive-top) | method |  |

<a id="episodicarchive-__init__"></a>

#### `EpisodicArchive.__init__`

`constructor` | [srcad/discovery.py:14](../../srcad/discovery.py#L14)

```python
def __init__(self, alive_bins: int = 8, entropy_bins: int = 8, coherence_bins: int = 4)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `alive_bins` | `int` | `8` |  |
| `entropy_bins` | `int` | `8` |  |
| `coherence_bins` | `int` | `4` |  |

*Called by:* [`DiscoveryEngine.__init__`](#discoveryengine-__init__)

<a id="episodicarchive-key"></a>

#### `EpisodicArchive.key`

`method` | [srcad/discovery.py:22](../../srcad/discovery.py#L22)

```python
def key(self, alive: float, entropy: float, coherence: float = 0.0)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `alive` | `float` |  |  |
| `entropy` | `float` |  |  |
| `coherence` | `float` | `0.0` |  |

*Called by:* [`EpisodicArchive.offer`](#episodicarchive-offer)

<a id="episodicarchive-offer"></a>

#### `EpisodicArchive.offer`

`method` | [srcad/discovery.py:28](../../srcad/discovery.py#L28)

```python
def offer(self, seed, score: float, meta: dict) -> bool
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `seed` |  |  |  |
| `score` | `float` |  |  |
| `meta` | `dict` |  |  |

**Returns:** `bool`

*Calls:* [`EpisodicArchive.key`](#episodicarchive-key)

<a id="episodicarchive-sample"></a>

#### `EpisodicArchive.sample`

`method` | [srcad/discovery.py:41](../../srcad/discovery.py#L41)

```python
def sample(self, rng, n: int)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `rng` |  |  |  |
| `n` | `int` |  |  |

<a id="episodicarchive-best"></a>

#### `EpisodicArchive.best`

`method` | [srcad/discovery.py:48](../../srcad/discovery.py#L48)

```python
def best(self)
```

*Called by:* [`main`](discover.py.md#main)

<a id="episodicarchive-top"></a>

#### `EpisodicArchive.top`

`method` | [srcad/discovery.py:53](../../srcad/discovery.py#L53)

```python
def top(self, k: int)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `k` | `int` |  |  |

---

<a id="discoveryengine"></a>

### `DiscoveryEngine`

`class` | [srcad/discovery.py:60](../../srcad/discovery.py#L60)

```python
class DiscoveryEngine
```

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`__init__`](#discoveryengine-__init__) | constructor |  |
| [`species_count`](#discoveryengine-species_count) | method |  |
| [`step`](#discoveryengine-step) | method |  |
| [`resize`](#discoveryengine-resize) | method |  |
| [`snapshot`](#discoveryengine-snapshot) | method |  |

<a id="discoveryengine-__init__"></a>

#### `DiscoveryEngine.__init__`

`constructor` | [srcad/discovery.py:61](../../srcad/discovery.py#L61)

```python
def __init__(self, universes: int = 16, height: int = 96, width: int = 96, horizon: int = 120, density: float = 0.3, elite_frac: float = 0.25, mutation_rate: float = 0.01, immigrant_rate: float = 0.3, block_size: int = 8, seed=None, wrap: bool = False)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `universes` | `int` | `16` |  |
| `height` | `int` | `96` |  |
| `width` | `int` | `96` |  |
| `horizon` | `int` | `120` |  |
| `density` | `float` | `0.3` |  |
| `elite_frac` | `float` | `0.25` |  |
| `mutation_rate` | `float` | `0.01` |  |
| `immigrant_rate` | `float` | `0.3` |  |
| `block_size` | `int` | `8` |  |
| `seed` |  | `None` |  |
| `wrap` | `bool` | `False` |  |

*Calls:* [`batch_random`](srcad.conway.py.md#batch_random), [`EpisodicArchive.__init__`](#episodicarchive-__init__)

*Called by:* [`run_live`](app.live.py.md#run_live), [`main`](discover.py.md#main)

<a id="discoveryengine-species_count"></a>

#### `DiscoveryEngine.species_count`

`method` | [srcad/discovery.py:118](../../srcad/discovery.py#L118)

```python
def species_count(self) -> int
```

**Returns:** `int`

*Called by:* [`run_live`](app.live.py.md#run_live), [`DiscoveryEngine.snapshot`](#discoveryengine-snapshot)

<a id="discoveryengine-step"></a>

#### `DiscoveryEngine.step`

`method` | [srcad/discovery.py:121](../../srcad/discovery.py#L121)

```python
def step(self)
```

*Calls:* [`summarize`](srcad.metrics.py.md#summarize)

*Called by:* [`run_live`](app.live.py.md#run_live), [`main`](discover.py.md#main)

<a id="discoveryengine-resize"></a>

#### `DiscoveryEngine.resize`

`method` | [srcad/discovery.py:228](../../srcad/discovery.py#L228)

```python
def resize(self, n: int)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `n` | `int` |  |  |

*Calls:* [`batch_random`](srcad.conway.py.md#batch_random)

*Called by:* [`run_live`](app.live.py.md#run_live)

<a id="discoveryengine-snapshot"></a>

#### `DiscoveryEngine.snapshot`

`method` | [srcad/discovery.py:265](../../srcad/discovery.py#L265)

```python
def snapshot(self)
```

*Calls:* [`DiscoveryEngine.species_count`](#discoveryengine-species_count)

---
