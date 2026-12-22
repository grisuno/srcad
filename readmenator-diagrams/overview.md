```mermaid
graph LR
    app["app"]
    srcad_formal["srcad: formal"]
    srcad_rom["srcad: rom"]
    srcad_discovery["srcad: discovery"]
    app -- "calls into" --> srcad_rom
    app -- "calls into" --> srcad_discovery
    srcad_rom -- "depends on" --> srcad_formal
    srcad_discovery -- "calls into" --> srcad_rom
    click app href "./app.md" "Details"
    click srcad_formal href "./srcad_formal.md" "Details"
```

## Details

Static architecture map of 27 files (py, sh) in 4 components: app, srcad: formal, srcad: rom, srcad: discovery. Structure is extracted statically without LLM calls; component prose may be enriched locally.

### app (1)

app groups 8 files (py) around FunctionalProbe, __init__, architecture, evaluate, matches. Live multi-universe training view.

**Related Classes/Methods**:

- <a href="../srcad/functional.py">srcad/functional.py::FunctionalProbe</a>
- <a href="../srcad/functional.py#L11-L28">srcad/functional.py::__init__</a>
- <a href="../srcad/functional.py#L29-L47">srcad/functional.py::architecture</a>
- <a href="../srcad/functional.py#L48-L65">srcad/functional.py::evaluate</a>
- <a href="../srcad/functional.py#L66-L91">srcad/functional.py::matches</a>
- <a href="../app/live.py#L30-L41">app/live.py::cycle_preset</a>
- <a href="../app/live.py#L42-L71">app/live.py::_save_best</a>
- <a href="../app/live.py#L72-L103">app/live.py::_save_finding</a>

### srcad: formal (2)

srcad: formal groups 6 files (py) around gate_nand, gate_xor, parity3, cell5, next_cell5. SRCAD: Self-Referential Cellular Architecture Discovery.

**Related Classes/Methods**:

- <a href="../srcad/formal.py#L6-L11">srcad/formal.py::gate_nand</a>
- <a href="../srcad/formal.py#L12-L15">srcad/formal.py::gate_xor</a>
- <a href="../srcad/formal.py#L16-L19">srcad/formal.py::parity3</a>
- <a href="../srcad/formal.py#L20-L25">srcad/formal.py::cell5</a>
- <a href="../srcad/formal.py#L26-L36">srcad/formal.py::next_cell5</a>
- <a href="../srcad/formal.py#L37-L46">srcad/formal.py::life_step_5x5</a>
- <a href="../srcad/formal.py#L47-L48">srcad/formal.py::life_step2_5x5</a>
- <a href="../tests/test_conway.py#L6-L10">tests/test_conway.py::test_block_still_life</a>

### srcad: rom (3)

srcad: rom groups 5 files (py) around _sha, pack_grid, unpack_grid, _json_bytes, ROMWriter. Records a candidate evolution into an SRR ROM.

**Related Classes/Methods**:

- <a href="../srcad/rom.py#L19-L22">srcad/rom.py::_sha</a>
- <a href="../srcad/rom.py#L23-L27">srcad/rom.py::pack_grid</a>
- <a href="../srcad/rom.py#L28-L33">srcad/rom.py::unpack_grid</a>
- <a href="../srcad/rom.py#L34-L37">srcad/rom.py::_json_bytes</a>
- <a href="../srcad/rom.py">srcad/rom.py::ROMWriter</a>
- <a href="../srcad/rom.py#L39-L51">srcad/rom.py::__init__</a>
- <a href="../srcad/rom.py#L52-L54">srcad/rom.py::set_seed</a>
- <a href="../srcad/rom.py#L55-L59">srcad/rom.py::add_checkpoint</a>

### srcad: discovery (4)

srcad: discovery groups 3 files (py) around EpisodicArchive, __init__, key, offer, sample. Evolutionary discovery engine with episodic (MAP-Elites style) memory.

**Related Classes/Methods**:

- <a href="../srcad/discovery.py">srcad/discovery.py::EpisodicArchive</a>
- <a href="../srcad/discovery.py#L14-L21">srcad/discovery.py::__init__</a>
- <a href="../srcad/discovery.py#L22-L27">srcad/discovery.py::key</a>
- <a href="../srcad/discovery.py#L28-L40">srcad/discovery.py::offer</a>
- <a href="../srcad/discovery.py#L41-L47">srcad/discovery.py::sample</a>
- <a href="../srcad/discovery.py#L48-L52">srcad/discovery.py::best</a>
- <a href="../srcad/discovery.py#L53-L55">srcad/discovery.py::top</a>
- <a href="../srcad/discovery.py#L56-L59">srcad/discovery.py::__len__</a>
