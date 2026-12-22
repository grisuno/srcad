# Project Memory

> Cross-session context for agents. Sections 1-6 are regenerated from the source tree with zero LLM tokens: declared rules are quoted verbatim with `file:line`, measured baselines come from the scan. Section 7 is written by agents and humans and is preserved across rebuilds.

Generated from 27 files at commit `3785557832dd`. Read this first, then `readmenator-wiki/index.md`, then `readmenator . ask "<question>"` for anything specific.

## 1. Purpose and domain

- What it is: architectures that emerge inside Conway's Game of Life and archiving them as (`README.md:4`)
- Domain vocabulary (term, files): `srcad` (10), `rom` (6), `grid` (6), `life` (6), `architecture` (5), `app` (5), `discovery` (4), `replay` (4), `run` (4), `matches` (3), `engine` (3), `seed` (3), `verify` (3), `batch` (3), `block` (3)
- Subsystem `app`: 8 files, core `app/renderer.py`: Shared pygame rendering helpers.
- Subsystem `srcad: formal`: 6 files, core `srcad/formal.py`: Pure-Python reference semantics, translatable to Lean by TestMe.
- Subsystem `srcad: rom`: 5 files, core `srcad/rom.py`: SRCAD Replay ROM (.srr): a zip container of scientific evidence.
- Subsystem `srcad: discovery`: 3 files, core `srcad/discovery.py`: Evolutionary discovery engine with episodic (MAP-Elites style) memory.
- Business rules that the code cannot show live in section 7: record them there.

## 2. Workflow

Detected commands:
- `python -m pytest -q` (pyproject.toml)
- `make help` (Makefile)
- `make run` (Makefile)
- `make run-big` (Makefile)
- `make train` (Makefile)
- `make train-big` (Makefile)
- `make play` (Makefile)
- `make ls` (Makefile)
- `make demo` (Makefile)
- `make verify` (Makefile)
- `make test` (Makefile)
- `make test-lean` (Makefile)

Session protocol:
1. Start: read this file, then `readmenator . fresh` (exit 1 means run `readmenator . --rebuild`).
2. Orient: `readmenator-wiki/index.md`; for a question use `readmenator . ask "<question>"` (local = entities + sources, `--global` = community reports).
3. Before editing a file: `grep -n '<file>' readmenator-agent/GOTCHAS.md readmenator-agent/SECURITY.md`.
4. After the change: run the tests above, then `readmenator . --rebuild` so the maps, wiki, and this file stay true.
5. End: record decisions, business rules, and gotchas with `readmenator . remember "<note>" --kind decision`.

## 3. Rules and constraints

Declared:
- **Zero Assumption** — No value is assumed. No constant, type, signature, (`CLAUDE.md:21`)
- **Evidence over Intuition** — Every behavioral claim — a constant, an offset, (`CLAUDE.md:29`)
- **Safe by Default** — The unsafe configuration must not be representable in (`CLAUDE.md:35`)
- **Non-Interference** — A component must not break what another component owns. (`CLAUDE.md:42`)
- **Traceability (Immutable Nomenclature)** — Names that encode provenance are (`CLAUDE.md:49`)
- **Extensible by Design** — Code is written for the 100th case, not just the (`CLAUDE.md:55`)
- Apply the full cycle of §3 **in order**: spec → red test → green code → (`CLAUDE.md:276`)
- **Zero Assumption.** When a constant or contract is uncertain, ask for (`CLAUDE.md:281`)
- **Fail closed.** When a safety guarantee (bounds, pointer, ownership, I/O (`CLAUDE.md:286`)
- **Non-Interference.** A component does not break what another owns. Verify the (`CLAUDE.md:290`)
- **Immutable nomenclature.** Keep provenance-encoding names as they are. Do not (`CLAUDE.md:293`)
- Be honest about what is not verified: code that could not be exercised here (`CLAUDE.md:296`)
- Verify that every symbol, flag, and constant exists before recommending it (`CLAUDE.md:300`)
- New commands go in the **build file** (single source of truth), not in stray (`CLAUDE.md:304`)
- **Boyscout mode:** extinguishing technical debt and security failures is never (`CLAUDE.md:307`)
- **Lateral thinking** when the environment demands it (missing dependency, (`CLAUDE.md:312`)
- When unsure between two approaches, prefer the one with the smaller blast (`CLAUDE.md:316`)

Measured baseline:
- Security findings at medium or above: 0 (see `readmenator-agent/SECURITY.md`); do not add new ones.
- Dependency cycles: 0; layer violations: 0 (see `readmenator-agent/GOTCHAS.md`).

## 4. Style norms

Declared:
- **Language and stack:** Python 3.14 (Kali) con numpy para el autómata, pygame (`CLAUDE.md:73`)
- **Identifiers and strings in code: English.** Comments explain a non-obvious (`CLAUDE.md:78`)
- **Naming:** consistent prefix or namespace per module. No global mutable state (`CLAUDE.md:81`)
- **Formatting:** whatever the project's formatter enforces, enforced (`CLAUDE.md:84`)
- **Headers / interface definitions:** document the contract — inputs, outputs, (`CLAUDE.md:86`)

Measured baseline:
- py: 26 files, 145 symbols; docstrings on 2% of symbols; functions snake_case (100%); types PascalCase (100%); median file 69 lines, max 322.
- sh: 1 files, 0 symbols; median file 7 lines, max 7.
- Tests: 8 files under tests; follow the existing naming (e.g. `test_conway.py`).

## 5. Minimum deliverables

Declared:
- none declared in instruction files (add them to AGENTS.md or record them in section 7)

Measured baseline:
- Tests pass: `python -m pytest -q`.
- Docstring coverage stays at or above 2%.
- No new security findings at medium or above (current: 0).
- No new dependency cycles (current: 0).
- Files stay under 300 lines where possible (`readmenator . lint`).
- Docs refreshed: `readmenator . --rebuild`, and decisions recorded in section 7.

## 6. Risks to respect

- God nodes (changes ripple widely): `srcad/rom.py`, `app/live.py`, `app/player.py`, `srcad/__init__.py`, `srcad/replay.py`
- Hotspots (complex and central): `srcad/rom.py`, `app/live.py`, `app/player.py`, `srcad/discovery.py`, `verify.py`
- Full blast radius: `readmenator-agent/GOTCHAS.md`; findings: `readmenator-agent/SECURITY.md`.

## 7. Session log (preserved across rebuilds)

Append with `readmenator . remember "<note>" --kind <kind>` (kinds: business, decision, rule, workflow, style, deliverable, gotcha, todo, note) or the MCP tool `readmenator.remember`. Record business rules, decisions and their reasons, workflow changes, and anything the next session must not rediscover.

<!-- readmenator:memory:notes:begin -->
<!-- readmenator:memory:notes:end -->
