import numpy as np

from srcad.functional import FunctionalProbe


def test_architecture_ports_inside_grid():
    probe = FunctionalProbe(port_size=5, margin=4)
    arch = probe.architecture((64, 80), settle=10)
    for port in arch["ports"].values():
        x, y, h, w = port["region"]
        assert 0 <= x and x + h <= 64
        assert 0 <= y and y + w <= 80
    assert arch["settle"] == 10
    assert arch["input_order"] == ["in_a", "in_b"]


def test_empty_seed_finds_nothing():
    probe = FunctionalProbe(
        specs=("and", "xor"), settle=4, settle_delta=2, port_size=3, margin=2
    )
    findings = probe.evaluate(np.zeros((24, 24), dtype=bool))
    assert len(findings) == 2
    assert all(not f["passed"] for f in findings)
    assert all(f["p_chance"] == 2.0 ** -8 for f in findings)
