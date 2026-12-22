# `app.live`

> Source: [app/live.py:1](../../app/live.py#L1) | language `py` | coverage 33.3% | [API index](../index.md)

Live multi-universe training view.

## Contents

- **Functions:** [`cycle_preset`](#cycle_preset), [`run_live`](#run_live)
- **Constants:** [`PRESETS`](#presets)

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_app_live_py__run_live(["run_live"])
    n_app_live_py__cycle_preset(["cycle_preset"])
    n_app_renderer_py__UniverseView["renderer.UniverseView"]
    n_app_renderer_py__UniverseView_compose["renderer.UniverseView.compose"]
    n_app_renderer_py__draw_panel["renderer.draw_panel"]
    n_app_renderer_py__draw_text["renderer.draw_text"]
    n_app_renderer_py__fingerprint_color["renderer.fingerprint_color"]
    n_app_renderer_py__score_color["renderer.score_color"]
    n_srcad_discovery_py__DiscoveryEngine___init__["discovery.DiscoveryEngine.__init__"]
    n_srcad_discovery_py__DiscoveryEngine_resize["discovery.DiscoveryEngine.resize"]
    n_srcad_discovery_py__DiscoveryEngine_species_count["discovery.DiscoveryEngine.species_count"]
    n_srcad_discovery_py__DiscoveryEngine_step["discovery.DiscoveryEngine.step"]
    n_srcad_functional_py__FunctionalProbe___init__["functional.FunctionalProbe.__init__"]
    n_app_live_py__run_live --> n_app_live_py__cycle_preset
    n_app_live_py__run_live -.-> n_app_renderer_py__UniverseView
    n_app_live_py__run_live -.-> n_app_renderer_py__UniverseView_compose
    n_app_live_py__run_live -.-> n_app_renderer_py__draw_panel
    n_app_live_py__run_live -.-> n_app_renderer_py__draw_text
    n_app_live_py__run_live -.-> n_app_renderer_py__fingerprint_color
    n_app_live_py__run_live -.-> n_app_renderer_py__score_color
    n_app_live_py__run_live -.-> n_srcad_discovery_py__DiscoveryEngine___init__
    n_app_live_py__run_live -.-> n_srcad_discovery_py__DiscoveryEngine_resize
    n_app_live_py__run_live -.-> n_srcad_discovery_py__DiscoveryEngine_species_count
    n_app_live_py__run_live -.-> n_srcad_discovery_py__DiscoveryEngine_step
    n_app_live_py__run_live -.-> n_srcad_functional_py__FunctionalProbe___init__
```

## Functions

<a id="cycle_preset"></a>

### `cycle_preset`

`function` | [app/live.py:30](../../app/live.py#L30)

```python
def cycle_preset(n: int, direction: int) -> int
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `n` | `int` |  |  |
| `direction` | `int` |  |  |

**Returns:** `int`

*Called by:* [`run_live`](#run_live)

---

<a id="run_live"></a>

### `run_live`

`function` | [app/live.py:104](../../app/live.py#L104)

```python
def run_live(args)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `args` |  |  |  |

*Calls:* [`cycle_preset`](#cycle_preset), [`UniverseView`](app.renderer.py.md#universeview), [`UniverseView.compose`](app.renderer.py.md#universeview-compose), [`draw_panel`](app.renderer.py.md#draw_panel), [`draw_text`](app.renderer.py.md#draw_text), [`fingerprint_color`](app.renderer.py.md#fingerprint_color), [`score_color`](app.renderer.py.md#score_color), [`DiscoveryEngine.__init__`](srcad.discovery.py.md#discoveryengine-__init__), [`DiscoveryEngine.resize`](srcad.discovery.py.md#discoveryengine-resize), [`DiscoveryEngine.species_count`](srcad.discovery.py.md#discoveryengine-species_count), [`DiscoveryEngine.step`](srcad.discovery.py.md#discoveryengine-step), [`FunctionalProbe.__init__`](srcad.functional.py.md#functionalprobe-__init__)

*Called by:* [`main`](app.main.py.md#main)

---

## Constants

<a id="presets"></a>

### `PRESETS`

`constant` | [app/live.py:27](../../app/live.py#L27)

```python
PRESETS = [1, 2, 4, 6, 8, 12, 16, 24, 32, 48, 64, 96, 128, 192, 256, 384, 512, 768, 1024]
```

---
