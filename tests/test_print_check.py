import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import print_check as pc


def test_effective_dpi():
    assert pc.effective_dpi(3000, 10) == 300
    assert abs(pc.effective_dpi(1024, 6.826) - 150) < 1


def test_dpi_verdict():
    assert pc.dpi_verdict(150)[0] == pc.PASS
    assert pc.dpi_verdict(300)[0] == pc.PASS
    assert pc.dpi_verdict(100)[0] == pc.UNMEASURED


def test_text_verdict_close():
    assert pc.text_verdict(2.0, 1.0)[0] == pc.PASS
    assert pc.text_verdict(1.0, 1.0)[0] == pc.UNMEASURED


def test_text_verdict_3m():
    assert pc.text_verdict(5.0, 3.0)[0] == pc.PASS
    assert pc.text_verdict(4.0, 3.0)[0] == pc.PARTIAL
    assert pc.text_verdict(3.0, 3.0)[0] == pc.FAIL


def test_text_verdict_reversed_penalty():
    # 2.4 mm plain passes at 1 m; reversed, its penalised size is
    # 2.4/0.3528 - 3.9 = 2.90 pt = 1.02 mm -> below the measured row.
    assert pc.text_verdict(2.4, 1.0)[0] == pc.PASS
    assert pc.text_verdict(2.4, 1.0, reversed_text=True)[0] == pc.UNMEASURED


def test_upscale_verdicts():
    assert pc.upscale_verdict("lanczos", 4)[0] == pc.PASS
    assert pc.upscale_verdict("lanczos", 8)[0] == pc.UNMEASURED
    assert pc.upscale_verdict("real-esrgan", 1)[0] == pc.PASS
    assert pc.upscale_verdict("real-esrgan", 2)[0] == pc.NOT_DEFENSIBLE
    assert pc.upscale_verdict("topaz", 2)[0] == pc.UNMEASURED


def test_mug_verdict():
    assert pc.mug_verdict(0)[0] == pc.PASS
    assert pc.mug_verdict(13)[0] == pc.PASS
    assert pc.mug_verdict(40)[0] == pc.FAIL


def test_check_combines():
    out = pc.check(4500, 5400, 381, 457.2, distance_m=1.0, text_mm=3.0,
                   upscale="lanczos:4", mug_offset_mm=5)
    assert out["dpi_verdict"] == pc.PASS
    kinds = {c["check"] for c in out["checks"]}
    assert kinds == {"text_legibility", "upscale", "mug_safe_zone"}


def test_case_text_verdict():
    assert pc.case_text_verdict(1.255)[0] == pc.PASS
    assert pc.case_text_verdict(6.554)[0] == pc.PASS
    assert pc.case_text_verdict(1.0)[0] == pc.UNMEASURED


def test_case_edge_verdict():
    assert pc.case_edge_verdict("lanczos")[0] == pc.PASS
    assert pc.case_edge_verdict("real-esrgan")[0] == pc.COST
    assert pc.case_edge_verdict("topaz")[0] == pc.UNMEASURED


def test_check_case_combines():
    out = pc.check(1004, 2240, 70, 156, text_mm=1.3,
                   upscale="real-esrgan:4", case=True)
    kinds = {c["check"]: c["verdict"] for c in out["checks"]}
    assert kinds["case_text_25cm"] == pc.PASS
    assert kinds["case_edge_invention"] == pc.COST
