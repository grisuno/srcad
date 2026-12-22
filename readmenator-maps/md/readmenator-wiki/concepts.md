# Concepts

Second-brain semantic layer: nouns map atomically to file sets (EXTRACTED); verbs aggregate structural edges (INFERRED).

| Concept | Files | Mentions | Top Files |
|---------|-------|----------|-----------|
| `srcad` | 10 | 12 | `srcad/__init__.py`, `srcad/conway.py`, `srcad/discovery.py`, `srcad/formal.py`, `srcad/functional.py` |
| `rom` | 6 | 12 | `app/player.py`, `srcad/recorder.py`, `srcad/replay.py`, `srcad/rom.py`, `tests/test_found.py` |
| `grid` | 6 | 9 | `app/renderer.py`, `srcad/conway.py`, `srcad/replay.py`, `srcad/rom.py`, `srcad/verifier.py` |
| `life` | 6 | 8 | `srcad/conway.py`, `srcad/formal.py`, `srcad/metrics.py`, `tests/test_conway.py`, `tests/test_formal.py` |
| `architecture` | 5 | 6 | `srcad/__init__.py`, `srcad/functional.py`, `srcad/rom.py`, `srcad/verifier.py`, `tests/test_functional.py` |
| `app` | 5 | 5 | `app/__init__.py`, `app/live.py`, `app/main.py`, `app/player.py`, `app/renderer.py` |
| `discovery` | 4 | 8 | `srcad/__init__.py`, `srcad/discovery.py`, `srcad/rom.py`, `tests/test_discovery.py` |
| `replay` | 4 | 6 | `app/player.py`, `srcad/replay.py`, `srcad/rom.py`, `tests/test_rom.py` |
| `run` | 4 | 5 | `app/live.py`, `app/player.py`, `srcad/replay.py`, `srcad/verifier.py` |
| `matches` | 3 | 5 | `srcad/functional.py`, `tests/test_conway.py`, `tests/test_formal.py` |
| `engine` | 3 | 4 | `srcad/conway.py`, `srcad/discovery.py`, `tests/test_discovery.py` |
| `seed` | 3 | 4 | `srcad/conway.py`, `srcad/rom.py`, `tests/test_functional.py` |
| `verify` | 3 | 4 | `srcad/rom.py`, `srcad/verifier.py`, `verify.py` |
| `batch` | 3 | 3 | `srcad/conway.py`, `srcad/metrics.py`, `tests/test_conway.py` |
| `block` | 3 | 3 | `srcad/metrics.py`, `tests/test_conway.py`, `tests/test_laws.py` |
| `glider` | 3 | 3 | `srcad/verifier.py`, `tests/test_conway.py`, `tests/test_verifier.py` |
| `parity3` | 3 | 3 | `srcad/formal.py`, `tests/test_formal.py`, `tests/test_laws.py` |
| `step` | 3 | 3 | `srcad/conway.py`, `srcad/discovery.py`, `srcad/formal.py` |
| `two` | 3 | 3 | `tests/test_conway.py`, `tests/test_formal.py`, `tests/test_laws.py` |
| `universe` | 3 | 3 | `app/live.py`, `app/renderer.py`, `srcad/verifier.py` |
| `functional` | 2 | 6 | `srcad/functional.py`, `tests/test_functional.py` |
| `conway` | 2 | 5 | `srcad/conway.py`, `tests/test_conway.py` |
| `metrics` | 2 | 5 | `srcad/metrics.py`, `srcad/rom.py` |
| `formal` | 2 | 4 | `srcad/formal.py`, `tests/test_formal.py` |
| `verifier` | 2 | 4 | `srcad/verifier.py`, `tests/test_verifier.py` |
| `color` | 2 | 3 | `app/player.py`, `app/renderer.py` |
| `empty` | 2 | 3 | `tests/test_functional.py`, `tests/test_laws.py` |
| `gate` | 2 | 3 | `srcad/formal.py`, `srcad/functional.py` |
| `nand` | 2 | 3 | `srcad/formal.py`, `tests/test_laws.py` |
| `numpy` | 2 | 3 | `srcad/conway.py`, `tests/test_formal.py` |
| `random` | 2 | 3 | `srcad/conway.py`, `tests/test_formal.py` |
| `save` | 2 | 3 | `app/live.py`, `srcad/replay.py` |
| `best` | 2 | 2 | `app/live.py`, `srcad/discovery.py` |
| `blinker` | 2 | 2 | `tests/test_conway.py`, `tests/test_laws.py` |
| `branching` | 2 | 2 | `app/player.py`, `srcad/replay.py` |
| `count` | 2 | 2 | `srcad/discovery.py`, `tests/test_laws.py` |
| `decode` | 2 | 2 | `srcad/verifier.py`, `tests/test_verifier.py` |
| `event` | 2 | 2 | `srcad/recorder.py`, `srcad/rom.py` |
| `evidence` | 2 | 2 | `srcad/replay.py`, `srcad/rom.py` |
| `flat` | 2 | 2 | `tests/test_formal.py`, `tests/test_laws.py` |
| `game` | 2 | 2 | `srcad/conway.py`, `srcad/metrics.py` |
| `inject` | 2 | 2 | `srcad/replay.py`, `srcad/verifier.py` |
| `integrity` | 2 | 2 | `srcad/rom.py`, `tests/test_rom.py` |
| `period` | 2 | 2 | `tests/test_conway.py`, `tests/test_laws.py` |
| `program` | 2 | 2 | `srcad/replay.py`, `srcad/verifier.py` |
| `pygame` | 2 | 2 | `app/player.py`, `app/renderer.py` |
| `region` | 2 | 2 | `srcad/verifier.py`, `tests/test_verifier.py` |
| `replayer` | 2 | 2 | `srcad/replay.py`, `srcad/verifier.py` |
| `resize` | 2 | 2 | `srcad/discovery.py`, `tests/test_discovery.py` |
| `roundtrip` | 2 | 2 | `tests/test_found.py`, `tests/test_rom.py` |

## Verb Edges

| Source | Verb | Target | Strength |
|--------|------|--------|----------|
| `rom` | `depends_on` | `srcad` | 1.00 |
| `rom` | `depends_on` | `grid` | 0.89 |
| `rom` | `depends_on` | `replay` | 0.89 |
| `rom` | `depends_on` | `architecture` | 0.78 |
| `rom` | `depends_on` | `evidence` | 0.78 |
| `replay` | `depends_on` | `grid` | 0.67 |
| `replay` | `depends_on` | `srcad` | 0.67 |
| `rom` | `depends_on` | `discovery` | 0.67 |
| `run` | `depends_on` | `srcad` | 0.67 |
| `app` | `depends_on` | `srcad` | 0.56 |
| `replay` | `depends_on` | `evidence` | 0.56 |
| `replay` | `depends_on` | `rom` | 0.56 |
| `rom` | `depends_on` | `event` | 0.56 |
| `rom` | `depends_on` | `integrity` | 0.56 |
| `rom` | `depends_on` | `metrics` | 0.56 |
| `rom` | `depends_on` | `seed` | 0.56 |
| `rom` | `depends_on` | `verify` | 0.56 |
| `roundtrip` | `depends_on` | `srcad` | 0.56 |
| `run` | `depends_on` | `grid` | 0.56 |
| `app` | `depends_on` | `grid` | 0.44 |
| `app` | `depends_on` | `rom` | 0.44 |
| `branching` | `depends_on` | `grid` | 0.44 |
| `life` | `depends_on` | `srcad` | 0.44 |
| `replay` | `depends_on` | `architecture` | 0.44 |
| `replay` | `depends_on` | `discovery` | 0.44 |
| `rom` | `depends_on` | `run` | 0.44 |
| `roundtrip` | `depends_on` | `architecture` | 0.44 |
| `roundtrip` | `depends_on` | `replay` | 0.44 |
| `roundtrip` | `depends_on` | `rom` | 0.44 |
| `run` | `depends_on` | `rom` | 0.44 |
| `save` | `depends_on` | `srcad` | 0.44 |
| `two` | `depends_on` | `srcad` | 0.44 |
| `verify` | `depends_on` | `srcad` | 0.44 |
| `app` | `depends_on` | `color` | 0.33 |
| `app` | `depends_on` | `pygame` | 0.33 |
| `app` | `depends_on` | `replay` | 0.33 |
| `app` | `depends_on` | `run` | 0.33 |
| `app` | `depends_on` | `universe` | 0.33 |
| `best` | `depends_on` | `srcad` | 0.33 |
| `branching` | `depends_on` | `evidence` | 0.33 |
| `branching` | `depends_on` | `replay` | 0.33 |
| `branching` | `depends_on` | `rom` | 0.33 |
| `branching` | `depends_on` | `srcad` | 0.33 |
| `color` | `depends_on` | `grid` | 0.33 |
| `flat` | `depends_on` | `srcad` | 0.33 |
| `integrity` | `depends_on` | `srcad` | 0.33 |
| `matches` | `depends_on` | `srcad` | 0.33 |
| `parity3` | `depends_on` | `srcad` | 0.33 |
| `pygame` | `depends_on` | `grid` | 0.33 |
| `replay` | `depends_on` | `event` | 0.33 |

## Dialectic Prompts

- Thesis: `app` centralizes 5 files; Antithesis: `color` pulls 2 files with 2 shared (Jaccard 0.40); Synthesis: should they merge, split by layer, or keep `depends_on` explicit?
- Thesis: `app` centralizes 5 files; Antithesis: `pygame` pulls 2 files with 2 shared (Jaccard 0.40); Synthesis: should they merge, split by layer, or keep `depends_on` explicit?
- Thesis: `app` centralizes 5 files; Antithesis: `universe` pulls 3 files with 2 shared (Jaccard 0.33); Synthesis: should they merge, split by layer, or keep `depends_on` explicit?
- Thesis: `architecture` centralizes 5 files; Antithesis: `functional` pulls 2 files with 2 shared (Jaccard 0.40); Synthesis: should they merge, split by layer, or keep `bridges` explicit?
- Thesis: `architecture` centralizes 5 files; Antithesis: `grid` pulls 6 files with 3 shared (Jaccard 0.38); Synthesis: should they merge, split by layer, or keep `bridges` explicit?
- Thesis: `architecture` centralizes 5 files; Antithesis: `seed` pulls 3 files with 2 shared (Jaccard 0.33); Synthesis: should they merge, split by layer, or keep `bridges` explicit?
- Thesis: `architecture` centralizes 5 files; Antithesis: `srcad` pulls 10 files with 4 shared (Jaccard 0.36); Synthesis: should they merge, split by layer, or keep `bridges` explicit?
- Thesis: `architecture` centralizes 5 files; Antithesis: `verify` pulls 3 files with 2 shared (Jaccard 0.33); Synthesis: should they merge, split by layer, or keep `bridges` explicit?
- Thesis: `batch` centralizes 3 files; Antithesis: `block` pulls 3 files with 2 shared (Jaccard 0.50); Synthesis: should they merge, split by layer, or keep `bridges` explicit?
- Thesis: `batch` centralizes 3 files; Antithesis: `conway` pulls 2 files with 2 shared (Jaccard 0.67); Synthesis: should they merge, split by layer, or keep `bridges` explicit?
