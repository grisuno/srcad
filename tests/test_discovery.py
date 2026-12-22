from srcad.discovery import DiscoveryEngine


def test_engine_runs_and_archives():
    engine = DiscoveryEngine(universes=4, height=24, width=24, horizon=8, seed=0)
    for _ in range(8 * 6):
        engine.step()
    assert engine.evaluations >= 4
    assert len(engine.archive) >= 1
    assert engine.best_score > 0
    assert engine.best_seed is not None
    assert engine.best_seed.shape == (24, 24)


def test_resize_keeps_consistency():
    engine = DiscoveryEngine(universes=2, height=16, width=16, horizon=4, seed=1)
    engine.resize(6)
    assert engine.n == 6
    assert engine.population.shape == (6, 16, 16)
    assert engine.current_seed.shape == (6, 16, 16)
    engine.resize(2)
    assert engine.population.shape == (2, 16, 16)
    assert engine.age.shape == (2,)
