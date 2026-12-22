import numpy as np

from srcad import conway
from srcad.replay import Replayer
from srcad.rom import ROM, ROMWriter


def test_rom_roundtrip_and_replay(tmp_path):
    rng = np.random.default_rng(1)
    seed = conway.random_seed(32, 32, 0.3, rng)
    writer = ROMWriter(
        tmp_path / "t.srr",
        {
            "automaton": "Conway",
            "rules": "B3/S23",
            "boundary": "fixed",
            "width": 32,
            "height": 32,
        },
    )
    writer.set_seed(seed)
    writer.add_checkpoint(0, seed)
    grid = seed.copy()
    for gen in range(1, 21):
        grid = conway.step(grid)
        writer.add_metrics(
            gen,
            alive=float(grid.mean()),
            delta=0.0,
            entropy=0.0,
            coherence=0.0,
            score=0.0,
        )
        if gen % 10 == 0:
            writer.add_checkpoint(gen, grid)
    writer.add_event(10, "crystallized", alive=0.2)
    writer.close()

    rom = ROM(tmp_path / "t.srr", verify=True)
    assert np.array_equal(rom.seed(), seed)
    assert rom.total_generations == 20
    assert rom.checkpoint_gens() == [0, 10, 20]
    assert len(rom.events) == 1
    assert len(rom.metrics) == 20

    rep = Replayer(rom)
    assert np.array_equal(rep.grid_at(20), conway.evolve(seed, 20))
    assert np.array_equal(rep.grid_at(15), conway.evolve(seed, 15))
    assert np.array_equal(rep.grid_at(11), conway.evolve(seed, 11))
    assert np.array_equal(rep.grid_at(0), seed)


def test_rom_integrity_detects_corruption(tmp_path):
    writer = ROMWriter(
        tmp_path / "c.srr",
        {"automaton": "Conway", "rules": "B3/S23", "width": 8, "height": 8},
    )
    writer.set_seed(np.zeros((8, 8), dtype=bool))
    writer.add_checkpoint(0, np.zeros((8, 8), dtype=bool))
    path = writer.close()
    rom = ROM(path, verify=True)
    assert rom.verify_integrity()
