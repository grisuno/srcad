# `app.player`

> Source: [app/player.py:1](../../app/player.py#L1) | language `py` | coverage 50.0% | [API index](../index.md)

Pygame ROM player: timeline, zoom, overlays, branching-free replay.

## Contents

- **Functions:** [`run_player`](#run_player)
- **Constants:** [`SPEEDS`](#speeds), [`BASE_RATE`](#base_rate), [`TOP_H`](#top_h), [`TIMELINE_H`](#timeline_h)

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_app_player_py__run_player(["run_player"])
    n_app_renderer_py__draw_panel["renderer.draw_panel"]
    n_app_renderer_py__draw_text["renderer.draw_text"]
    n_app_renderer_py__grid_surface["renderer.grid_surface"]
    n_srcad_replay_py__Replayer___init__["replay.Replayer.__init__"]
    n_srcad_replay_py__Replayer_grid_at["replay.Replayer.grid_at"]
    n_srcad_rom_py__ROM___init__["rom.ROM.__init__"]
    n_srcad_rom_py__ROM_checkpoint_gens["rom.ROM.checkpoint_gens"]
    n_app_player_py__run_player -.-> n_app_renderer_py__draw_panel
    n_app_player_py__run_player -.-> n_app_renderer_py__draw_text
    n_app_player_py__run_player -.-> n_app_renderer_py__grid_surface
    n_app_player_py__run_player -.-> n_srcad_replay_py__Replayer___init__
    n_app_player_py__run_player -.-> n_srcad_replay_py__Replayer_grid_at
    n_app_player_py__run_player -.-> n_srcad_rom_py__ROM___init__
    n_app_player_py__run_player -.-> n_srcad_rom_py__ROM_checkpoint_gens
```

## Functions

<a id="run_player"></a>

### `run_player`

`function` | [app/player.py:57](../../app/player.py#L57)

```python
def run_player(args)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `args` |  |  |  |

*Calls:* [`draw_panel`](app.renderer.py.md#draw_panel), [`draw_text`](app.renderer.py.md#draw_text), [`grid_surface`](app.renderer.py.md#grid_surface), [`Replayer.__init__`](srcad.replay.py.md#replayer-__init__), [`Replayer.grid_at`](srcad.replay.py.md#replayer-grid_at), [`ROM.__init__`](srcad.rom.py.md#rom-__init__), [`ROM.checkpoint_gens`](srcad.rom.py.md#rom-checkpoint_gens)

*Called by:* [`main`](app.main.py.md#main)

---

## Constants

<a id="speeds"></a>

### `SPEEDS`

`constant` | [app/player.py:28](../../app/player.py#L28)

```python
SPEEDS = [0.25, 0.5, 1.0, 2.0, 10.0, 100.0]
```

---

<a id="base_rate"></a>

### `BASE_RATE`

`constant` | [app/player.py:29](../../app/player.py#L29)

```python
BASE_RATE = 30.0
```

---

<a id="top_h"></a>

### `TOP_H`

`constant` | [app/player.py:30](../../app/player.py#L30)

```python
TOP_H = 58
```

---

<a id="timeline_h"></a>

### `TIMELINE_H`

`constant` | [app/player.py:31](../../app/player.py#L31)

```python
TIMELINE_H = 46
```

---
