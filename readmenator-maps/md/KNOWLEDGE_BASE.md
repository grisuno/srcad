# Polyglot Codebase Knowledge Graph

> Generated offline by **readmenator**. 27 files, 145 symbols, 93 imports. Supports C, C++, Python, Go, Rust, JS/TS, Java, C#, Shell, PHP, Dart, GDScript, Nim, ASM, Ruby, Swift, Kotlin, Scala, Lua, Elixir.
> No LLMs. No tokens. Pure static analysis. See more [here](https://github.com/grisuno/ReadMenator)

**Start here:** Statistics Dashboard for scope, God Nodes for blast radius, Architecture Reference for per-file API. Agents: prefer `readmenator-agent/INDEX.md` + `SYMBOLS.md`.

**Wiki:** prefer `readmenator-wiki/index.md` for progressive disclosure: one synthesis page per community, `connections.json` with EXTRACTED vs INFERRED confidence, `queries.md` log, `REPORT.md` audit.

**Confidence:** EXTRACTED = parsed from source, INFERRED = heuristic bridge, AMBIGUOUS = reported, never hidden. See `readmenator-wiki/REPORT.md`.

**Total Files Parsed:** 27 | **Total Symbols Extracted:** 145 | **Total Imports:** 93
 | **Resolved Imports:** 32

<!-- ranking_model: v1.0 | weights: {ppr:0.45,auth:0.2,test:0.15,doc:0.1,fresh:0.1} | alpha:0.85 | commit:3785557 | date:2026-07-18 -->


## Table of Contents

1. [Statistics Dashboard](#statistics-dashboard)
2. [Architectural Layers](#architectural-layers)
3. [Architecture Overview](#architecture-overview)
4. [Execution Flows](#execution-flows)
5. [Ranked Context](#ranked-context)
6. [God Nodes](#god-nodes)
7. [Community Analysis](#community-analysis)
8. [Surprising Connections](#surprising-connections)
9. [Suggested Questions](#suggested-questions)
10. [Force-Graph Explorer](#force-graph-explorer)
11. [Corpus Analytics](#corpus-analytics)
12. [Hotspot Analysis](#hotspot-analysis)
13. [Change Impact Analysis](#change-impact-analysis)
14. [Suggested Linting Rules](#suggested-linting-rules)
15. [Concept Graph](#concept-graph)
16. [Orphans](#orphans)
17. [Query Recipes](#query-recipes)
18. [Structural Knowledge Map](#structural-knowledge-map)
19. [UML Class Diagram](#uml-class-diagram)
20. [Code Property Graph](#code-property-graph)
21. [Architecture Reference](#architecture-reference)
    - [PY (26 files)](#py-26-files)
    - [SH (1 files)](#sh-1-files)

---

## Statistics Dashboard

| Metric | Value |
|--------|-------|
| Total Files | 27 |
| Total Symbols | 145 |
| Total Imports | 93 |
| Call Edges | 1110 |
| Inheritance Edges | 0 |
| Languages | 2 |
| Avg Symbols/File | 5.4 |
| Avg Imports/File | 3.4 |
| Resolved Imports | 32 |

### Top Files by Import Count (Fan-Out)

| File | Imports | Symbols | Language |
|------|---------|---------|----------|
| `live.py` | 9 | 4 | py |
| `rom.py` | 9 | 26 | py |
| `player.py` | 8 | 7 | py |
| `verify.py` | 8 | 1 | py |
| `discover.py` | 6 | 1 | py |
| `test_found.py` | 6 | 2 | py |
| `recorder.py` | 5 | 4 | py |
| `replay.py` | 5 | 8 | py |
| `discovery.py` | 4 | 19 | py |
| `test_rom.py` | 4 | 2 | py |

---

## Architectural Layers

Auto-detected from path patterns, naming conventions, and imported frameworks.

| Layer | Files |
|-------|-------|
| utility | 18 |
| testing | 8 |
| presentation | 1 |

### utility

- `__init__.py` (py, 0 symbols)
- `live.py` (py, 4 symbols)
- `main.py` (py, 1 symbols)
- `player.py` (py, 7 symbols)
- `discover.py` (py, 1 symbols)
- `install.sh` (sh, 0 symbols)
- `play.py` (py, 0 symbols)
- `__init__.py` (py, 0 symbols)
- `conway.py` (py, 6 symbols)
- `discovery.py` (py, 19 symbols)
- `formal.py` (py, 7 symbols)
- `functional.py` (py, 5 symbols)
- `metrics.py` (py, 7 symbols)
- `recorder.py` (py, 4 symbols)
- `replay.py` (py, 8 symbols)
- *... and 3 more*

### presentation

- `renderer.py` (py, 9 symbols)

### testing

- `test_conway.py` (py, 5 symbols)
- `test_discovery.py` (py, 2 symbols)
- `test_formal.py` (py, 4 symbols)
- `test_found.py` (py, 2 symbols)
- `test_functional.py` (py, 2 symbols)
- `test_laws.py` (py, 9 symbols)
- `test_rom.py` (py, 2 symbols)
- `test_verifier.py` (py, 3 symbols)

---

## Architecture Overview

7 components stacked in 4 dependency tiers (weighted Eades-Lin-Smyth ordering: arrows point from dependent to dependency, top to bottom). Labels are import counts, thick arrows the top quartile; 1 transitively implied edges are omitted. Dashed red arrows are upward dependencies: the smallest set of imports that closes every cycle and breaks the layering. Cyan components hold entry points. Interactive version: `readmenator-apidocs/index.html#/flows`.

```mermaid
flowchart TB
    classDef default fill:#111827,stroke:#38bdf8,color:#e5e7eb;
    classDef entry fill:#0e7490,stroke:#22d3ee,color:#ecfeff,stroke-width:2px;
    subgraph lane_0["Tier 1 - entry / orchestration"]
        direction LR
        n_c0["app<br/>6 files, 26 symbols<br/>Core / utility"]:::entry
        n_d_srcad["srcad<br/>3 files, 24 symbols<br/>Core / utility"]:::default
        n_d_app["app<br/>1 files, 0 symbols<br/>Core / utility"]:::default
        n_d__root_["(root)<br/>1 files, 0 symbols<br/>Core / utility"]:::default
    end
    subgraph lane_1["Tier 2"]
        direction LR
        n_c3["srcad: discovery<br/>2 files, 20 symbols<br/>Core / utility"]:::default
    end
    subgraph lane_2["Tier 3"]
        direction LR
        n_c2["srcad: rom<br/>4 files, 39 symbols<br/>Core / utility"]:::default
    end
    subgraph lane_3["Tier 4 - foundation"]
        direction LR
        n_c1["srcad: formal<br/>2 files, 7 symbols<br/>Core / utility"]:::default
    end
    n_c0 -->|"1"| n_c3
    n_c2 -->|"1"| n_c1
    n_c3 -->|"1"| n_c2
    n_c0 ~~~ n_c3
    n_c3 ~~~ n_c2
    n_c2 ~~~ n_c1
```

---

## Execution Flows

Entry points are scored from `__main__` guards, `main` functions, entry-style names and files, and call-graph sources. Each flow walks resolved calls in call-site order (depth <= 4, <= 40 steps); numbers give the call order, dashed arrows revisit an already expanded callee, red arrows are recursion. Interactive version with zoom and per-node docs: `readmenator-apidocs/index.html#/flows`.

### `main.main`

`app/main.py:7`, score 9: entry-style name `main`; defined in entry file `main.py`; called from the `__main__` guard.

Control flow:

```mermaid
flowchart TB
    classDef decision fill:#1e1b4b,stroke:#a78bfa,color:#ede9fe;
    classDef default fill:#111827,stroke:#38bdf8,color:#e5e7eb;
    classDef entry fill:#0e7490,stroke:#22d3ee,color:#ecfeff,stroke-width:2px;
    n_s1(["start main.main"]):::entry
    n_s2{"args.live or not args.rom?"}:::decision
    n_s3(["return after run_live()"]):::entry
    n_s4{"not roms?"}:::decision
    n_s5{"len(roms) #gt; 1?"}:::decision
    n_s6["run_player()"]:::default
    n_s7(["end"]):::entry
    n_s1 --> n_s2
    n_s2 -->|"yes"| n_s3
    n_s2 -->|"no"| n_s4
    n_s4 -->|"yes"| n_s5
    n_s4 -->|"no"| n_s5
    n_s5 -->|"yes"| n_s6
    n_s5 -->|"no"| n_s6
    n_s6 --> n_s7
```

Call tree:

```mermaid
flowchart LR
    classDef entry fill:#0e7490,stroke:#22d3ee,color:#ecfeff,stroke-width:2px;
    classDef external fill:#1a1530,stroke:#a78bfa,color:#ede9fe;
    n_app_main_py__main["main.main<br/>main.py:7"]:::entry
    n_app_live_py__run_live["live.run_live<br/>live.py:104"]:::external
    n_srcad_discovery_py__DiscoveryEngine["discovery.DiscoveryEngine<br/>discovery.py:60"]:::external
    n_app_renderer_py__UniverseView["renderer.UniverseView<br/>renderer.py:71"]:::external
    n_srcad_functional_py__FunctionalProbe["functional.FunctionalProbe<br/>functional.py:10"]:::external
    n_app_live_py__cycle_preset["live.cycle_preset<br/>live.py:30"]:::external
    n_srcad_discovery_py__resize["discovery.DiscoveryEngine.resize<br/>discovery.py:228"]:::external
    n_srcad_conway_py__batch_random["conway.batch_random<br/>conway.py:37"]:::external
    n_srcad_discovery_py___fingerprints["discovery.DiscoveryEngine._fingerprints<br/>discovery.py:108"]:::external
    n_app_live_py___save_best["live._save_best<br/>live.py:42"]:::external
    n_srcad_discovery_py__best["discovery.EpisodicArchive.best<br/>discovery.py:48"]:::external
    n_srcad_recorder_py__record_candidate["recorder.record_candidate<br/>recorder.py:69"]:::external
    n_srcad_rom_py__ROMWriter["rom.ROMWriter<br/>rom.py:38"]:::external
    n_srcad_rom_py__set_seed["rom.ROMWriter.set_seed<br/>rom.py:52"]:::external
    n_srcad_rom_py__add_checkpoint["rom.ROMWriter.add_checkpoint<br/>rom.py:55"]:::external
    n_srcad_recorder_py__BasicEventDetector["recorder.BasicEventDetector<br/>recorder.py:18"]:::external
    n_srcad_metrics_py__summarize["metrics.summarize<br/>metrics.py:74"]:::external
    n_srcad_rom_py__add_metrics["rom.ROMWriter.add_metrics<br/>rom.py:60"]:::external
    n_srcad_rom_py__add_event["rom.ROMWriter.add_event<br/>rom.py:71"]:::external
    n_srcad_rom_py__set_discovery["rom.ROMWriter.set_discovery<br/>rom.py:80"]:::external
    n_srcad_rom_py__set_architecture["rom.ROMWriter.set_architecture<br/>rom.py:74"]:::external
    n_srcad_rom_py__set_validation["rom.ROMWriter.set_validation<br/>rom.py:77"]:::external
    n_srcad_rom_py__close["rom.ROMWriter.close<br/>rom.py:83"]:::external
    n_srcad_discovery_py__step["discovery.DiscoveryEngine.step<br/>discovery.py:121"]:::external
    n_srcad_metrics_py___as_batch["metrics._as_batch<br/>metrics.py:8"]:::external
    n_srcad_metrics_py__alive_fraction["metrics.alive_fraction<br/>metrics.py:13"]:::external
    n_srcad_metrics_py__block_entropy["metrics.block_entropy<br/>metrics.py:23"]:::external
    n_srcad_metrics_py__spatial_coherence["metrics.spatial_coherence<br/>metrics.py:37"]:::external
    n_srcad_metrics_py__change_fraction["metrics.change_fraction<br/>metrics.py:17"]:::external
    n_srcad_metrics_py__crystallization["metrics.crystallization<br/>metrics.py:48"]:::external
    n_srcad_discovery_py___complete["discovery.DiscoveryEngine._complete<br/>discovery.py:136"]:::external
    n_srcad_discovery_py__offer["discovery.EpisodicArchive.offer<br/>discovery.py:28"]:::external
    n_srcad_discovery_py___breed["discovery.DiscoveryEngine._breed<br/>discovery.py:171"]:::external
    n_app_live_py___save_finding["live._save_finding<br/>live.py:72"]:::external
    n_app_renderer_py__compose["renderer.UniverseView.compose<br/>renderer.py:72"]:::external
    n_app_renderer_py__layout["renderer.layout<br/>renderer.py:27"]:::external
    n_app_renderer_py__fingerprint_color["renderer.fingerprint_color<br/>renderer.py:45"]:::external
    n_app_renderer_py__score_color["renderer.score_color<br/>renderer.py:34"]:::external
    n_app_main_py__main -->|"1"| n_app_live_py__run_live
    n_app_live_py__run_live -->|"1"| n_srcad_discovery_py__DiscoveryEngine
    n_app_live_py__run_live -->|"2"| n_app_renderer_py__UniverseView
    n_app_live_py__run_live -->|"3"| n_srcad_functional_py__FunctionalProbe
    n_app_live_py__run_live -->|"4"| n_app_live_py__cycle_preset
    n_app_live_py__run_live -->|"5"| n_srcad_discovery_py__resize
    n_srcad_discovery_py__resize -->|"1"| n_srcad_conway_py__batch_random
    n_srcad_discovery_py__resize -->|"2"| n_srcad_discovery_py___fingerprints
    n_app_live_py__run_live -->|"6"| n_app_live_py___save_best
    n_app_live_py___save_best -->|"1"| n_srcad_discovery_py__best
    n_app_live_py___save_best -->|"2"| n_srcad_recorder_py__record_candidate
    n_srcad_recorder_py__record_candidate -->|"1"| n_srcad_rom_py__ROMWriter
    n_srcad_recorder_py__record_candidate -->|"2"| n_srcad_rom_py__set_seed
    n_srcad_recorder_py__record_candidate -->|"3"| n_srcad_rom_py__add_checkpoint
    n_srcad_recorder_py__record_candidate -->|"4"| n_srcad_recorder_py__BasicEventDetector
    n_srcad_recorder_py__record_candidate -->|"5"| n_srcad_metrics_py__summarize
    n_srcad_recorder_py__record_candidate -->|"6"| n_srcad_rom_py__add_metrics
    n_srcad_recorder_py__record_candidate -->|"7"| n_srcad_rom_py__add_event
    n_srcad_recorder_py__record_candidate -->|"8"| n_srcad_rom_py__set_discovery
    n_srcad_recorder_py__record_candidate -->|"9"| n_srcad_rom_py__set_architecture
    n_srcad_recorder_py__record_candidate -->|"10"| n_srcad_rom_py__set_validation
    n_srcad_recorder_py__record_candidate -->|"11"| n_srcad_rom_py__close
    n_app_live_py__run_live -->|"7"| n_srcad_discovery_py__step
    n_srcad_discovery_py__step -->|"1"| n_srcad_metrics_py__summarize
    n_srcad_metrics_py__summarize -->|"1"| n_srcad_metrics_py___as_batch
    n_srcad_metrics_py__summarize -->|"2"| n_srcad_metrics_py__alive_fraction
    n_srcad_metrics_py__summarize -->|"3"| n_srcad_metrics_py__block_entropy
    n_srcad_metrics_py__summarize -->|"4"| n_srcad_metrics_py__spatial_coherence
    n_srcad_metrics_py__summarize -->|"5"| n_srcad_metrics_py__change_fraction
    n_srcad_metrics_py__summarize -->|"6"| n_srcad_metrics_py__crystallization
    n_srcad_discovery_py__step -->|"2"| n_srcad_discovery_py___complete
    n_srcad_discovery_py___complete -->|"1"| n_srcad_metrics_py__crystallization
    n_srcad_discovery_py___complete -->|"2"| n_srcad_discovery_py__offer
    n_srcad_discovery_py___complete -->|"3"| n_srcad_discovery_py___breed
    n_app_live_py__run_live -->|"8"| n_app_live_py___save_finding
    n_app_live_py___save_finding -.-> n_srcad_recorder_py__record_candidate
    n_app_live_py__run_live -->|"9"| n_app_renderer_py__compose
    n_app_renderer_py__compose -->|"1"| n_app_renderer_py__layout
    n_app_live_py__run_live -->|"10"| n_app_renderer_py__fingerprint_color
    n_app_live_py__run_live -->|"11"| n_app_renderer_py__score_color
```

Cross-file sequence:

```mermaid
sequenceDiagram
    autonumber
    participant p_app_main_py as main.py
    participant p_app_live_py as live.py
    participant p_srcad_discovery_py as discovery.py
    participant p_app_renderer_py as renderer.py
    participant p_srcad_functional_py as functional.py
    participant p_srcad_conway_py as conway.py
    participant p_srcad_recorder_py as recorder.py
    participant p_srcad_rom_py as rom.py
    participant p_srcad_metrics_py as metrics.py
    p_app_main_py->>p_app_live_py: run_live()
    p_app_live_py->>p_srcad_discovery_py: DiscoveryEngine()
    p_app_live_py->>p_app_renderer_py: UniverseView()
    p_app_live_py->>p_srcad_functional_py: FunctionalProbe()
    p_app_live_py->>p_srcad_discovery_py: DiscoveryEngine.resize()
    p_srcad_discovery_py->>p_srcad_conway_py: batch_random()
    p_app_live_py->>p_srcad_discovery_py: EpisodicArchive.best()
    p_app_live_py->>p_srcad_recorder_py: record_candidate()
    p_srcad_recorder_py->>p_srcad_rom_py: ROMWriter()
    p_srcad_recorder_py->>p_srcad_rom_py: ROMWriter.set_seed()
    p_srcad_recorder_py->>p_srcad_rom_py: ROMWriter.add_checkpoint()
    p_srcad_recorder_py->>p_srcad_metrics_py: summarize()
    p_srcad_recorder_py->>p_srcad_rom_py: ROMWriter.add_metrics()
    p_srcad_recorder_py->>p_srcad_rom_py: ROMWriter.add_event()
    p_srcad_recorder_py->>p_srcad_rom_py: ROMWriter.set_discovery()
    p_srcad_recorder_py->>p_srcad_rom_py: ROMWriter.set_architecture()
    p_srcad_recorder_py->>p_srcad_rom_py: ROMWriter.set_validation()
    p_srcad_recorder_py->>p_srcad_rom_py: ROMWriter.close()
    p_app_live_py->>p_srcad_discovery_py: DiscoveryEngine.step()
    p_srcad_discovery_py->>p_srcad_metrics_py: summarize()
    p_srcad_discovery_py->>p_srcad_metrics_py: crystallization()
    p_app_live_py->>p_app_renderer_py: UniverseView.compose()
    p_app_live_py->>p_app_renderer_py: fingerprint_color()
    p_app_live_py->>p_app_renderer_py: score_color()
```

### `discover (__main__)`

`discover.py:95`, score 8: `if __name__ == "__main__"` guard.

Call tree:

```mermaid
flowchart LR
    classDef default fill:#111827,stroke:#38bdf8,color:#e5e7eb;
    classDef entry fill:#0e7490,stroke:#22d3ee,color:#ecfeff,stroke-width:2px;
    classDef external fill:#1a1530,stroke:#a78bfa,color:#ede9fe;
    n_discover_py___main_["discover (__main__)<br/>discover.py"]:::entry
    n_discover_py__main["discover.main<br/>discover.py:10"]:::default
    n_srcad_discovery_py__DiscoveryEngine["discovery.DiscoveryEngine<br/>discovery.py:60"]:::external
    n_srcad_discovery_py__step["discovery.DiscoveryEngine.step<br/>discovery.py:121"]:::external
    n_srcad_metrics_py__summarize["metrics.summarize<br/>metrics.py:74"]:::external
    n_srcad_metrics_py___as_batch["metrics._as_batch<br/>metrics.py:8"]:::external
    n_srcad_metrics_py__alive_fraction["metrics.alive_fraction<br/>metrics.py:13"]:::external
    n_srcad_metrics_py__block_entropy["metrics.block_entropy<br/>metrics.py:23"]:::external
    n_srcad_metrics_py__spatial_coherence["metrics.spatial_coherence<br/>metrics.py:37"]:::external
    n_srcad_metrics_py__change_fraction["metrics.change_fraction<br/>metrics.py:17"]:::external
    n_srcad_metrics_py__crystallization["metrics.crystallization<br/>metrics.py:48"]:::external
    n_srcad_discovery_py___complete["discovery.DiscoveryEngine._complete<br/>discovery.py:136"]:::external
    n_srcad_discovery_py__offer["discovery.EpisodicArchive.offer<br/>discovery.py:28"]:::external
    n_srcad_discovery_py___breed["discovery.DiscoveryEngine._breed<br/>discovery.py:171"]:::external
    n_srcad_discovery_py__best["discovery.EpisodicArchive.best<br/>discovery.py:48"]:::external
    n_srcad_recorder_py__record_candidate["recorder.record_candidate<br/>recorder.py:69"]:::external
    n_srcad_rom_py__ROMWriter["rom.ROMWriter<br/>rom.py:38"]:::external
    n_srcad_rom_py__set_seed["rom.ROMWriter.set_seed<br/>rom.py:52"]:::external
    n_srcad_rom_py__pack_grid["rom.pack_grid<br/>rom.py:23"]:::external
    n_srcad_rom_py__add_checkpoint["rom.ROMWriter.add_checkpoint<br/>rom.py:55"]:::external
    n_srcad_recorder_py__BasicEventDetector["recorder.BasicEventDetector<br/>recorder.py:18"]:::external
    n_srcad_rom_py__add_metrics["rom.ROMWriter.add_metrics<br/>rom.py:60"]:::external
    n_srcad_rom_py__add_event["rom.ROMWriter.add_event<br/>rom.py:71"]:::external
    n_srcad_rom_py__set_discovery["rom.ROMWriter.set_discovery<br/>rom.py:80"]:::external
    n_srcad_rom_py__set_architecture["rom.ROMWriter.set_architecture<br/>rom.py:74"]:::external
    n_srcad_rom_py__set_validation["rom.ROMWriter.set_validation<br/>rom.py:77"]:::external
    n_srcad_rom_py__close["rom.ROMWriter.close<br/>rom.py:83"]:::external
    n_srcad_rom_py___sha["rom._sha<br/>rom.py:19"]:::external
    n_srcad_rom_py___json_bytes["rom._json_bytes<br/>rom.py:34"]:::external
    n_discover_py___main_ -->|"1"| n_discover_py__main
    n_discover_py__main -->|"1"| n_srcad_discovery_py__DiscoveryEngine
    n_discover_py__main -->|"2"| n_srcad_discovery_py__step
    n_srcad_discovery_py__step -->|"1"| n_srcad_metrics_py__summarize
    n_srcad_metrics_py__summarize -->|"1"| n_srcad_metrics_py___as_batch
    n_srcad_metrics_py__summarize -->|"2"| n_srcad_metrics_py__alive_fraction
    n_srcad_metrics_py__summarize -->|"3"| n_srcad_metrics_py__block_entropy
    n_srcad_metrics_py__summarize -->|"4"| n_srcad_metrics_py__spatial_coherence
    n_srcad_metrics_py__summarize -->|"5"| n_srcad_metrics_py__change_fraction
    n_srcad_metrics_py__summarize -->|"6"| n_srcad_metrics_py__crystallization
    n_srcad_discovery_py__step -->|"2"| n_srcad_discovery_py___complete
    n_srcad_discovery_py___complete -->|"1"| n_srcad_metrics_py__crystallization
    n_srcad_discovery_py___complete -->|"2"| n_srcad_discovery_py__offer
    n_srcad_discovery_py___complete -->|"3"| n_srcad_discovery_py___breed
    n_discover_py__main -->|"3"| n_srcad_discovery_py__best
    n_discover_py__main -->|"4"| n_srcad_recorder_py__record_candidate
    n_srcad_recorder_py__record_candidate -->|"1"| n_srcad_rom_py__ROMWriter
    n_srcad_recorder_py__record_candidate -->|"2"| n_srcad_rom_py__set_seed
    n_srcad_rom_py__set_seed -->|"1"| n_srcad_rom_py__pack_grid
    n_srcad_recorder_py__record_candidate -->|"3"| n_srcad_rom_py__add_checkpoint
    n_srcad_rom_py__add_checkpoint -->|"1"| n_srcad_rom_py__pack_grid
    n_srcad_recorder_py__record_candidate -->|"4"| n_srcad_recorder_py__BasicEventDetector
    n_srcad_recorder_py__record_candidate -.-> n_srcad_metrics_py__summarize
    n_srcad_recorder_py__record_candidate -->|"5"| n_srcad_rom_py__add_metrics
    n_srcad_recorder_py__record_candidate -->|"6"| n_srcad_rom_py__add_event
    n_srcad_recorder_py__record_candidate -->|"7"| n_srcad_rom_py__set_discovery
    n_srcad_recorder_py__record_candidate -->|"8"| n_srcad_rom_py__set_architecture
    n_srcad_recorder_py__record_candidate -->|"9"| n_srcad_rom_py__set_validation
    n_srcad_recorder_py__record_candidate -->|"10"| n_srcad_rom_py__close
    n_srcad_rom_py__close -->|"1"| n_srcad_rom_py___sha
    n_srcad_rom_py__close -->|"2"| n_srcad_rom_py___json_bytes
```

Cross-file sequence:

```mermaid
sequenceDiagram
    autonumber
    participant p_discover_py as discover.py
    participant p_srcad_discovery_py as discovery.py
    participant p_srcad_metrics_py as metrics.py
    participant p_srcad_recorder_py as recorder.py
    participant p_srcad_rom_py as rom.py
    p_discover_py->>p_srcad_discovery_py: DiscoveryEngine()
    p_discover_py->>p_srcad_discovery_py: DiscoveryEngine.step()
    p_srcad_discovery_py->>p_srcad_metrics_py: summarize()
    p_srcad_discovery_py->>p_srcad_metrics_py: crystallization()
    p_discover_py->>p_srcad_discovery_py: EpisodicArchive.best()
    p_discover_py->>p_srcad_recorder_py: record_candidate()
    p_srcad_recorder_py->>p_srcad_rom_py: ROMWriter()
    p_srcad_recorder_py->>p_srcad_rom_py: ROMWriter.set_seed()
    p_srcad_recorder_py->>p_srcad_rom_py: ROMWriter.add_checkpoint()
    p_srcad_recorder_py->>p_srcad_rom_py: ROMWriter.add_metrics()
    p_srcad_recorder_py->>p_srcad_rom_py: ROMWriter.add_event()
    p_srcad_recorder_py->>p_srcad_rom_py: ROMWriter.set_discovery()
    p_srcad_recorder_py->>p_srcad_rom_py: ROMWriter.set_architecture()
    p_srcad_recorder_py->>p_srcad_rom_py: ROMWriter.set_validation()
    p_srcad_recorder_py->>p_srcad_rom_py: ROMWriter.close()
```

### `verify (__main__)`

`verify.py:83`, score 8: `if __name__ == "__main__"` guard.

Call tree:

```mermaid
flowchart LR
    classDef default fill:#111827,stroke:#38bdf8,color:#e5e7eb;
    classDef entry fill:#0e7490,stroke:#22d3ee,color:#ecfeff,stroke-width:2px;
    classDef external fill:#1a1530,stroke:#a78bfa,color:#ede9fe;
    n_verify_py___main_["verify (__main__)<br/>verify.py"]:::entry
    n_verify_py__main["verify.main<br/>verify.py:13"]:::default
    n_srcad_verifier_py__glider_architecture["verifier.glider_architecture<br/>verifier.py:133"]:::external
    n_srcad_conway_py__evolve["conway.evolve<br/>conway.py:25"]:::external
    n_srcad_conway_py__step["conway.step<br/>Advance one generation.<br/>conway.py:8"]:::external
    n_srcad_recorder_py__record_candidate["recorder.record_candidate<br/>recorder.py:69"]:::external
    n_srcad_rom_py__ROMWriter["rom.ROMWriter<br/>rom.py:38"]:::external
    n_srcad_rom_py__set_seed["rom.ROMWriter.set_seed<br/>rom.py:52"]:::external
    n_srcad_rom_py__pack_grid["rom.pack_grid<br/>rom.py:23"]:::external
    n_srcad_rom_py__add_checkpoint["rom.ROMWriter.add_checkpoint<br/>rom.py:55"]:::external
    n_srcad_recorder_py__BasicEventDetector["recorder.BasicEventDetector<br/>recorder.py:18"]:::external
    n_srcad_metrics_py__summarize["metrics.summarize<br/>metrics.py:74"]:::external
    n_srcad_metrics_py___as_batch["metrics._as_batch<br/>metrics.py:8"]:::external
    n_srcad_metrics_py__alive_fraction["metrics.alive_fraction<br/>metrics.py:13"]:::external
    n_srcad_metrics_py__block_entropy["metrics.block_entropy<br/>metrics.py:23"]:::external
    n_srcad_metrics_py__spatial_coherence["metrics.spatial_coherence<br/>metrics.py:37"]:::external
    n_srcad_metrics_py__change_fraction["metrics.change_fraction<br/>metrics.py:17"]:::external
    n_srcad_metrics_py__crystallization["metrics.crystallization<br/>metrics.py:48"]:::external
    n_srcad_rom_py__add_metrics["rom.ROMWriter.add_metrics<br/>rom.py:60"]:::external
    n_srcad_rom_py__add_event["rom.ROMWriter.add_event<br/>rom.py:71"]:::external
    n_srcad_rom_py__set_discovery["rom.ROMWriter.set_discovery<br/>rom.py:80"]:::external
    n_srcad_rom_py__set_architecture["rom.ROMWriter.set_architecture<br/>rom.py:74"]:::external
    n_srcad_rom_py__set_validation["rom.ROMWriter.set_validation<br/>rom.py:77"]:::external
    n_srcad_rom_py__close["rom.ROMWriter.close<br/>rom.py:83"]:::external
    n_srcad_rom_py___sha["rom._sha<br/>rom.py:19"]:::external
    n_srcad_rom_py___json_bytes["rom._json_bytes<br/>rom.py:34"]:::external
    n_srcad_verifier_py__selftest["verifier.selftest<br/>verifier.py:157"]:::external
    n_srcad_verifier_py__GridReplayer["verifier.GridReplayer<br/>verifier.py:24"]:::external
    n_srcad_verifier_py__run_program["verifier.run_program<br/>verifier.py:64"]:::external
    n_srcad_verifier_py__inject_bits["verifier.inject_bits<br/>verifier.py:49"]:::external
    n_srcad_verifier_py__decode_region["verifier.decode_region<br/>verifier.py:34"]:::external
    n_srcad_rom_py__ROM["rom.ROM<br/>rom.py:141"]:::external
    n_srcad_verifier_py__verify_architecture["verifier.verify_architecture<br/>verifier.py:117"]:::external
    n_srcad_verifier_py__truth_table["verifier.truth_table<br/>verifier.py:109"]:::external
    n_srcad_replay_py__Replayer["replay.Replayer<br/>replay.py:14"]:::external
    n_verify_py___main_ -->|"1"| n_verify_py__main
    n_verify_py__main -->|"1"| n_srcad_verifier_py__glider_architecture
    n_srcad_verifier_py__glider_architecture -->|"1"| n_srcad_conway_py__evolve
    n_srcad_conway_py__evolve -->|"1"| n_srcad_conway_py__step
    n_verify_py__main -->|"2"| n_srcad_recorder_py__record_candidate
    n_srcad_recorder_py__record_candidate -->|"1"| n_srcad_rom_py__ROMWriter
    n_srcad_recorder_py__record_candidate -->|"2"| n_srcad_rom_py__set_seed
    n_srcad_rom_py__set_seed -->|"1"| n_srcad_rom_py__pack_grid
    n_srcad_recorder_py__record_candidate -->|"3"| n_srcad_rom_py__add_checkpoint
    n_srcad_rom_py__add_checkpoint -->|"1"| n_srcad_rom_py__pack_grid
    n_srcad_recorder_py__record_candidate -->|"4"| n_srcad_recorder_py__BasicEventDetector
    n_srcad_recorder_py__record_candidate -->|"5"| n_srcad_metrics_py__summarize
    n_srcad_metrics_py__summarize -->|"1"| n_srcad_metrics_py___as_batch
    n_srcad_metrics_py__summarize -->|"2"| n_srcad_metrics_py__alive_fraction
    n_srcad_metrics_py__summarize -->|"3"| n_srcad_metrics_py__block_entropy
    n_srcad_metrics_py__summarize -->|"4"| n_srcad_metrics_py__spatial_coherence
    n_srcad_metrics_py__summarize -->|"5"| n_srcad_metrics_py__change_fraction
    n_srcad_metrics_py__summarize -->|"6"| n_srcad_metrics_py__crystallization
    n_srcad_recorder_py__record_candidate -->|"6"| n_srcad_rom_py__add_metrics
    n_srcad_recorder_py__record_candidate -->|"7"| n_srcad_rom_py__add_event
    n_srcad_recorder_py__record_candidate -->|"8"| n_srcad_rom_py__set_discovery
    n_srcad_recorder_py__record_candidate -->|"9"| n_srcad_rom_py__set_architecture
    n_srcad_recorder_py__record_candidate -->|"10"| n_srcad_rom_py__set_validation
    n_srcad_recorder_py__record_candidate -->|"11"| n_srcad_rom_py__close
    n_srcad_rom_py__close -->|"1"| n_srcad_rom_py___sha
    n_srcad_rom_py__close -->|"2"| n_srcad_rom_py___json_bytes
    n_verify_py__main -->|"3"| n_srcad_verifier_py__selftest
    n_srcad_verifier_py__selftest -->|"1"| n_srcad_verifier_py__GridReplayer
    n_srcad_verifier_py__selftest -.-> n_srcad_verifier_py__glider_architecture
    n_srcad_verifier_py__selftest -->|"2"| n_srcad_verifier_py__run_program
    n_srcad_verifier_py__run_program -->|"1"| n_srcad_verifier_py__inject_bits
    n_srcad_verifier_py__run_program -->|"2"| n_srcad_verifier_py__decode_region
    n_verify_py__main -->|"4"| n_srcad_rom_py__ROM
    n_verify_py__main -->|"5"| n_srcad_verifier_py__verify_architecture
    n_srcad_verifier_py__verify_architecture -->|"1"| n_srcad_verifier_py__truth_table
    n_srcad_verifier_py__verify_architecture -.-> n_srcad_verifier_py__run_program
    n_verify_py__main -->|"6"| n_srcad_replay_py__Replayer
```

Cross-file sequence:

```mermaid
sequenceDiagram
    autonumber
    participant p_verify_py as verify.py
    participant p_srcad_verifier_py as verifier.py
    participant p_srcad_conway_py as conway.py
    participant p_srcad_recorder_py as recorder.py
    participant p_srcad_rom_py as rom.py
    participant p_srcad_metrics_py as metrics.py
    participant p_srcad_replay_py as replay.py
    p_verify_py->>p_srcad_verifier_py: glider_architecture()
    p_srcad_verifier_py->>p_srcad_conway_py: evolve()
    p_verify_py->>p_srcad_recorder_py: record_candidate()
    p_srcad_recorder_py->>p_srcad_rom_py: ROMWriter()
    p_srcad_recorder_py->>p_srcad_rom_py: ROMWriter.set_seed()
    p_srcad_recorder_py->>p_srcad_rom_py: ROMWriter.add_checkpoint()
    p_srcad_recorder_py->>p_srcad_metrics_py: summarize()
    p_srcad_recorder_py->>p_srcad_rom_py: ROMWriter.add_metrics()
    p_srcad_recorder_py->>p_srcad_rom_py: ROMWriter.add_event()
    p_srcad_recorder_py->>p_srcad_rom_py: ROMWriter.set_discovery()
    p_srcad_recorder_py->>p_srcad_rom_py: ROMWriter.set_architecture()
    p_srcad_recorder_py->>p_srcad_rom_py: ROMWriter.set_validation()
    p_srcad_recorder_py->>p_srcad_rom_py: ROMWriter.close()
    p_verify_py->>p_srcad_verifier_py: selftest()
    p_verify_py->>p_srcad_rom_py: ROM()
    p_verify_py->>p_srcad_verifier_py: verify_architecture()
    p_verify_py->>p_srcad_replay_py: Replayer()
```

---

## Ranked Context

Files ranked by composite score for the current query context. The ranking combines Personalized PageRank (query relevance), global authority, test coverage, documentation coverage, and code freshness. Model: v1.0.

| Rank | File | Composite | PPR | Authority | Test | Doc |
|------|------|-----------|-----|-----------|------|-----|
| 1 | `functional.py` | 0.2487 | 0.4805 | 0.0625 | 0.00 | 0.20 |
| 2 | `rom.py` | 0.1498 | 0.2597 | 0.1451 | 0.00 | 0.04 |
| 3 | `test_functional.py` | 0.1219 | 0.2597 | 0.0251 | 0.00 | 0.00 |
| 4 | `__init__.py` | 0.0827 | 0.0000 | 0.0909 | 0.00 | 1.00 |
| 5 | `conway.py` | 0.0500 | 0.0000 | 0.0000 | 0.00 | 0.50 |
| 6 | `recorder.py` | 0.0354 | 0.0000 | 0.0518 | 0.00 | 0.25 |
| 7 | `replay.py` | 0.0354 | 0.0000 | 0.0518 | 0.00 | 0.25 |
| 8 | `live.py` | 0.0350 | 0.0000 | 0.0502 | 0.00 | 0.25 |
| 9 | `formal.py` | 0.0257 | 0.0000 | 0.0571 | 0.00 | 0.14 |
| 10 | `player.py` | 0.0243 | 0.0000 | 0.0502 | 0.00 | 0.14 |

**Query anchors:** srcad/rom.py, srcad/verifier.py, srcad/functional.py, tests/test_functional.py

**Top result justification paths:**

  `functional.py`
  `test_functional.py -> functional.py`

---

## God Nodes

Most architecturally central files ranked by combined import/export degree and symbol richness.

| File | Score | Connections | PageRank |
|------|-------|-------------|----------|
| `rom.py` | 14.6 | | 0.1451 |
| `live.py` | 12.4 | | 0.0502 |
| `player.py` | 10.7 | | 0.0502 |
| `__init__.py` | 10.0 | | 0.0909 |
| `replay.py` | 8.8 | | 0.0518 |
| `recorder.py` | 8.4 | | 0.0518 |
| `test_found.py` | 8.2 | | 0.0000 |
| `verify.py` | 8.1 | | 0.0000 |
| `discovery.py` | 7.9 | | 0.0000 |
| `functional.py` | 6.5 | | 0.0625 |

---

## Community Analysis

Files grouped by import-based community detection. Cohesion measures how tightly connected each community is internally.

### app (Cohesion: 0.67)

**8 files** in this community:

- `live.py` (py, 4 symbols)
- `main.py` (py, 1 symbols)
- `player.py` (py, 7 symbols)
- `renderer.py` (py, 9 symbols)
- `play.py` (py, 0 symbols)
- `functional.py` (py, 5 symbols)
- `test_found.py` (py, 2 symbols)
- `test_functional.py` (py, 2 symbols)

### srcad: formal (Cohesion: 0.71)

**6 files** in this community:

- `__init__.py` (py, 0 symbols)
- `formal.py` (py, 7 symbols)
- `test_conway.py` (py, 5 symbols)
- `test_formal.py` (py, 4 symbols)
- `test_laws.py` (py, 9 symbols)
- `test_verifier.py` (py, 3 symbols)

### srcad: rom (Cohesion: 0.50)

**5 files** in this community:

- `recorder.py` (py, 4 symbols)
- `replay.py` (py, 8 symbols)
- `rom.py` (py, 26 symbols)
- `test_rom.py` (py, 2 symbols)
- `verify.py` (py, 1 symbols)

### srcad: discovery (Cohesion: 0.50)

**3 files** in this community:

- `discover.py` (py, 1 symbols)
- `discovery.py` (py, 19 symbols)
- `test_discovery.py` (py, 2 symbols)

---

## Surprising Connections

Files in different communities connected through 3+ indirect hops.

- `play.py` <-> `test_laws.py` (8 hops, across 3 communities)
- `test_discovery.py` <-> `test_laws.py` (8 hops, across 4 communities)
- `test_functional.py` <-> `test_laws.py` (8 hops, across 3 communities)
- `main.py` <-> `test_laws.py` (7 hops, across 3 communities)
- `renderer.py` <-> `test_laws.py` (7 hops, across 3 communities)

---

## Suggested Questions

Auto-generated exploration prompts based on graph structure:

- What does rom.py depend on, and what depends on it? (6 connections)
- What does live.py depend on, and what depends on it? (6 connections)
- What does player.py depend on, and what depends on it? (5 connections)
- How are the 8 files in 'app' related to each other?
- Why are play.py and test_laws.py connected through 8 hops across 3 communities?

---

## Force-Graph Explorer

Heterogeneous explorer payload (files, communities, layers, externals) rendered with force-graph physics, stable family colors, log2 node sizing, and convex-hull community overlays. Open `readmenator-maps/graph-force.html` (linked from the maps gallery) or run `explorer`.

- Nodes: 52 (community: 4, external: 18, file: 27, layer: 3)
- Edges: 142

---

## Corpus Analytics

Attribution funnel and distributions for the explorer dashboard.

- Files: 27 | With symbols: 23 | Attributed: 22 | God nodes: 10 | Symbols: 145

- Layer `utility`: 18 files
- Layer `testing`: 8 files
- Layer `presentation`: 1 files

- Language `py`: 26 files
- Language `sh`: 1 files

---

## Hotspot Analysis

Files ranked by combined complexity (symbol count) and centrality (connection count). High-scoring files are architecturally critical and may need refactoring attention.

| File | Complexity | Centrality | Combined | Symbols | Connections |
|------|-----------|------------|----------|---------|-------------|
| `functional.py` | 0.192 | 0.333 | 0.277 | 5 | 5 |
| `rom.py` | 1.000 | 1.000 | 1.000 | 26 | 15 |
| `test_functional.py` | 0.077 | 0.200 | 0.151 | 2 | 3 |
| `__init__.py` | 0.000 | 0.333 | 0.200 | 0 | 5 |
| `conway.py` | 0.231 | 0.133 | 0.172 | 6 | 2 |
| `recorder.py` | 0.154 | 0.600 | 0.421 | 4 | 9 |
| `replay.py` | 0.308 | 0.600 | 0.483 | 8 | 9 |
| `live.py` | 0.154 | 1.000 | 0.661 | 4 | 15 |
| `formal.py` | 0.269 | 0.200 | 0.228 | 7 | 3 |
| `player.py` | 0.269 | 0.867 | 0.628 | 7 | 13 |
| `discovery.py` | 0.731 | 0.467 | 0.572 | 19 | 7 |
| `verify.py` | 0.038 | 0.800 | 0.495 | 1 | 12 |
| `test_found.py` | 0.077 | 0.667 | 0.431 | 2 | 10 |
| `renderer.py` | 0.346 | 0.333 | 0.339 | 9 | 5 |
| `discover.py` | 0.038 | 0.533 | 0.335 | 1 | 8 |

---

## Concept Graph

Semantic second-brain layer: nouns are concept nodes, verbs are edges. Each noun maps atomically to a file set (EXTRACTED); each verb aggregates structural imports, calls, and inherits into consumes, invokes, extends, depends_on, or bridges (INFERRED).

**50 concepts, 100 relations.**

| Concept | Files | Mentions |
|---------|-------|----------|
| `srcad` | 10 | 12 |
| `rom` | 6 | 12 |
| `grid` | 6 | 9 |
| `life` | 6 | 8 |
| `architecture` | 5 | 6 |
| `app` | 5 | 5 |
| `discovery` | 4 | 8 |
| `replay` | 4 | 6 |
| `run` | 4 | 5 |
| `matches` | 3 | 5 |
| `engine` | 3 | 4 |
| `seed` | 3 | 4 |
| `verify` | 3 | 4 |
| `batch` | 3 | 3 |
| `block` | 3 | 3 |
| `glider` | 3 | 3 |
| `parity3` | 3 | 3 |
| `step` | 3 | 3 |
| `two` | 3 | 3 |
| `universe` | 3 | 3 |
| `functional` | 2 | 6 |
| `conway` | 2 | 5 |
| `metrics` | 2 | 5 |
| `formal` | 2 | 4 |
| `verifier` | 2 | 4 |
| `color` | 2 | 3 |
| `empty` | 2 | 3 |
| `gate` | 2 | 3 |
| `nand` | 2 | 3 |
| `numpy` | 2 | 3 |

### Verb Edges

| Source | Verb | Target | Strength | Evidence |
|--------|------|--------|----------|----------|
| `rom` | `depends_on` | `srcad` | 1.00 | 9 |
| `rom` | `depends_on` | `grid` | 0.89 | 8 |
| `rom` | `depends_on` | `replay` | 0.89 | 8 |
| `rom` | `depends_on` | `architecture` | 0.78 | 7 |
| `rom` | `depends_on` | `evidence` | 0.78 | 7 |
| `replay` | `depends_on` | `grid` | 0.67 | 6 |
| `replay` | `depends_on` | `srcad` | 0.67 | 6 |
| `rom` | `depends_on` | `discovery` | 0.67 | 6 |
| `run` | `depends_on` | `srcad` | 0.67 | 6 |
| `app` | `depends_on` | `srcad` | 0.56 | 5 |
| `replay` | `depends_on` | `evidence` | 0.56 | 5 |
| `replay` | `depends_on` | `rom` | 0.56 | 5 |
| `rom` | `depends_on` | `event` | 0.56 | 5 |
| `rom` | `depends_on` | `integrity` | 0.56 | 5 |
| `rom` | `depends_on` | `metrics` | 0.56 | 5 |
| `rom` | `depends_on` | `seed` | 0.56 | 5 |
| `rom` | `depends_on` | `verify` | 0.56 | 5 |
| `roundtrip` | `depends_on` | `srcad` | 0.56 | 5 |
| `run` | `depends_on` | `grid` | 0.56 | 5 |
| `app` | `depends_on` | `grid` | 0.44 | 4 |
| `app` | `depends_on` | `rom` | 0.44 | 4 |
| `branching` | `depends_on` | `grid` | 0.44 | 4 |
| `life` | `depends_on` | `srcad` | 0.44 | 4 |
| `replay` | `depends_on` | `architecture` | 0.44 | 4 |
| `replay` | `depends_on` | `discovery` | 0.44 | 4 |
| `rom` | `depends_on` | `run` | 0.44 | 4 |
| `roundtrip` | `depends_on` | `architecture` | 0.44 | 4 |
| `roundtrip` | `depends_on` | `replay` | 0.44 | 4 |
| `roundtrip` | `depends_on` | `rom` | 0.44 | 4 |
| `run` | `depends_on` | `rom` | 0.44 | 4 |

### Dialectic Prompts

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

---

## Change Impact Analysis

Files sorted by how many other files would be affected if they changed. High-impact files should be changed with caution.

| File | Direct Dependents | Transitive Dependents | Total Impact |
|------|------------------|----------------------|--------------|
| `rom.py` | 6 | 4 | 10 |
| `discovery.py` | 3 | 3 | 6 |
| `recorder.py` | 3 | 3 | 6 |
| `replay.py` | 3 | 3 | 6 |
| `renderer.py` | 2 | 3 | 5 |
| `__init__.py` | 5 | 0 | 5 |
| `functional.py` | 3 | 2 | 5 |
| `live.py` | 2 | 1 | 3 |
| `player.py` | 2 | 1 | 3 |
| `formal.py` | 2 | 0 | 2 |
| `main.py` | 1 | 0 | 1 |
| `__init__.py` | 0 | 0 | 0 |
| `discover.py` | 0 | 0 | 0 |
| `install.sh` | 0 | 0 | 0 |
| `play.py` | 0 | 0 | 0 |

---

## Suggested Linting Rules

Automatically suggested linting and security rules based on patterns detected in the codebase. These can be exported as Semgrep rules using the `--export-rules` flag.

| Rule ID | Severity | Description | Language | Matches |
|---------|----------|-------------|----------|---------|
| `RM001` | info | Large number of functions in py: 135 total | py | 135 |
| `RM002` | info | Print statement found (consider logging instead) | python | 7 |

---

## Orphans

Files with no documentation or low connectivity. These are candidates for documentation investment or cleanup.

- `test_functional.py` (2 symbols, no doc)
- `__init__.py` (0 symbols, no doc)
- `main.py` (1 symbols, no doc)
- `discover.py` (1 symbols, no doc)
- `install.sh` (0 symbols, no doc)
- `play.py` (0 symbols, no doc)
- `test_conway.py` (5 symbols, no doc)
- `test_discovery.py` (2 symbols, no doc)
- `test_formal.py` (4 symbols, no doc)
- `test_found.py` (2 symbols, no doc)
- `test_laws.py` (9 symbols, no doc)
- `test_rom.py` (2 symbols, no doc)
- `test_verifier.py` (3 symbols, no doc)
- `verify.py` (1 symbols, no doc)

---

## Query Recipes

Example queries you can run against this knowledge base using the ranking engine:

```
# Find files most relevant to a concept
readmenator query "Where is the import resolver implemented?"

# Rank files by relevance to a topic
readmenator query "How does documentation generation work?"

# Explain why a file ranks highly
readmenator query "explain readmenator/_documentation.py"

# Trace dependency paths with ranked context
readmenator query "path from CLI to exporter"
```

The ranking model uses the following signals:

- **Personalized PageRank** (45% weight): query-specific relevance via seed propagation
- **Global Authority** (20% weight): structural importance via standard PageRank
- **Test Coverage** (15% weight): fraction of symbols referenced in test files
- **Doc Coverage** (10% weight): presence of docstrings and file-level docs
- **Freshness** (10% weight): recent modification activity

Results include score decomposition and justification paths for each ranked item.

---

## Structural Knowledge Map

> **Note:** The visual graph below has been intelligently pruned to the top 300 most relevant nodes to prevent rendering crashes. Full details of all files are documented in the Architecture Reference.

```mermaid
graph LR
    classDef mod fill:#1e1e1e,stroke:#ff6666,stroke-width:2px,color:#fff;
    classDef cls fill:#2d2d2d,stroke:#4ec9b0,stroke-width:2px,color:#fff;
    classDef fn fill:#333,stroke:#dcdcaa,stroke-width:1px,color:#dcdcaa;
    classDef ext fill:#111,stroke:#666,stroke-dasharray:5 5,color:#aaa;
    subgraph community_0 ["app"]
    app_live_py["live.py (py)"]
    class app_live_py mod;
    app_live_py_cycle_preset["cycle_preset"]
    class app_live_py_cycle_preset fn;
    app_live_py --> app_live_py_cycle_preset
    app_live_py__save_best["_save_best"]
    class app_live_py__save_best fn;
    app_live_py --> app_live_py__save_best
    app_live_py__save_finding["_save_finding"]
    class app_live_py__save_finding fn;
    app_live_py --> app_live_py__save_finding
    app_live_py_run_live["run_live"]
    class app_live_py_run_live fn;
    app_live_py --> app_live_py_run_live
    end
    subgraph community_2 ["srcad: rom"]
    verify_py["verify.py (py)"]
    class verify_py mod;
    verify_py_main["main"]
    class verify_py_main fn;
    verify_py --> verify_py_main
    app_player_py["player.py (py)"]
    class app_player_py mod;
    tests_test_found_py["test_found.py (py)"]
    class tests_test_found_py mod;
    srcad_rom_py["rom.py (py)"]
    class srcad_rom_py mod;
    end
    subgraph community_3 ["srcad: discovery"]
    discover_py["discover.py (py)"]
    class discover_py mod;
    tests_test_rom_py["test_rom.py (py)"]
    class tests_test_rom_py mod;
    srcad_replay_py["replay.py (py)"]
    class srcad_replay_py mod;
    srcad_recorder_py["recorder.py (py)"]
    class srcad_recorder_py mod;
    end
    subgraph community_1 ["srcad: formal"]
    tests_test_formal_py["test_formal.py (py)"]
    class tests_test_formal_py mod;
    app_main_py["main.py (py)"]
    class app_main_py mod;
    srcad_discovery_py["discovery.py (py)"]
    class srcad_discovery_py mod;
    srcad_verifier_py["verifier.py (py)"]
    class srcad_verifier_py mod;
    app_renderer_py["renderer.py (py)"]
    class app_renderer_py mod;
    tests_test_laws_py["test_laws.py (py)"]
    class tests_test_laws_py mod;
    tests_test_conway_py["test_conway.py (py)"]
    class tests_test_conway_py mod;
    tests_test_verifier_py["test_verifier.py (py)"]
    class tests_test_verifier_py mod;
    tests_test_functional_py["test_functional.py (py)"]
    class tests_test_functional_py mod;
    srcad_metrics_py["metrics.py (py)"]
    class srcad_metrics_py mod;
    srcad_conway_py["conway.py (py)"]
    class srcad_conway_py mod;
    srcad_functional_py["functional.py (py)"]
    class srcad_functional_py mod;
    tests_test_discovery_py["test_discovery.py (py)"]
    class tests_test_discovery_py mod;
    play_py["play.py (py)"]
    class play_py mod;
    srcad_formal_py["formal.py (py)"]
    class srcad_formal_py mod;
    app___init___py["__init__.py (py)"]
    class app___init___py mod;
    install_sh["install.sh (sh)"]
    class install_sh mod;
    srcad___init___py["__init__.py (py)"]
    class srcad___init___py mod;
    end
    app_live_py ~~~ srcad_functional_py
    app_player_py ~~~ play_py
    app_live_py -- resolved_imports --> srcad_discovery_py
    app_live_py -- resolved_imports --> srcad_functional_py
    app_live_py -- resolved_imports --> srcad_recorder_py
    app_live_py -- resolved_imports --> app_renderer_py
    app_main_py -- resolved_imports --> app_live_py
    app_main_py -- resolved_imports --> app_player_py
    app_player_py -- resolved_imports --> srcad_replay_py
    app_player_py -- resolved_imports --> srcad_rom_py
    app_player_py -- resolved_imports --> app_renderer_py
    discover_py -- resolved_imports --> srcad_discovery_py
    discover_py -- resolved_imports --> srcad_recorder_py
    play_py -- resolved_imports --> app_main_py
    srcad_recorder_py -- resolved_imports --> srcad_rom_py
    srcad_replay_py -- resolved_imports --> srcad_rom_py
    tests_test_conway_py -- resolved_imports --> srcad___init___py
    tests_test_discovery_py -- resolved_imports --> srcad_discovery_py
    tests_test_formal_py -- resolved_imports --> srcad___init___py
    tests_test_formal_py -- resolved_imports --> srcad_formal_py
    tests_test_found_py -- resolved_imports --> app_live_py
    tests_test_found_py -- resolved_imports --> app_player_py
    tests_test_found_py -- resolved_imports --> srcad_functional_py
    tests_test_found_py -- resolved_imports --> srcad_rom_py
    tests_test_functional_py -- resolved_imports --> srcad_functional_py
    tests_test_laws_py -- resolved_imports --> srcad_formal_py
    tests_test_rom_py -- resolved_imports --> srcad___init___py
    tests_test_rom_py -- resolved_imports --> srcad_replay_py
    tests_test_rom_py -- resolved_imports --> srcad_rom_py
    tests_test_verifier_py -- resolved_imports --> srcad___init___py
    verify_py -- resolved_imports --> srcad___init___py
    verify_py -- resolved_imports --> srcad_replay_py
    verify_py -- resolved_imports --> srcad_recorder_py
    verify_py -- resolved_imports --> srcad_rom_py
    ext___future__["__future__"]
    class ext___future__ ext;
    app_live_py -.->|imports| ext___future__
    ext_time["time"]
    class ext_time ext;
    app_live_py -.->|imports| ext_time
    ext_collections["collections"]
    class ext_collections ext;
    app_live_py -.->|imports| ext_collections
    ext_pathlib["pathlib"]
    class ext_pathlib ext;
    app_live_py -.->|imports| ext_pathlib
    ext_pygame["pygame"]
    class ext_pygame ext;
    app_live_py -.->|imports| ext_pygame
    ext_srcad_discovery["srcad.discovery"]
    class ext_srcad_discovery ext;
    app_live_py -.->|imports| ext_srcad_discovery
    ext_srcad_functional["srcad.functional"]
    class ext_srcad_functional ext;
    app_live_py -.->|imports| ext_srcad_functional
    ext_srcad_recorder["srcad.recorder"]
    class ext_srcad_recorder ext;
    app_live_py -.->|imports| ext_srcad_recorder
    ext_renderer["renderer"]
    class ext_renderer ext;
    app_live_py -.->|imports| ext_renderer
    ext_argparse["argparse"]
    class ext_argparse ext;
    app_main_py -.->|imports| ext_argparse
    ext_live["live"]
    class ext_live ext;
    app_main_py -.->|imports| ext_live
    ext_player["player"]
    class ext_player ext;
    app_main_py -.->|imports| ext_player
    app_player_py -.->|imports| ext___future__
    ext_bisect["bisect"]
    class ext_bisect ext;
    app_player_py -.->|imports| ext_bisect
    app_player_py -.->|imports| ext_time
    app_player_py -.->|imports| ext_pathlib
    app_player_py -.->|imports| ext_pygame
    ext_srcad_replay["srcad.replay"]
    class ext_srcad_replay ext;
    app_player_py -.->|imports| ext_srcad_replay
    ext_srcad_rom["srcad.rom"]
    class ext_srcad_rom ext;
    app_player_py -.->|imports| ext_srcad_rom
    app_player_py -.->|imports| ext_renderer
    app_renderer_py -.->|imports| ext___future__
    ext_numpy["numpy"]
    class ext_numpy ext;
    app_renderer_py -.->|imports| ext_numpy
    app_renderer_py -.->|imports| ext_pygame
    discover_py -.->|imports| ext_argparse
    ext_json["json"]
    class ext_json ext;
    discover_py -.->|imports| ext_json
    discover_py -.->|imports| ext_time
    discover_py -.->|imports| ext_pathlib
    discover_py -.->|imports| ext_srcad_discovery
    discover_py -.->|imports| ext_srcad_recorder
    ext_app_main["app.main"]
    class ext_app_main ext;
    play_py -.->|imports| ext_app_main
    srcad_conway_py -.->|imports| ext___future__
    srcad_conway_py -.->|imports| ext_numpy
    srcad_discovery_py -.->|imports| ext___future__
    ext_zlib["zlib"]
    class ext_zlib ext;
    srcad_discovery_py -.->|imports| ext_zlib
    srcad_discovery_py -.->|imports| ext_collections
    srcad_discovery_py -.->|imports| ext_numpy
    srcad_formal_py -.->|imports| ext___future__
    srcad_functional_py -.->|imports| ext___future__
    srcad_functional_py -.->|imports| ext_numpy
    srcad_metrics_py -.->|imports| ext___future__
    srcad_metrics_py -.->|imports| ext_numpy
    srcad_recorder_py -.->|imports| ext___future__
    srcad_recorder_py -.->|imports| ext_collections
    srcad_recorder_py -.->|imports| ext_numpy
    ext_rom["rom"]
    class ext_rom ext;
    srcad_recorder_py -.->|imports| ext_rom
    ext_scipy["scipy"]
    class ext_scipy ext;
    srcad_recorder_py -.->|imports| ext_scipy
    srcad_replay_py -.->|imports| ext___future__
    srcad_replay_py -.->|imports| ext_json
    srcad_replay_py -.->|imports| ext_pathlib
    srcad_replay_py -.->|imports| ext_numpy
    srcad_replay_py -.->|imports| ext_rom
    srcad_rom_py -.->|imports| ext___future__
    ext_csv["csv"]
    class ext_csv ext;
    srcad_rom_py -.->|imports| ext_csv
    ext_hashlib["hashlib"]
    class ext_hashlib ext;
    srcad_rom_py -.->|imports| ext_hashlib
    ext_io["io"]
    class ext_io ext;
    srcad_rom_py -.->|imports| ext_io
    srcad_rom_py -.->|imports| ext_json
```

---

## UML Class Diagram

Auto-generated Mermaid class diagrams from parsed class-level symbols, split into groups of at most 6 classes so each diagram stays readable. Per-module class diagrams with exact members live in `readmenator-apidocs/modules/`.

#### `app/renderer.py`, `srcad/discovery.py`, `srcad/functional.py`, `srcad/recorder.py`

```mermaid
classDiagram
  direction LR
  class renderer_py_UniverseView {
    <<class>>
    +layout(n)
    +score_color(score)
    +fingerprint_color(fp)
    +_rgb(grid, prev)
    +grid_surface(grid, prev)
    +draw_text(screen, font, text, pos, color)
    +draw_panel(screen, font, title, lines, origin)
    +compose(self, grids, prev)
  }
  class discovery_py_EpisodicArchive {
    <<class>>
    +__init__(self, alive_bins, entropy_bins, coherence_bins)
    +key(self, alive, entropy, coherence)
    +offer(self, seed, score, meta)
    +sample(self, rng, n)
    +best(self)
    +top(self, k)
    +__len__(self)
    +__init__(self, universes, height, width, horizon, density, elite_frac, mutation_rate, immigrant_rate, block_size, seed, wrap)
    +_fingerprints(seeds)
    +species_count(self)
  }
  class discovery_py_DiscoveryEngine {
    <<class>>
    +__init__(self, alive_bins, entropy_bins, coherence_bins)
    +key(self, alive, entropy, coherence)
    +offer(self, seed, score, meta)
    +sample(self, rng, n)
    +best(self)
    +top(self, k)
    +__len__(self)
    +__init__(self, universes, height, width, horizon, density, elite_frac, mutation_rate, immigrant_rate, block_size, seed, wrap)
    +_fingerprints(seeds)
    +species_count(self)
  }
  class functional_py_FunctionalProbe {
    <<class>>
    +__init__(self, specs, settle, settle_delta, margin, port_size, decoy_shift)
    +architecture(self, shape, settle, out_shift)
    +evaluate(self, seed)
    +matches(outs, fn)
  }
  class recorder_py_BasicEventDetector {
    <<class>>
    +record_candidate(path, seed, generations, checkpoint_interval, discovery, architecture, validation, event_interval, engine_meta, wrap)
    +__init__(self, interval, history, quiet_delta)
    +__call__(self, gen, grid, prev, row)
  }
```

#### `srcad/replay.py`, `srcad/rom.py`, `srcad/verifier.py`

```mermaid
classDiagram
  direction LR
  class replay_py_Replayer {
    <<class>>
    +__init__(self, rom)
    +grid_at(self, gen)
    +invalidate(self)
    +__init__(self, replayer, architecture, base_gen)
    +run(self, program)
    +save(self, path)
  }
  class replay_py_ExecutionSession {
    <<class>>
    +__init__(self, rom)
    +grid_at(self, gen)
    +invalidate(self)
    +__init__(self, replayer, architecture, base_gen)
    +run(self, program)
    +save(self, path)
  }
  class rom_py_ROMWriter {
    <<class>>
    +_sha(data)
    +pack_grid(grid)
    +unpack_grid(data, shape)
    +_json_bytes(obj)
    +__init__(self, path, engine)
    +set_seed(self, grid)
    +add_checkpoint(self, gen, grid)
    +add_metrics(self, gen, alive, delta, entropy, coherence, score)
    +add_event(self, gen, kind)
    +set_architecture(self, architecture)
  }
  class rom_py_ROM {
    <<class>>
    +_sha(data)
    +pack_grid(grid)
    +unpack_grid(data, shape)
    +_json_bytes(obj)
    +__init__(self, path, engine)
    +set_seed(self, grid)
    +add_checkpoint(self, gen, grid)
    +add_metrics(self, gen, alive, delta, entropy, coherence, score)
    +add_event(self, gen, kind)
    +set_architecture(self, architecture)
  }
  class verifier_py_GridReplayer {
    <<class>>
    +decode_region(grid, region, mode)
    +inject_bits(grid, port, bits, pattern, spacing)
    +run_program(replayer, architecture, input_bits, settle, gen)
    +expected_output(program)
    +truth_table(fn, nbits)
    +verify_architecture(replayer, architecture, spec, nbits, settle)
    +glider_architecture(origin, travel)
    +selftest()
    +__init__(self, grid, wrap)
    +grid_at(self, gen)
  }
```

---

## Code Property Graph

Machine-readable Code Property Graph (CPG) in JSON-LD format. This block allows AI agents to parse the full structural graph without additional file reads. Compatible with GraphRAG pipelines.

```json
{"@context": "https://schema.org", "analysis": {"communities": [{"cohesion": 0.667, "id": 0, "label": "app", "size": 8}, {"cohesion": 0.714, "id": 1, "label": "srcad: formal", "size": 6}, {"cohesion": 0.5, "id": 2, "label": "srcad: rom", "size": 5}, {"cohesion": 0.5, "id": 3, "label": "srcad: discovery", "size": 3}], "god_nodes": [{"node_id": "srcad/rom.py", "score": 14.6}, {"node_id": "app/live.py", "score": 12.4}, {"node_id": "app/player.py", "score": 10.7}, {"node_id": "srcad/__init__.py", "score": 10.0}, {"node_id": "srcad/replay.py", "score": 8.8}, {"node_id": "srcad/recorder.py", "score": 8.4}, {"node_id": "tests/test_found.py", "score": 8.2}, {"node_id": "verify.py", "score": 8.1}, {"node_id": "srcad/discovery.py", "score": 7.9}, {"node_id": "srcad/functional.py", "score": 6.5}], "surprising_connections": [{"hops": 8, "source": "play.py", "target": "tests/test_laws.py"}, {"hops": 8, "source": "tests/test_discovery.py", "target": "tests/test_laws.py"}, {"hops": 8, "source": "tests/test_functional.py", "target": "tests/test_laws.py"}, {"hops": 7, "source": "app/main.py", "target": "tests/test_laws.py"}, {"hops": 7, "source": "app/renderer.py", "target": "tests/test_laws.py"}]}, "edges": [{"confidence": "EXTRACTED", "relation": "imports", "source": "app/live.py", "target": "__future__"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "app/live.py", "target": "time"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "app/live.py", "target": "collections"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "app/live.py", "target": "pathlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "app/live.py", "target": "pygame"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "app/live.py", "target": "srcad.discovery"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "app/live.py", "target": "srcad.functional"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "app/live.py", "target": "srcad.recorder"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "app/live.py", "target": "renderer"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "app/main.py", "target": "argparse"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "app/main.py", "target": "live"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "app/main.py", "target": "player"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "app/player.py", "target": "__future__"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "app/player.py", "target": "bisect"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "app/player.py", "target": "time"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "app/player.py", "target": "pathlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "app/player.py", "target": "pygame"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "app/player.py", "target": "srcad.replay"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "app/player.py", "target": "srcad.rom"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "app/player.py", "target": "renderer"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "app/renderer.py", "target": "__future__"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "app/renderer.py", "target": "numpy"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "app/renderer.py", "target": "pygame"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "discover.py", "target": "argparse"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "discover.py", "target": "json"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "discover.py", "target": "time"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "discover.py", "target": "pathlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "discover.py", "target": "srcad.discovery"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "discover.py", "target": "srcad.recorder"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "play.py", "target": "app.main"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "srcad/conway.py", "target": "__future__"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "srcad/conway.py", "target": "numpy"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "srcad/discovery.py", "target": "__future__"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "srcad/discovery.py", "target": "zlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "srcad/discovery.py", "target": "collections"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "srcad/discovery.py", "target": "numpy"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "srcad/formal.py", "target": "__future__"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "srcad/functional.py", "target": "__future__"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "srcad/functional.py", "target": "numpy"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "srcad/metrics.py", "target": "__future__"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "srcad/metrics.py", "target": "numpy"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "srcad/recorder.py", "target": "__future__"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "srcad/recorder.py", "target": "collections"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "srcad/recorder.py", "target": "numpy"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "srcad/recorder.py", "target": "rom"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "srcad/recorder.py", "target": "scipy"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "srcad/replay.py", "target": "__future__"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "srcad/replay.py", "target": "json"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "srcad/replay.py", "target": "pathlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "srcad/replay.py", "target": "numpy"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "srcad/replay.py", "target": "rom"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "srcad/rom.py", "target": "__future__"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "srcad/rom.py", "target": "csv"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "srcad/rom.py", "target": "hashlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "srcad/rom.py", "target": "io"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "srcad/rom.py", "target": "json"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "srcad/rom.py", "target": "zipfile"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "srcad/rom.py", "target": "datetime"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "srcad/rom.py", "target": "pathlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "srcad/rom.py", "target": "numpy"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "srcad/verifier.py", "target": "__future__"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "srcad/verifier.py", "target": "types"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "srcad/verifier.py", "target": "numpy"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_conway.py", "target": "numpy"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_conway.py", "target": "srcad"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_discovery.py", "target": "srcad.discovery"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_formal.py", "target": "numpy"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_formal.py", "target": "srcad"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_formal.py", "target": "srcad.formal"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_found.py", "target": "types"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_found.py", "target": "numpy"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_found.py", "target": "app.live"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_found.py", "target": "app.player"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_found.py", "target": "srcad.functional"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_found.py", "target": "srcad.rom"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_functional.py", "target": "numpy"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_functional.py", "target": "srcad.functional"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_laws.py", "target": "pytest"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_laws.py", "target": "srcad.formal"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_rom.py", "target": "numpy"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_rom.py", "target": "srcad"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_rom.py", "target": "srcad.replay"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_rom.py", "target": "srcad.rom"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_verifier.py", "target": "numpy"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_verifier.py", "target": "srcad"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "verify.py", "target": "argparse"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "verify.py", "target": "json"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "verify.py", "target": "pathlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "verify.py", "target": "numpy"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "verify.py", "target": "srcad"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "verify.py", "target": "srcad.replay"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "verify.py", "target": "srcad.recorder"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "verify.py", "target": "srcad.rom"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "app/live.py", "target": "srcad/discovery.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "app/live.py", "target": "srcad/functional.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "app/live.py", "target": "srcad/recorder.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "app/live.py", "target": "app/renderer.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "app/main.py", "target": "app/live.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "app/main.py", "target": "app/player.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "app/player.py", "target": "srcad/replay.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "app/player.py", "target": "srcad/rom.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "app/player.py", "target": "app/renderer.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "discover.py", "target": "srcad/discovery.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "discover.py", "target": "srcad/recorder.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "play.py", "target": "app/main.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "srcad/recorder.py", "target": "srcad/rom.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "srcad/replay.py", "target": "srcad/rom.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "tests/test_conway.py", "target": "srcad/__init__.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "tests/test_discovery.py", "target": "srcad/discovery.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "tests/test_formal.py", "target": "srcad/__init__.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "tests/test_formal.py", "target": "srcad/formal.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "tests/test_found.py", "target": "app/live.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "tests/test_found.py", "target": "app/player.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "tests/test_found.py", "target": "srcad/functional.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "tests/test_found.py", "target": "srcad/rom.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "tests/test_functional.py", "target": "srcad/functional.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "tests/test_laws.py", "target": "srcad/formal.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "tests/test_rom.py", "target": "srcad/__init__.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "tests/test_rom.py", "target": "srcad/replay.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "tests/test_rom.py", "target": "srcad/rom.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "tests/test_verifier.py", "target": "srcad/__init__.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "verify.py", "target": "srcad/__init__.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "verify.py", "target": "srcad/replay.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "verify.py", "target": "srcad/recorder.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "verify.py", "target": "srcad/rom.py"}], "generator": "readmenator", "metadata": {"edge_count": 1235, "file_count": 27, "language_count": 2, "symbol_count": 145}, "nodes": [{"id": "app/__init__.py", "kind": "module", "label": "__init__.py", "language": "py", "sha256": "3b442151614f219c", "symbol_count": 0, "symbols": []}, {"doc": "Live multi-universe training view.", "id": "app/live.py", "kind": "module", "label": "live.py", "language": "py", "sha256": "1e678d40c3e27d98", "symbol_count": 4, "symbols": [{"kind": "function", "line": 30, "name": "cycle_preset", "signature": "def cycle_preset(n, direction)"}, {"kind": "function", "line": 42, "name": "_save_best", "signature": "def _save_best(engine, out_dir, generations)"}, {"kind": "function", "line": 72, "name": "_save_finding", "signature": "def _save_finding(seed, finding, probe, engine, out_dir)"}, {"kind": "function", "line": 104, "name": "run_live", "signature": "def run_live(args)"}]}, {"id": "app/main.py", "kind": "module", "label": "main.py", "language": "py", "sha256": "c4074a5b7e6364a0", "symbol_count": 1, "symbols": [{"kind": "function", "line": 7, "name": "main", "signature": "def main(argv)"}]}, {"doc": "Pygame ROM player: timeline, zoom, overlays, branching-free replay.", "id": "app/player.py", "kind": "module", "label": "player.py", "language": "py", "sha256": "c6b09fe407601590", "symbol_count": 7, "symbols": [{"kind": "function", "line": 34, "name": "_port_color", "signature": "def _port_color(name)"}, {"kind": "function", "line": 42, "name": "_validation_badge", "signature": "def _validation_badge(validation)"}, {"kind": "function", "line": 57, "name": "run_player", "signature": "def run_player(args)"}, {"kind": "function", "line": 94, "name": "fit_zoom", "signature": "def fit_zoom()"}, {"kind": "function", "line": 103, "name": "center", "signature": "def center()"}, {"kind": "function", "line": 112, "name": "gen_to_x", "signature": "def gen_to_x(g)"}, {"kind": "function", "line": 117, "name": "x_to_gen", "signature": "def x_to_gen(x)"}]}, {"doc": "Shared pygame rendering helpers.", "id": "app/renderer.py", "kind": "module", "label": "renderer.py", "language": "py", "sha256": "1bc57550348c8d15", "symbol_count": 9, "symbols": [{"kind": "function", "line": 27, "name": "layout", "signature": "def layout(n)"}, {"kind": "function", "line": 34, "name": "score_color", "signature": "def score_color(score)"}, {"kind": "function", "line": 45, "name": "fingerprint_color", "signature": "def fingerprint_color(fp)"}, {"kind": "function", "line": 54, "name": "_rgb", "signature": "def _rgb(grid, prev)"}, {"kind": "function", "line": 66, "name": "grid_surface", "signature": "def grid_surface(grid, prev)"}, {"kind": "class", "line": 71, "name": "UniverseView", "signature": "class UniverseView"}, {"kind": "function", "line": 105, "name": "draw_text", "signature": "def draw_text(screen, font, text, pos, color)"}, {"kind": "function", "line": 111, "name": "draw_panel", "signature": "def draw_panel(screen, font, title, lines, origin)"}, {"kind": "method", "line": 72, "name": "compose", "signature": "def compose(self, grids, prev)"}]}, {"id": "discover.py", "kind": "module", "label": "discover.py", "language": "py", "sha256": "f1e3e734a1b89ab4", "symbol_count": 1, "symbols": [{"kind": "function", "line": 10, "name": "main", "signature": "def main()"}]}, {"id": "install.sh", "kind": "module", "label": "install.sh", "language": "sh", "sha256": "c907d80fd6734993", "symbol_count": 0, "symbols": []}, {"id": "play.py", "kind": "module", "label": "play.py", "language": "py", "sha256": "82b607b1fed2c5e3", "symbol_count": 0, "symbols": []}, {"doc": "SRCAD: Self-Referential Cellular Architecture Discovery.", "id": "srcad/__init__.py", "kind": "module", "label": "__init__.py", "language": "py", "sha256": "b403c3cd1d015fc3", "symbol_count": 0, "symbols": []}, {"doc": "Batched Conway's Game of Life engine (B3/S23) on numpy arrays.", "id": "srcad/conway.py", "kind": "module", "label": "conway.py", "language": "py", "sha256": "c7dacb8c26121777", "symbol_count": 6, "symbols": [{"doc": "Advance one generation. Accepts (H, W) or (N, H, W) boolean arrays.", "kind": "function", "line": 8, "name": "step", "signature": "def step(grid, wrap)"}, {"kind": "function", "line": 25, "name": "evolve", "signature": "def evolve(grid, generations, wrap)"}, {"kind": "function", "line": 32, "name": "random_seed", "signature": "def random_seed(height, width, density, rng)"}, {"kind": "function", "line": 37, "name": "batch_random", "signature": "def batch_random(n, height, width, density, rng)"}, {"doc": "OR a 2D pattern into a grid at (x, y), clipped to bounds. Works batched.", "kind": "function", "line": 42, "name": "stamp", "signature": "def stamp(grid, pattern, x, y)"}, {"kind": "function", "line": 56, "name": "extract", "signature": "def extract(grid, x, y, h, w)"}]}, {"doc": "Evolutionary discovery engine with episodic (MAP-Elites style) memory.", "id": "srcad/discovery.py", "kind": "module", "label": "discovery.py", "language": "py", "sha256": "c601fd70f9e0e6a4", "symbol_count": 19, "symbols": [{"kind": "class", "line": 13, "name": "EpisodicArchive", "signature": "class EpisodicArchive"}, {"kind": "class", "line": 60, "name": "DiscoveryEngine", "signature": "class DiscoveryEngine"}, {"kind": "method", "line": 14, "name": "__init__", "signature": "def __init__(self, alive_bins, entropy_bins, coherence_bins)"}, {"kind": "method", "line": 22, "name": "key", "signature": "def key(self, alive, entropy, coherence)"}, {"kind": "method", "line": 28, "name": "offer", "signature": "def offer(self, seed, score, meta)"}, {"kind": "method", "line": 41, "name": "sample", "signature": "def sample(self, rng, n)"}, {"kind": "method", "line": 48, "name": "best", "signature": "def best(self)"}, {"kind": "method", "line": 53, "name": "top", "signature": "def top(self, k)"}, {"kind": "method", "line": 56, "name": "__len__", "signature": "def __len__(self)"}, {"kind": "method", "line": 61, "name": "__init__", "signature": "def __init__(self, universes, height, width, horizon, density, elite_frac, mutation_rate, immigrant_rate, block_size, seed, wrap)"}, {"kind": "method", "line": 108, "name": "_fingerprints", "signature": "def _fingerprints(seeds)"}, {"kind": "method", "line": 118, "name": "species_count", "signature": "def species_count(self)"}, {"kind": "method", "line": 121, "name": "step", "signature": "def step(self)"}, {"kind": "method", "line": 136, "name": "_complete", "signature": "def _complete(self, idx)"}, {"kind": "method", "line": 161, "name": "_elite_pool", "signature": "def _elite_pool(self, k)"}, {"kind": "method", "line": 171, "name": "_breed", "signature": "def _breed(self, idx)"}, {"kind": "method", "line": 200, "name": "_mutate", "signature": "def _mutate(self, i)"}, {"kind": "method", "line": 228, "name": "resize", "signature": "def resize(self, n)"}, {"kind": "method", "line": 265, "name": "snapshot", "signature": "def snapshot(self)"}]}, {"doc": "Pure-Python reference semantics, translatable to Lean by TestMe.", "id": "srcad/formal.py", "kind": "module", "label": "formal.py", "language": "py", "sha256": "ed1eded656842b2a", "symbol_count": 7, "symbols": [{"kind": "function", "line": 6, "name": "gate_nand", "signature": "def gate_nand(a, b)"}, {"kind": "function", "line": 12, "name": "gate_xor", "signature": "def gate_xor(a, b)"}, {"kind": "function", "line": 16, "name": "parity3", "signature": "def parity3(a, b, c)"}, {"kind": "function", "line": 20, "name": "cell5", "signature": "def cell5(cells, r, c)"}, {"kind": "function", "line": 26, "name": "next_cell5", "signature": "def next_cell5(cells, r, c)"}, {"kind": "function", "line": 37, "name": "life_step_5x5", "signature": "def life_step_5x5(cells)"}, {"kind": "function", "line": 47, "name": "life_step2_5x5", "signature": "def life_step2_5x5(cells)"}]}, {"doc": "Functional probing: does an emergent configuration implement a known gate?", "id": "srcad/functional.py", "kind": "module", "label": "functional.py", "language": "py", "sha256": "cde99f5dd247cf7d", "symbol_count": 5, "symbols": [{"kind": "class", "line": 10, "name": "FunctionalProbe", "signature": "class FunctionalProbe"}, {"kind": "method", "line": 11, "name": "__init__", "signature": "def __init__(self, specs, settle, settle_delta, margin, port_size, decoy_shift)"}, {"kind": "method", "line": 29, "name": "architecture", "signature": "def architecture(self, shape, settle, out_shift)"}, {"kind": "method", "line": 48, "name": "evaluate", "signature": "def evaluate(self, seed)"}, {"kind": "function", "line": 66, "name": "matches", "signature": "def matches(outs, fn)"}]}, {"doc": "Crystallization metrics over Game of Life configurations.", "id": "srcad/metrics.py", "kind": "module", "label": "metrics.py", "language": "py", "sha256": "1d9f409fc1b8bf3f", "symbol_count": 7, "symbols": [{"kind": "function", "line": 8, "name": "_as_batch", "signature": "def _as_batch(grid)"}, {"kind": "function", "line": 13, "name": "alive_fraction", "signature": "def alive_fraction(grid)"}, {"kind": "function", "line": 17, "name": "change_fraction", "signature": "def change_fraction(a, b)"}, {"kind": "function", "line": 23, "name": "block_entropy", "signature": "def block_entropy(grid, block)"}, {"kind": "function", "line": 37, "name": "spatial_coherence", "signature": "def spatial_coherence(grid)"}, {"kind": "function", "line": 48, "name": "crystallization", "signature": "def crystallization(alive, delta, entropy, coherence, alive_target, alive_width, entropy_target, entropy_width)"}, {"kind": "function", "line": 74, "name": "summarize", "signature": "def summarize(grid, prev, block)"}]}, {"doc": "Records a candidate evolution into an SRR ROM.", "id": "srcad/recorder.py", "kind": "module", "label": "recorder.py", "language": "py", "sha256": "b97f81e107b44fcb", "symbol_count": 4, "symbols": [{"kind": "class", "line": 18, "name": "BasicEventDetector", "signature": "class BasicEventDetector"}, {"kind": "function", "line": 69, "name": "record_candidate", "signature": "def record_candidate(path, seed, generations, checkpoint_interval, discovery, architecture, validation, event_interval, engine_meta, wrap)"}, {"kind": "method", "line": 19, "name": "__init__", "signature": "def __init__(self, interval, history, quiet_delta)"}, {"kind": "method", "line": 29, "name": "__call__", "signature": "def __call__(self, gen, grid, prev, row)"}]}, {"doc": "Deterministic replay with seeking, plus branching execution sessions.", "id": "srcad/replay.py", "kind": "module", "label": "replay.py", "language": "py", "sha256": "79bf9167aa8502c6", "symbol_count": 8, "symbols": [{"kind": "class", "line": 14, "name": "Replayer", "signature": "class Replayer"}, {"doc": "A branch off a ROM: inject a program and run it without touching evidence.", "kind": "class", "line": 40, "name": "ExecutionSession", "signature": "class ExecutionSession"}, {"kind": "method", "line": 15, "name": "__init__", "signature": "def __init__(self, rom)"}, {"kind": "method", "line": 20, "name": "grid_at", "signature": "def grid_at(self, gen)"}, {"kind": "method", "line": 35, "name": "invalidate", "signature": "def invalidate(self)"}, {"kind": "method", "line": 43, "name": "__init__", "signature": "def __init__(self, replayer, architecture, base_gen)"}, {"kind": "method", "line": 56, "name": "run", "signature": "def run(self, program)"}, {"kind": "method", "line": 80, "name": "save", "signature": "def save(self, path)"}]}, {"doc": "SRCAD Replay ROM (.srr): a zip container of scientific evidence.", "id": "srcad/rom.py", "kind": "module", "label": "rom.py", "language": "py", "sha256": "7a4f5343c0d3ba4d", "symbol_count": 26, "symbols": [{"kind": "function", "line": 19, "name": "_sha", "signature": "def _sha(data)"}, {"kind": "function", "line": 23, "name": "pack_grid", "signature": "def pack_grid(grid)"}, {"kind": "function", "line": 28, "name": "unpack_grid", "signature": "def unpack_grid(data, shape)"}, {"kind": "function", "line": 34, "name": "_json_bytes", "signature": "def _json_bytes(obj)"}, {"kind": "class", "line": 38, "name": "ROMWriter", "signature": "class ROMWriter"}, {"kind": "class", "line": 141, "name": "ROM", "signature": "class ROM"}, {"kind": "method", "line": 39, "name": "__init__", "signature": "def __init__(self, path, engine)"}, {"kind": "method", "line": 52, "name": "set_seed", "signature": "def set_seed(self, grid)"}, {"kind": "method", "line": 55, "name": "add_checkpoint", "signature": "def add_checkpoint(self, gen, grid)"}, {"kind": "method", "line": 60, "name": "add_metrics", "signature": "def add_metrics(self, gen, alive, delta, entropy, coherence, score)"}, {"kind": "method", "line": 71, "name": "add_event", "signature": "def add_event(self, gen, kind)"}, {"kind": "method", "line": 74, "name": "set_architecture", "signature": "def set_architecture(self, architecture)"}, {"kind": "method", "line": 77, "name": "set_validation", "signature": "def set_validation(self, validation)"}, {"kind": "method", "line": 80, "name": "set_discovery", "signature": "def set_discovery(self, discovery)"}, {"kind": "method", "line": 83, "name": "close", "signature": "def close(self)"}, {"kind": "method", "line": 142, "name": "__init__", "signature": "def __init__(self, path, verify)"}, {"kind": "method", "line": 164, "name": "_optional_json", "signature": "def _optional_json(self, name)"}, {"kind": "method", "line": 169, "name": "_parse_metrics", "signature": "def _parse_metrics(self)"}, {"kind": "method", "line": 177, "name": "width", "signature": "def width(self)"}, {"kind": "method", "line": 181, "name": "height", "signature": "def height(self)"}, {"kind": "method", "line": 185, "name": "wrap", "signature": "def wrap(self)"}, {"kind": "method", "line": 188, "name": "verify_integrity", "signature": "def verify_integrity(self)"}, {"kind": "method", "line": 196, "name": "seed", "signature": "def seed(self)"}, {"kind": "method", "line": 199, "name": "checkpoint_gens", "signature": "def checkpoint_gens(self)"}, {"kind": "method", "line": 202, "name": "checkpoint_grid", "signature": "def checkpoint_grid(self, gen)"}, {"kind": "method", "line": 206, "name": "has_checkpoint", "signature": "def has_checkpoint(self, gen)"}]}, {"doc": "External verification: the universe executes, an independent spec judges.", "id": "srcad/verifier.py", "kind": "module", "label": "verifier.py", "language": "py", "sha256": "eeebcbe7308d71a4", "symbol_count": 11, "symbols": [{"kind": "class", "line": 24, "name": "GridReplayer", "signature": "class GridReplayer"}, {"kind": "function", "line": 34, "name": "decode_region", "signature": "def decode_region(grid, region, mode)"}, {"kind": "function", "line": 49, "name": "inject_bits", "signature": "def inject_bits(grid, port, bits, pattern, spacing)"}, {"kind": "function", "line": 64, "name": "run_program", "signature": "def run_program(replayer, architecture, input_bits, settle, gen)"}, {"kind": "function", "line": 99, "name": "expected_output", "signature": "def expected_output(program)"}, {"kind": "function", "line": 109, "name": "truth_table", "signature": "def truth_table(fn, nbits)"}, {"kind": "function", "line": 117, "name": "verify_architecture", "signature": "def verify_architecture(replayer, architecture, spec, nbits, settle)"}, {"kind": "function", "line": 133, "name": "glider_architecture", "signature": "def glider_architecture(origin, travel)"}, {"kind": "function", "line": 157, "name": "selftest", "signature": "def selftest()"}, {"kind": "method", "line": 25, "name": "__init__", "signature": "def __init__(self, grid, wrap)"}, {"kind": "method", "line": 30, "name": "grid_at", "signature": "def grid_at(self, gen)"}]}, {"id": "tests/test_conway.py", "kind": "module", "label": "test_conway.py", "language": "py", "sha256": "a522dc6a9f7dae1e", "symbol_count": 5, "symbols": [{"kind": "function", "line": 6, "name": "test_block_still_life", "signature": "def test_block_still_life()"}, {"kind": "function", "line": 11, "name": "test_blinker_period_two", "signature": "def test_blinker_period_two()"}, {"kind": "function", "line": 19, "name": "test_glider_translates", "signature": "def test_glider_translates()"}, {"kind": "function", "line": 29, "name": "test_batch_matches_single", "signature": "def test_batch_matches_single()"}, {"kind": "function", "line": 37, "name": "test_wrap_boundary_shape", "signature": "def test_wrap_boundary_shape()"}]}, {"id": "tests/test_discovery.py", "kind": "module", "label": "test_discovery.py", "language": "py", "sha256": "032b6f3fc6ba0883", "symbol_count": 2, "symbols": [{"kind": "function", "line": 4, "name": "test_engine_runs_and_archives", "signature": "def test_engine_runs_and_archives()"}, {"kind": "function", "line": 15, "name": "test_resize_keeps_consistency", "signature": "def test_resize_keeps_consistency()"}]}, {"id": "tests/test_formal.py", "kind": "module", "label": "test_formal.py", "language": "py", "sha256": "23b3e26576e04d5d", "symbol_count": 4, "symbols": [{"kind": "function", "line": 7, "name": "_flat", "signature": "def _flat(grid)"}, {"kind": "function", "line": 11, "name": "test_unrolled_life_matches_numpy_on_random_5x5", "signature": "def test_unrolled_life_matches_numpy_on_random_5x5()"}, {"kind": "function", "line": 19, "name": "test_unrolled_life_two_steps_matches_numpy", "signature": "def test_unrolled_life_two_steps_matches_numpy()"}, {"kind": "function", "line": 27, "name": "test_parity3_matches_definition", "signature": "def test_parity3_matches_definition()"}]}, {"id": "tests/test_found.py", "kind": "module", "label": "test_found.py", "language": "py", "sha256": "b59dc307ecca04a5", "symbol_count": 2, "symbols": [{"kind": "function", "line": 11, "name": "test_found_rom_roundtrip", "signature": "def test_found_rom_roundtrip(tmp_path)"}, {"kind": "function", "line": 31, "name": "test_badges", "signature": "def test_badges()"}]}, {"id": "tests/test_functional.py", "kind": "module", "label": "test_functional.py", "language": "py", "sha256": "2de14272753091d9", "symbol_count": 2, "symbols": [{"kind": "function", "line": 6, "name": "test_architecture_ports_inside_grid", "signature": "def test_architecture_ports_inside_grid()"}, {"kind": "function", "line": 17, "name": "test_empty_seed_finds_nothing", "signature": "def test_empty_seed_finds_nothing()"}]}, {"id": "tests/test_laws.py", "kind": "module", "label": "test_laws.py", "language": "py", "sha256": "9bd91ff6cb4fe2e5", "symbol_count": 9, "symbols": [{"kind": "function", "line": 15, "name": "_flat", "signature": "def _flat(grid)"}, {"kind": "function", "line": 19, "name": "_literal", "signature": "def _literal(cells)"}, {"kind": "function", "line": 38, "name": "test_empty_stays_empty", "signature": "def test_empty_stays_empty()"}, {"kind": "function", "line": 43, "name": "test_block_is_still_life", "signature": "def test_block_is_still_life()"}, {"kind": "function", "line": 48, "name": "test_blinker_period_two", "signature": "def test_blinker_period_two()"}, {"kind": "function", "line": 53, "name": "test_nand_11", "signature": "def test_nand_11()"}, {"kind": "function", "line": 58, "name": "test_nand_10", "signature": "def test_nand_10()"}, {"kind": "function", "line": 63, "name": "test_xor_11", "signature": "def test_xor_11()"}, {"kind": "function", "line": 68, "name": "test_parity3_odd_count", "signature": "def test_parity3_odd_count()"}]}, {"id": "tests/test_rom.py", "kind": "module", "label": "test_rom.py", "language": "py", "sha256": "fb71378bcf21a2de", "symbol_count": 2, "symbols": [{"kind": "function", "line": 8, "name": "test_rom_roundtrip_and_replay", "signature": "def test_rom_roundtrip_and_replay(tmp_path)"}, {"kind": "function", "line": 53, "name": "test_rom_integrity_detects_corruption", "signature": "def test_rom_integrity_detects_corruption(tmp_path)"}]}, {"id": "tests/test_verifier.py", "kind": "module", "label": "test_verifier.py", "language": "py", "sha256": "ff599341ffa4003b", "symbol_count": 3, "symbols": [{"kind": "function", "line": 6, "name": "test_glider_wire_selftest", "signature": "def test_glider_wire_selftest()"}, {"kind": "function", "line": 11, "name": "test_decode_region_modes", "signature": "def test_decode_region_modes()"}, {"kind": "function", "line": 20, "name": "test_specs_truth_tables", "signature": "def test_specs_truth_tables()"}]}, {"id": "verify.py", "kind": "module", "label": "verify.py", "language": "py", "sha256": "14979bbbfb155840", "symbol_count": 1, "symbols": [{"kind": "function", "line": 13, "name": "main", "signature": "def main()"}]}], "type": "CodePropertyGraph", "version": "1.0"}
```

---

## Architecture Reference

### PY (26 files)

#### `__init__.py`
**Path:** `app/__init__.py`

*No symbols extracted*

#### `live.py`
**Path:** `app/live.py`
**File Doc:** *Live multi-universe training view.*

**Functions:**
- `cycle_preset` (line 30) `def cycle_preset(n, direction)`
- `_save_best` (line 42) `def _save_best(engine, out_dir, generations)`
- `_save_finding` (line 72) `def _save_finding(seed, finding, probe, engine, out_dir)`
- `run_live` (line 104) `def run_live(args)`

#### `main.py`
**Path:** `app/main.py`

**Functions:**
- `main` (line 7) `def main(argv)`

#### `player.py`
**Path:** `app/player.py`
**File Doc:** *Pygame ROM player: timeline, zoom, overlays, branching-free replay.*

**Functions:**
- `_port_color` (line 34) `def _port_color(name)`
- `_validation_badge` (line 42) `def _validation_badge(validation)`
- `run_player` (line 57) `def run_player(args)`
- `fit_zoom` (line 94) `def fit_zoom()`
- `center` (line 103) `def center()`
- `gen_to_x` (line 112) `def gen_to_x(g)`
- `x_to_gen` (line 117) `def x_to_gen(x)`

#### `renderer.py`
**Path:** `app/renderer.py`
**File Doc:** *Shared pygame rendering helpers.*

**Classes:**
- `UniverseView` (line 71) `class UniverseView`

**Functions:**
- `layout` (line 27) `def layout(n)`
- `score_color` (line 34) `def score_color(score)`
- `fingerprint_color` (line 45) `def fingerprint_color(fp)`
- `_rgb` (line 54) `def _rgb(grid, prev)`
- `grid_surface` (line 66) `def grid_surface(grid, prev)`
- `draw_text` (line 105) `def draw_text(screen, font, text, pos, color)`
- `draw_panel` (line 111) `def draw_panel(screen, font, title, lines, origin)`

**Methods:**
- `compose` (line 72) `def compose(self, grids, prev)`

#### `discover.py`
**Path:** `discover.py`

**Functions:**
- `main` (line 10) `def main()`

#### `play.py`
**Path:** `play.py`

*No symbols extracted*

#### `__init__.py`
**Path:** `srcad/__init__.py`
**File Doc:** *SRCAD: Self-Referential Cellular Architecture Discovery.*

*No symbols extracted*

#### `conway.py`
**Path:** `srcad/conway.py`
**File Doc:** *Batched Conway's Game of Life engine (B3/S23) on numpy arrays.*

**Functions:**
- `step` (line 8) `def step(grid, wrap)` - *Advance one generation. Accepts (H, W) or (N, H, W) boolean arrays.*
- `evolve` (line 25) `def evolve(grid, generations, wrap)`
- `random_seed` (line 32) `def random_seed(height, width, density, rng)`
- `batch_random` (line 37) `def batch_random(n, height, width, density, rng)`
- `stamp` (line 42) `def stamp(grid, pattern, x, y)` - *OR a 2D pattern into a grid at (x, y), clipped to bounds. Works batched.*
- `extract` (line 56) `def extract(grid, x, y, h, w)`

#### `discovery.py`
**Path:** `srcad/discovery.py`
**File Doc:** *Evolutionary discovery engine with episodic (MAP-Elites style) memory.*

**Classes:**
- `EpisodicArchive` (line 13) `class EpisodicArchive`
- `DiscoveryEngine` (line 60) `class DiscoveryEngine`

**Methods:**
- `__init__` (line 14) `def __init__(self, alive_bins, entropy_bins, coherence_bins)`
- `key` (line 22) `def key(self, alive, entropy, coherence)`
- `offer` (line 28) `def offer(self, seed, score, meta)`
- `sample` (line 41) `def sample(self, rng, n)`
- `best` (line 48) `def best(self)`
- `top` (line 53) `def top(self, k)`
- `__len__` (line 56) `def __len__(self)`
- `__init__` (line 61) `def __init__(self, universes, height, width, horizon, density, elite_frac, mutation_rate, immigrant_rate, block_size, seed, wrap)`
- `_fingerprints` (line 108) `def _fingerprints(seeds)`
- `species_count` (line 118) `def species_count(self)`
- `step` (line 121) `def step(self)`
- `_complete` (line 136) `def _complete(self, idx)`
- `_elite_pool` (line 161) `def _elite_pool(self, k)`
- `_breed` (line 171) `def _breed(self, idx)`
- `_mutate` (line 200) `def _mutate(self, i)`
- `resize` (line 228) `def resize(self, n)`
- `snapshot` (line 265) `def snapshot(self)`

#### `formal.py`
**Path:** `srcad/formal.py`
**File Doc:** *Pure-Python reference semantics, translatable to Lean by TestMe.*

**Functions:**
- `gate_nand` (line 6) `def gate_nand(a, b)`
- `gate_xor` (line 12) `def gate_xor(a, b)`
- `parity3` (line 16) `def parity3(a, b, c)`
- `cell5` (line 20) `def cell5(cells, r, c)`
- `next_cell5` (line 26) `def next_cell5(cells, r, c)`
- `life_step_5x5` (line 37) `def life_step_5x5(cells)`
- `life_step2_5x5` (line 47) `def life_step2_5x5(cells)`

#### `functional.py`
**Path:** `srcad/functional.py`
**File Doc:** *Functional probing: does an emergent configuration implement a known gate?*

**Classes:**
- `FunctionalProbe` (line 10) `class FunctionalProbe`

**Functions:**
- `matches` (line 66) `def matches(outs, fn)`

**Methods:**
- `__init__` (line 11) `def __init__(self, specs, settle, settle_delta, margin, port_size, decoy_shift)`
- `architecture` (line 29) `def architecture(self, shape, settle, out_shift)`
- `evaluate` (line 48) `def evaluate(self, seed)`

#### `metrics.py`
**Path:** `srcad/metrics.py`
**File Doc:** *Crystallization metrics over Game of Life configurations.*

**Functions:**
- `_as_batch` (line 8) `def _as_batch(grid)`
- `alive_fraction` (line 13) `def alive_fraction(grid)`
- `change_fraction` (line 17) `def change_fraction(a, b)`
- `block_entropy` (line 23) `def block_entropy(grid, block)`
- `spatial_coherence` (line 37) `def spatial_coherence(grid)`
- `crystallization` (line 48) `def crystallization(alive, delta, entropy, coherence, alive_target, alive_width, entropy_target, entropy_width)`
- `summarize` (line 74) `def summarize(grid, prev, block)`

#### `recorder.py`
**Path:** `srcad/recorder.py`
**File Doc:** *Records a candidate evolution into an SRR ROM.*

**Classes:**
- `BasicEventDetector` (line 18) `class BasicEventDetector`

**Functions:**
- `record_candidate` (line 69) `def record_candidate(path, seed, generations, checkpoint_interval, discovery, architecture, validation, event_interval, engine_meta, wrap)`

**Methods:**
- `__init__` (line 19) `def __init__(self, interval, history, quiet_delta)`
- `__call__` (line 29) `def __call__(self, gen, grid, prev, row)`

#### `replay.py`
**Path:** `srcad/replay.py`
**File Doc:** *Deterministic replay with seeking, plus branching execution sessions.*

**Classes:**
- `Replayer` (line 14) `class Replayer`
- `ExecutionSession` (line 40) `class ExecutionSession` - *A branch off a ROM: inject a program and run it without touching evidence.*

**Methods:**
- `__init__` (line 15) `def __init__(self, rom)`
- `grid_at` (line 20) `def grid_at(self, gen)`
- `invalidate` (line 35) `def invalidate(self)`
- `__init__` (line 43) `def __init__(self, replayer, architecture, base_gen)`
- `run` (line 56) `def run(self, program)`
- `save` (line 80) `def save(self, path)`

#### `rom.py`
**Path:** `srcad/rom.py`
**File Doc:** *SRCAD Replay ROM (.srr): a zip container of scientific evidence.*

**Classes:**
- `ROMWriter` (line 38) `class ROMWriter`
- `ROM` (line 141) `class ROM`

**Functions:**
- `_sha` (line 19) `def _sha(data)`
- `pack_grid` (line 23) `def pack_grid(grid)`
- `unpack_grid` (line 28) `def unpack_grid(data, shape)`
- `_json_bytes` (line 34) `def _json_bytes(obj)`

**Methods:**
- `__init__` (line 39) `def __init__(self, path, engine)`
- `set_seed` (line 52) `def set_seed(self, grid)`
- `add_checkpoint` (line 55) `def add_checkpoint(self, gen, grid)`
- `add_metrics` (line 60) `def add_metrics(self, gen, alive, delta, entropy, coherence, score)`
- `add_event` (line 71) `def add_event(self, gen, kind)`
- `set_architecture` (line 74) `def set_architecture(self, architecture)`
- `set_validation` (line 77) `def set_validation(self, validation)`
- `set_discovery` (line 80) `def set_discovery(self, discovery)`
- `close` (line 83) `def close(self)`
- `__init__` (line 142) `def __init__(self, path, verify)`
- `_optional_json` (line 164) `def _optional_json(self, name)`
- `_parse_metrics` (line 169) `def _parse_metrics(self)`
- `width` (line 177) `def width(self)`
- `height` (line 181) `def height(self)`
- `wrap` (line 185) `def wrap(self)`
- `verify_integrity` (line 188) `def verify_integrity(self)`
- `seed` (line 196) `def seed(self)`
- `checkpoint_gens` (line 199) `def checkpoint_gens(self)`
- `checkpoint_grid` (line 202) `def checkpoint_grid(self, gen)`
- `has_checkpoint` (line 206) `def has_checkpoint(self, gen)`

#### `verifier.py`
**Path:** `srcad/verifier.py`
**File Doc:** *External verification: the universe executes, an independent spec judges.*

**Classes:**
- `GridReplayer` (line 24) `class GridReplayer`

**Functions:**
- `decode_region` (line 34) `def decode_region(grid, region, mode)`
- `inject_bits` (line 49) `def inject_bits(grid, port, bits, pattern, spacing)`
- `run_program` (line 64) `def run_program(replayer, architecture, input_bits, settle, gen)`
- `expected_output` (line 99) `def expected_output(program)`
- `truth_table` (line 109) `def truth_table(fn, nbits)`
- `verify_architecture` (line 117) `def verify_architecture(replayer, architecture, spec, nbits, settle)`
- `glider_architecture` (line 133) `def glider_architecture(origin, travel)`
- `selftest` (line 157) `def selftest()`

**Methods:**
- `__init__` (line 25) `def __init__(self, grid, wrap)`
- `grid_at` (line 30) `def grid_at(self, gen)`

#### `test_conway.py`
**Path:** `tests/test_conway.py`

**Functions:**
- `test_block_still_life` (line 6) `def test_block_still_life()`
- `test_blinker_period_two` (line 11) `def test_blinker_period_two()`
- `test_glider_translates` (line 19) `def test_glider_translates()`
- `test_batch_matches_single` (line 29) `def test_batch_matches_single()`
- `test_wrap_boundary_shape` (line 37) `def test_wrap_boundary_shape()`

#### `test_discovery.py`
**Path:** `tests/test_discovery.py`

**Functions:**
- `test_engine_runs_and_archives` (line 4) `def test_engine_runs_and_archives()`
- `test_resize_keeps_consistency` (line 15) `def test_resize_keeps_consistency()`

#### `test_formal.py`
**Path:** `tests/test_formal.py`

**Functions:**
- `_flat` (line 7) `def _flat(grid)`
- `test_unrolled_life_matches_numpy_on_random_5x5` (line 11) `def test_unrolled_life_matches_numpy_on_random_5x5()`
- `test_unrolled_life_two_steps_matches_numpy` (line 19) `def test_unrolled_life_two_steps_matches_numpy()`
- `test_parity3_matches_definition` (line 27) `def test_parity3_matches_definition()`

#### `test_found.py`
**Path:** `tests/test_found.py`

**Functions:**
- `test_found_rom_roundtrip` (line 11) `def test_found_rom_roundtrip(tmp_path)`
- `test_badges` (line 31) `def test_badges()`

#### `test_functional.py`
**Path:** `tests/test_functional.py`

**Functions:**
- `test_architecture_ports_inside_grid` (line 6) `def test_architecture_ports_inside_grid()`
- `test_empty_seed_finds_nothing` (line 17) `def test_empty_seed_finds_nothing()`

#### `test_laws.py`
**Path:** `tests/test_laws.py`

**Functions:**
- `_flat` (line 15) `def _flat(grid)`
- `_literal` (line 19) `def _literal(cells)`
- `test_empty_stays_empty` (line 38) `def test_empty_stays_empty()`
- `test_block_is_still_life` (line 43) `def test_block_is_still_life()`
- `test_blinker_period_two` (line 48) `def test_blinker_period_two()`
- `test_nand_11` (line 53) `def test_nand_11()`
- `test_nand_10` (line 58) `def test_nand_10()`
- `test_xor_11` (line 63) `def test_xor_11()`
- `test_parity3_odd_count` (line 68) `def test_parity3_odd_count()`

#### `test_rom.py`
**Path:** `tests/test_rom.py`

**Functions:**
- `test_rom_roundtrip_and_replay` (line 8) `def test_rom_roundtrip_and_replay(tmp_path)`
- `test_rom_integrity_detects_corruption` (line 53) `def test_rom_integrity_detects_corruption(tmp_path)`

#### `test_verifier.py`
**Path:** `tests/test_verifier.py`

**Functions:**
- `test_glider_wire_selftest` (line 6) `def test_glider_wire_selftest()`
- `test_decode_region_modes` (line 11) `def test_decode_region_modes()`
- `test_specs_truth_tables` (line 20) `def test_specs_truth_tables()`

#### `verify.py`
**Path:** `verify.py`

**Functions:**
- `main` (line 13) `def main()`

### SH (1 files)

#### `install.sh`
**Path:** `install.sh`

*No symbols extracted*
