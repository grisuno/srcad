# Second Brain

*Last synthesized: 2026-12-22 | 27 files | 5 concept pages | offline, zero tokens*

> Raw sources -> readmenator wiki -> links (Karpathy LLM Wiki Pattern, deterministic).
> Start here, then open one community page. Prefer grep over full reads.

## Vault Overview

The codebase centres on `rom.py`, `live.py`, `player.py`. Architecturally it is 3 layers, dominant utility (18 files) across 5 import-based communities. Recorded risk surface: 0 security findings and 0 dependency cycles.

Surprising tissue lives between app, srcad: formal, srcad: rom: 4 extracted cross-community imports and 9 inferred bridges. Follow `connections.json` sorted by strength before refactoring.

Open work clusters around documentation (48% file coverage), 0 security findings, 0 taint paths, and 5 suggested exploration questions in `queries.md`.

## Stats

| Metric | Value |
|--------|-------|
| Files | 27 |
| Symbols | 145 |
| Resolved imports | 32 |
| Languages | py, sh |
| Communities | 5 |
| Doc coverage | 48% (13/27 files) |
| Security findings | 0 |
| Estimated read cost | ~1690 tokens (chars/4, offline so $0) |

## Reading Order

1. Skim Stats and God Nodes below for blast radius.
2. Open the largest community page first, then follow Connections.
3. Use `queries.md` for the next question; log the answer there.

```
grep -rn '<keyword>' index.md community_*.md
readmenator query "<question>" --target conway
```

## Concept Wiki

- [app (8 files, cohesion 0.67)](./community_0_app.md)
- [srcad: formal (6 files, cohesion 0.71)](./community_1_srcad_formal.md)
- [srcad: rom (5 files, cohesion 0.50)](./community_2_srcad_rom.md)
- [srcad: discovery (3 files, cohesion 0.50)](./community_3_srcad_discovery.md)
- [orphans (5 files, cohesion 0.00)](./community_4_orphans.md)

## God Nodes

| File | Score |
|------|-------|
| `srcad/rom.py` | 14.6 |
| `app/live.py` | 12.4 |
| `app/player.py` | 10.7 |
| `srcad/__init__.py` | 10.0 |
| `srcad/replay.py` | 8.8 |

## Strongest Connections

- 0 -> 3: depends_on (strength 0.9, EXTRACTED)
- 0 -> 2: depends_on (strength 0.9, EXTRACTED)
- 3 -> 2: depends_on (strength 0.9, EXTRACTED)
- 2 -> 1: depends_on (strength 0.9, EXTRACTED)
- 0 -> 4: shares_context (strength 0.5, INFERRED)
- 1 -> 4: shares_context (strength 0.5, INFERRED)
- 2 -> 4: shares_context (strength 0.5, INFERRED)
- 3 -> 4: shares_context (strength 0.5, INFERRED)
- 0 -> 1: bridges (strength 0.4, INFERRED)
- 3 -> 1: bridges (strength 0.4, INFERRED)

## Navigation Tips

- Obsidian Graph View works: every community page links back here.
- `connections.json` is machine-readable for GraphRAG pipelines.
- `REPORT.md` states what was extracted vs inferred and current limits.
- Regenerate offline: `readmenator . --rebuild` (no network, no tokens).
