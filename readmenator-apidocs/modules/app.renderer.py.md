# `app.renderer`

> Source: [app/renderer.py:1](../../app/renderer.py#L1) | language `py` | coverage 11.1% | [API index](../index.md)

Shared pygame rendering helpers.

## Contents

- **Classes:** [`UniverseView`](#universeview)
- **Functions:** [`layout`](#layout), [`score_color`](#score_color), [`fingerprint_color`](#fingerprint_color), [`grid_surface`](#grid_surface), [`draw_text`](#draw_text), [`draw_panel`](#draw_panel)
- **Constants:** [`ALIVE`](#alive), [`DEAD`](#dead), [`BIRTH`](#birth), [`BG`](#bg), [`PANEL`](#panel), [`FG`](#fg), [`DIM`](#dim), [`ACCENT`](#accent), [`INPUT`](#input), [`OUTPUT`](#output), [`MEMORY`](#memory), [`EVENT_COLORS`](#event_colors)

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_app_renderer_py__UniverseView_compose(["UniverseView.compose"])
    n_app_renderer_py__layout(["layout"])
    n_app_renderer_py__draw_panel(["draw_panel"])
    n_app_renderer_py__draw_text(["draw_text"])
    n_app_renderer_py__UniverseView_compose --> n_app_renderer_py__layout
    n_app_renderer_py__draw_panel --> n_app_renderer_py__draw_text
```

## Classes

<a id="universeview"></a>

### `UniverseView`

`class` | [app/renderer.py:71](../../app/renderer.py#L71)

```python
class UniverseView
```

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`compose`](#universeview-compose) | method |  |

<a id="universeview-compose"></a>

#### `UniverseView.compose`

`method` | [app/renderer.py:72](../../app/renderer.py#L72)

```python
def compose(self, grids, prev=None)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `grids` |  |  |  |
| `prev` |  | `None` |  |

*Calls:* [`layout`](#layout)

*Called by:* [`run_live`](app.live.py.md#run_live)

---

## Functions

<a id="layout"></a>

### `layout`

`function` | [app/renderer.py:27](../../app/renderer.py#L27)

```python
def layout(n: int)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `n` | `int` |  |  |

*Called by:* [`UniverseView.compose`](#universeview-compose)

---

<a id="score_color"></a>

### `score_color`

`function` | [app/renderer.py:34](../../app/renderer.py#L34)

```python
def score_color(score: float)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `score` | `float` |  |  |

*Called by:* [`run_live`](app.live.py.md#run_live)

---

<a id="fingerprint_color"></a>

### `fingerprint_color`

`function` | [app/renderer.py:45](../../app/renderer.py#L45)

```python
def fingerprint_color(fp)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `fp` |  |  |  |

*Called by:* [`run_live`](app.live.py.md#run_live)

---

<a id="grid_surface"></a>

### `grid_surface`

`function` | [app/renderer.py:66](../../app/renderer.py#L66)

```python
def grid_surface(grid, prev=None)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `grid` |  |  |  |
| `prev` |  | `None` |  |

*Called by:* [`run_player`](app.player.py.md#run_player)

---

<a id="draw_text"></a>

### `draw_text`

`function` | [app/renderer.py:105](../../app/renderer.py#L105)

```python
def draw_text(screen, font, text, pos, color=FG)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `screen` |  |  |  |
| `font` |  |  |  |
| `text` |  |  |  |
| `pos` |  |  |  |
| `color` |  | `FG` |  |

*Called by:* [`run_live`](app.live.py.md#run_live), [`run_player`](app.player.py.md#run_player), [`draw_panel`](#draw_panel)

---

<a id="draw_panel"></a>

### `draw_panel`

`function` | [app/renderer.py:111](../../app/renderer.py#L111)

```python
def draw_panel(screen, font, title, lines, origin=(16, 16))
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `screen` |  |  |  |
| `font` |  |  |  |
| `title` |  |  |  |
| `lines` |  |  |  |
| `origin` |  | `(16, 16)` |  |

*Calls:* [`draw_text`](#draw_text)

*Called by:* [`run_live`](app.live.py.md#run_live), [`run_player`](app.player.py.md#run_player)

---

## Constants

<a id="alive"></a>

### `ALIVE`

`constant` | [app/renderer.py:8](../../app/renderer.py#L8)

```python
ALIVE = np.array([96, 232, 180], dtype=np.uint8)
```

---

<a id="dead"></a>

### `DEAD`

`constant` | [app/renderer.py:9](../../app/renderer.py#L9)

```python
DEAD = np.array([10, 14, 20], dtype=np.uint8)
```

---

<a id="birth"></a>

### `BIRTH`

`constant` | [app/renderer.py:10](../../app/renderer.py#L10)

```python
BIRTH = np.array([235, 245, 255], dtype=np.uint8)
```

---

<a id="bg"></a>

### `BG`

`constant` | [app/renderer.py:12](../../app/renderer.py#L12)

```python
BG = (8, 10, 14)
```

---

<a id="panel"></a>

### `PANEL`

`constant` | [app/renderer.py:13](../../app/renderer.py#L13)

```python
PANEL = (16, 20, 27)
```

---

<a id="fg"></a>

### `FG`

`constant` | [app/renderer.py:14](../../app/renderer.py#L14)

```python
FG = (210, 220, 230)
```

---

<a id="dim"></a>

### `DIM`

`constant` | [app/renderer.py:15](../../app/renderer.py#L15)

```python
DIM = (120, 132, 148)
```

---

<a id="accent"></a>

### `ACCENT`

`constant` | [app/renderer.py:16](../../app/renderer.py#L16)

```python
ACCENT = (250, 210, 90)
```

---

<a id="input"></a>

### `INPUT`

`constant` | [app/renderer.py:17](../../app/renderer.py#L17)

```python
INPUT = (235, 110, 110)
```

---

<a id="output"></a>

### `OUTPUT`

`constant` | [app/renderer.py:18](../../app/renderer.py#L18)

```python
OUTPUT = (110, 220, 140)
```

---

<a id="memory"></a>

### `MEMORY`

`constant` | [app/renderer.py:19](../../app/renderer.py#L19)

```python
MEMORY = (110, 160, 240)
```

---

<a id="event_colors"></a>

### `EVENT_COLORS`

`constant` | [app/renderer.py:20](../../app/renderer.py#L20)

```python
EVENT_COLORS = {'crystallized': OUTPUT, 'periodic': MEMORY, 'extinct': INPUT}
```

---
