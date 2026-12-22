# `srcad.rom`

> Source: [srcad/rom.py:1](../../srcad/rom.py#L1) | language `py` | coverage 4.3% | [API index](../index.md)

SRCAD Replay ROM (.srr): a zip container of scientific evidence.

## Contents

- **Classes:** [`ROMWriter`](#romwriter), [`ROM`](#rom)
- **Functions:** [`pack_grid`](#pack_grid), [`unpack_grid`](#unpack_grid)
- **Constants:** [`FORMAT`](#format), [`VERSION`](#version)

## Type Diagram

```mermaid
classDiagram
    direction LR
    class ROMWriter
    ROMWriter : __init__()
    ROMWriter : set_seed()
    ROMWriter : add_checkpoint()
    ROMWriter : add_metrics()
    ROMWriter : add_event()
    ROMWriter : set_architecture()
    ROMWriter : set_validation()
    ROMWriter : set_discovery()
    ROMWriter : close()
    class ROM
    ROM : __init__()
    ROM : width()
    ROM : height()
    ROM : wrap()
    ROM : verify_integrity()
    ROM : seed()
    ROM : checkpoint_gens()
    ROM : checkpoint_grid()
    ROM : has_checkpoint()
```

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_srcad_rom_py__ROMWriter_set_seed(["ROMWriter.set_seed"])
    n_srcad_rom_py__pack_grid(["pack_grid"])
    n_srcad_rom_py__ROMWriter_add_checkpoint(["ROMWriter.add_checkpoint"])
    n_srcad_rom_py__ROM___init__(["ROM.__init__"])
    n_srcad_rom_py__ROM_verify_integrity(["ROM.verify_integrity"])
    n_srcad_rom_py__ROM_seed(["ROM.seed"])
    n_srcad_rom_py__unpack_grid(["unpack_grid"])
    n_srcad_rom_py__ROM_checkpoint_grid(["ROM.checkpoint_grid"])
    n_srcad_rom_py__ROMWriter_set_seed --> n_srcad_rom_py__pack_grid
    n_srcad_rom_py__ROMWriter_add_checkpoint --> n_srcad_rom_py__pack_grid
    n_srcad_rom_py__ROM___init__ --> n_srcad_rom_py__ROM_verify_integrity
    n_srcad_rom_py__ROM_seed --> n_srcad_rom_py__unpack_grid
    n_srcad_rom_py__ROM_checkpoint_grid --> n_srcad_rom_py__unpack_grid
```

## Classes

<a id="romwriter"></a>

### `ROMWriter`

`class` | [srcad/rom.py:38](../../srcad/rom.py#L38)

```python
class ROMWriter
```

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`__init__`](#romwriter-__init__) | constructor |  |
| [`set_seed`](#romwriter-set_seed) | method |  |
| [`add_checkpoint`](#romwriter-add_checkpoint) | method |  |
| [`add_metrics`](#romwriter-add_metrics) | method |  |
| [`add_event`](#romwriter-add_event) | method |  |
| [`set_architecture`](#romwriter-set_architecture) | method |  |
| [`set_validation`](#romwriter-set_validation) | method |  |
| [`set_discovery`](#romwriter-set_discovery) | method |  |
| [`close`](#romwriter-close) | method |  |

<a id="romwriter-__init__"></a>

#### `ROMWriter.__init__`

`constructor` | [srcad/rom.py:39](../../srcad/rom.py#L39)

```python
def __init__(self, path, engine: dict)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `path` |  |  |  |
| `engine` | `dict` |  |  |

*Called by:* [`record_candidate`](srcad.recorder.py.md#record_candidate)

<a id="romwriter-set_seed"></a>

#### `ROMWriter.set_seed`

`method` | [srcad/rom.py:52](../../srcad/rom.py#L52)

```python
def set_seed(self, grid)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `grid` |  |  |  |

*Calls:* [`pack_grid`](#pack_grid)

*Called by:* [`record_candidate`](srcad.recorder.py.md#record_candidate)

<a id="romwriter-add_checkpoint"></a>

#### `ROMWriter.add_checkpoint`

`method` | [srcad/rom.py:55](../../srcad/rom.py#L55)

```python
def add_checkpoint(self, gen: int, grid)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `gen` | `int` |  |  |
| `grid` |  |  |  |

*Calls:* [`pack_grid`](#pack_grid)

*Called by:* [`record_candidate`](srcad.recorder.py.md#record_candidate)

<a id="romwriter-add_metrics"></a>

#### `ROMWriter.add_metrics`

`method` | [srcad/rom.py:60](../../srcad/rom.py#L60)

```python
def add_metrics(self, gen: int, alive: float, delta: float, entropy: float, coherence: float, score: float)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `gen` | `int` |  |  |
| `alive` | `float` |  |  |
| `delta` | `float` |  |  |
| `entropy` | `float` |  |  |
| `coherence` | `float` |  |  |
| `score` | `float` |  |  |

*Called by:* [`record_candidate`](srcad.recorder.py.md#record_candidate)

<a id="romwriter-add_event"></a>

#### `ROMWriter.add_event`

`method` | [srcad/rom.py:71](../../srcad/rom.py#L71)

```python
def add_event(self, gen: int, kind: str, **data)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `gen` | `int` |  |  |
| `kind` | `str` |  |  |
| `**data` |  |  |  |

*Called by:* [`record_candidate`](srcad.recorder.py.md#record_candidate)

<a id="romwriter-set_architecture"></a>

#### `ROMWriter.set_architecture`

`method` | [srcad/rom.py:74](../../srcad/rom.py#L74)

```python
def set_architecture(self, architecture)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `architecture` |  |  |  |

*Called by:* [`record_candidate`](srcad.recorder.py.md#record_candidate)

<a id="romwriter-set_validation"></a>

#### `ROMWriter.set_validation`

`method` | [srcad/rom.py:77](../../srcad/rom.py#L77)

```python
def set_validation(self, validation)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `validation` |  |  |  |

*Called by:* [`record_candidate`](srcad.recorder.py.md#record_candidate)

<a id="romwriter-set_discovery"></a>

#### `ROMWriter.set_discovery`

`method` | [srcad/rom.py:80](../../srcad/rom.py#L80)

```python
def set_discovery(self, discovery)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `discovery` |  |  |  |

*Called by:* [`record_candidate`](srcad.recorder.py.md#record_candidate)

<a id="romwriter-close"></a>

#### `ROMWriter.close`

`method` | [srcad/rom.py:83](../../srcad/rom.py#L83)

```python
def close(self)
```

**Raises**

- `ValueError`: (raised in the body, not documented)

*Called by:* [`record_candidate`](srcad.recorder.py.md#record_candidate)

---

<a id="rom"></a>

### `ROM`

`class` | [srcad/rom.py:141](../../srcad/rom.py#L141)

```python
class ROM
```

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`__init__`](#rom-__init__) | constructor |  |
| [`width`](#rom-width) | property |  |
| [`height`](#rom-height) | property |  |
| [`wrap`](#rom-wrap) | property |  |
| [`verify_integrity`](#rom-verify_integrity) | method |  |
| [`seed`](#rom-seed) | method |  |
| [`checkpoint_gens`](#rom-checkpoint_gens) | method |  |
| [`checkpoint_grid`](#rom-checkpoint_grid) | method |  |
| [`has_checkpoint`](#rom-has_checkpoint) | method |  |

<a id="rom-__init__"></a>

#### `ROM.__init__`

`constructor` | [srcad/rom.py:142](../../srcad/rom.py#L142)

```python
def __init__(self, path, verify: bool = False)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `path` |  |  |  |
| `verify` | `bool` | `False` |  |

**Raises**

- `ValueError`: (raised in the body, not documented)

*Calls:* [`ROM.verify_integrity`](#rom-verify_integrity)

*Called by:* [`run_player`](app.player.py.md#run_player), [`main`](verify.py.md#main)

<a id="rom-width"></a>

#### `ROM.width`

`property` | [srcad/rom.py:177](../../srcad/rom.py#L177)

Decorators: `@property`

```python
def width(self) -> int
```

**Returns:** `int`

<a id="rom-height"></a>

#### `ROM.height`

`property` | [srcad/rom.py:181](../../srcad/rom.py#L181)

Decorators: `@property`

```python
def height(self) -> int
```

**Returns:** `int`

<a id="rom-wrap"></a>

#### `ROM.wrap`

`property` | [srcad/rom.py:185](../../srcad/rom.py#L185)

Decorators: `@property`

```python
def wrap(self) -> bool
```

**Returns:** `bool`

<a id="rom-verify_integrity"></a>

#### `ROM.verify_integrity`

`method` | [srcad/rom.py:188](../../srcad/rom.py#L188)

```python
def verify_integrity(self) -> bool
```

**Returns:** `bool`

**Raises**

- `ValueError`: (raised in the body, not documented)

*Called by:* [`ROM.__init__`](#rom-__init__)

<a id="rom-seed"></a>

#### `ROM.seed`

`method` | [srcad/rom.py:196](../../srcad/rom.py#L196)

```python
def seed(self)
```

*Calls:* [`unpack_grid`](#unpack_grid)

<a id="rom-checkpoint_gens"></a>

#### `ROM.checkpoint_gens`

`method` | [srcad/rom.py:199](../../srcad/rom.py#L199)

```python
def checkpoint_gens(self)
```

*Called by:* [`run_player`](app.player.py.md#run_player)

<a id="rom-checkpoint_grid"></a>

#### `ROM.checkpoint_grid`

`method` | [srcad/rom.py:202](../../srcad/rom.py#L202)

```python
def checkpoint_grid(self, gen: int)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `gen` | `int` |  |  |

*Calls:* [`unpack_grid`](#unpack_grid)

<a id="rom-has_checkpoint"></a>

#### `ROM.has_checkpoint`

`method` | [srcad/rom.py:206](../../srcad/rom.py#L206)

```python
def has_checkpoint(self, gen: int) -> bool
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `gen` | `int` |  |  |

**Returns:** `bool`

---

## Functions

<a id="pack_grid"></a>

### `pack_grid`

`function` | [srcad/rom.py:23](../../srcad/rom.py#L23)

```python
def pack_grid(grid)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `grid` |  |  |  |

*Called by:* [`ROMWriter.add_checkpoint`](#romwriter-add_checkpoint), [`ROMWriter.set_seed`](#romwriter-set_seed)

---

<a id="unpack_grid"></a>

### `unpack_grid`

`function` | [srcad/rom.py:28](../../srcad/rom.py#L28)

```python
def unpack_grid(data: bytes, shape)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `data` | `bytes` |  |  |
| `shape` |  |  |  |

*Called by:* [`ROM.checkpoint_grid`](#rom-checkpoint_grid), [`ROM.seed`](#rom-seed)

---

## Constants

<a id="format"></a>

### `FORMAT`

`constant` | [srcad/rom.py:15](../../srcad/rom.py#L15)

```python
FORMAT = 'SRCAD-ROM'
```

---

<a id="version"></a>

### `VERSION`

`constant` | [srcad/rom.py:16](../../srcad/rom.py#L16)

```python
VERSION = '0.1'
```

---
