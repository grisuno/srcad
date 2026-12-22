# `verify`

> Source: [verify.py:1](../../verify.py#L1) | language `py` | coverage 0.0% | [API index](../index.md)

## Contents

- **Functions:** [`main`](#main)

## Call Graph

Solid arrows stay in this module, dashed arrows leave it.

```mermaid
flowchart LR
    n_verify_py__main(["main"])
    n_srcad_recorder_py__record_candidate["recorder.record_candidate"]
    n_srcad_replay_py__Replayer___init__["replay.Replayer.__init__"]
    n_srcad_rom_py__ROM___init__["rom.ROM.__init__"]
    n_srcad_verifier_py__glider_architecture["verifier.glider_architecture"]
    n_srcad_verifier_py__selftest["verifier.selftest"]
    n_srcad_verifier_py__verify_architecture["verifier.verify_architecture"]
    n_verify_py__main -.-> n_srcad_recorder_py__record_candidate
    n_verify_py__main -.-> n_srcad_replay_py__Replayer___init__
    n_verify_py__main -.-> n_srcad_rom_py__ROM___init__
    n_verify_py__main -.-> n_srcad_verifier_py__glider_architecture
    n_verify_py__main -.-> n_srcad_verifier_py__selftest
    n_verify_py__main -.-> n_srcad_verifier_py__verify_architecture
```

## Functions

<a id="main"></a>

### `main`

`function` | [verify.py:13](../../verify.py#L13)

```python
def main()
```

*Calls:* [`record_candidate`](srcad.recorder.py.md#record_candidate), [`Replayer.__init__`](srcad.replay.py.md#replayer-__init__), [`ROM.__init__`](srcad.rom.py.md#rom-__init__), [`glider_architecture`](srcad.verifier.py.md#glider_architecture), [`selftest`](srcad.verifier.py.md#selftest), [`verify_architecture`](srcad.verifier.py.md#verify_architecture)

---
