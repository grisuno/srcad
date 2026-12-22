# `app.main`

> Source: [app/main.py:1](../../app/main.py#L1) | language `py` | coverage 0.0% | [API index](../index.md)

## Contents

- **Functions:** [`main`](#main)

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_app_main_py__main(["main"])
    n_app_live_py__run_live["live.run_live"]
    n_app_player_py__run_player["player.run_player"]
    n_app_main_py__main -.-> n_app_live_py__run_live
    n_app_main_py__main -.-> n_app_player_py__run_player
```

## Functions

<a id="main"></a>

### `main`

`function` | [app/main.py:7](../../app/main.py#L7)

```python
def main(argv=None)
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `argv` |  | `None` |  |

*Calls:* [`run_live`](app.live.py.md#run_live), [`run_player`](app.player.py.md#run_player)

---
