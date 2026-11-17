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


def test_dE00_sharma_pair():
    # CIEDE2000 reference pair 1 (Sharma et al.): expected 2.0425
    d = pc._dE00((50.0, 2.6772, -79.7751), (50.0, 0.0, -82.7485))
    assert abs(d - 2.0425) < 0.001
    assert pc._dE00((50.0, 0.0, 0.0), (50.0, 0.0, 0.0)) == 0.0


def test_seam_verdict_bands():
    assert pc.seam_verdict(1.2, 0.5) == pc.CLEANLY
    assert pc.seam_verdict(2.17, 1.55) == pc.COST      # T9's damask figures
    assert pc.seam_verdict(31.78, 12.33) == pc.FAILS   # T9's botanical figures
    assert pc.seam_verdict(22.17, 3.22) == pc.FAILS    # T9's geometric figures


def _flat_tile(shift_right_half=0):
    """PG4's calibration form: a flat tile seamless by construction
    (shapes on a grid that wraps), optionally with its right half
    rolled — the guide's broken-tile control."""
    from PIL import Image, ImageDraw
    img = Image.new("RGB", (200, 200), (240, 235, 220))
    d = ImageDraw.Draw(img)
    for cx in (0, 100, 200):
        for cy in (0, 100, 200):
            d.ellipse([cx - 30, cy - 30, cx + 30, cy + 30], fill=(30, 60, 140))
    for cx in (50, 150):
        for cy in (50, 150):
            d.polygon([(cx, cy - 22), (cx + 22, cy), (cx, cy + 22), (cx - 22, cy)],
                      fill=(180, 60, 40))
    if shift_right_half:
        right = img.crop((100, 0, 200, 200))
        img.paste(right.crop((0, 200 - shift_right_half, 100, 200)), (100, 0))
        img.paste(right.crop((0, 0, 100, 200 - shift_right_half)), (100, shift_right_half))
    return img


def test_pattern_seam_synthetic():
    clean = pc.pattern_seam_check(_flat_tile())
    assert clean["verdict"] == pc.CLEANLY, clean["note"]
    broken = pc.pattern_seam_check(_flat_tile(shift_right_half=40))
    assert broken["verdict"] == pc.FAILS, broken["note"]


def test_oversize_upscale_verdicts():
    assert pc.upscale_verdict("lanczos", 6.0, 7632)[0] == pc.PASS
    assert pc.upscale_verdict("lanczos", 7.45, 7632)[0] == pc.PASS
    assert pc.upscale_verdict("lanczos", 8.0, 7632)[0] == pc.UNMEASURED
    # without an oversize target, T1's x4 ceiling still governs
    assert pc.upscale_verdict("lanczos", 6.0)[0] == pc.UNMEASURED
    v, note = pc.upscale_verdict("real-esrgan", 2.0, 7632)
    assert v == pc.NOT_DEFENSIBLE and "T10" in note
