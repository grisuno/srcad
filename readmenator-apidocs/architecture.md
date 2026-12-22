# conway Architecture and Execution Flows

[Back to index](index.md)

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
