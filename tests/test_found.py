from types import SimpleNamespace

import numpy as np

from app.live import _save_finding
from app.player import _validation_badge
from srcad.functional import FunctionalProbe
from srcad.rom import ROM


def test_found_rom_roundtrip(tmp_path):
    seed = np.zeros((32, 32), dtype=bool)
    probe = FunctionalProbe(settle=4, settle_delta=2, port_size=3, margin=2)
    finding = {
        "spec": "xor",
        "passed": True,
        "p_chance": 2.0 ** -8,
        "observations": {"4:primary": {"00": 0, "01": 1, "10": 1, "11": 0}},
    }
    engine = SimpleNamespace(horizon=8, evaluations=1, best_score=0.1, archive=[])
    path = _save_finding(seed, finding, probe, engine, tmp_path)
    assert path.exists()

    rom = ROM(path, verify=True)
    assert rom.validation["spec"] == "xor"
    assert rom.validation["passed"] is True
    assert rom.architecture["ports"]["out"]["region"]
    assert _validation_badge(rom.validation) == "FOUND · XOR"


def test_badges():
    assert _validation_badge(None) is None
    assert _validation_badge({"spec": "and", "passed": True}) == "FOUND · AND"
    assert _validation_badge({"spec": "and", "passed": False}) is None
    assert _validation_badge({"level": "CPU", "passed": True, "cpu": "8086"}) == "FOUND · CPU 8086"
    assert _validation_badge({"level": "CPU", "passed": True}) == "FOUND · CPU"
