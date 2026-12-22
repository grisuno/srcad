# `discover`

> Source: [discover.py:1](../../discover.py#L1) | language `py` | coverage 0.0% | [API index](../index.md)

## Contents

- **Functions:** [`main`](#main)

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_discover_py__main(["main"])
    n_srcad_discovery_py__DiscoveryEngine___init__["discovery.DiscoveryEngine.__init__"]
    n_srcad_discovery_py__DiscoveryEngine_step["discovery.DiscoveryEngine.step"]
    n_srcad_discovery_py__EpisodicArchive_best["discovery.EpisodicArchive.best"]
    n_srcad_recorder_py__record_candidate["recorder.record_candidate"]
    n_discover_py__main -.-> n_srcad_discovery_py__DiscoveryEngine___init__
    n_discover_py__main -.-> n_srcad_discovery_py__DiscoveryEngine_step
    n_discover_py__main -.-> n_srcad_discovery_py__EpisodicArchive_best
    n_discover_py__main -.-> n_srcad_recorder_py__record_candidate
```

## Functions

<a id="main"></a>

### `main`

`function` | [discover.py:10](../../discover.py#L10)

```python
def main()
```

**Raises**

- `SystemExit`: (raised in the body, not documented)

*Calls:* [`DiscoveryEngine.__init__`](srcad.discovery.py.md#discoveryengine-__init__), [`DiscoveryEngine.step`](srcad.discovery.py.md#discoveryengine-step), [`EpisodicArchive.best`](srcad.discovery.py.md#episodicarchive-best), [`record_candidate`](srcad.recorder.py.md#record_candidate)

---
