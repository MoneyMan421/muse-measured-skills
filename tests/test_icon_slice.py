import sys
from pathlib import Path

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import icon_slice as isl


def make_sheet(path: Path, w=400, h=300):
    Image.new("RGB", (w, h), (16, 16, 40)).save(path)


def test_slice_grid(tmp_path):
    sheet = tmp_path / "sheet.png"
    make_sheet(sheet)
    written = isl.slice_sheet(str(sheet), rows=3, cols=4, out_dir=str(tmp_path / "out"))
    assert len(written) == 12
    with Image.open(written[0]) as im:
        assert im.size == (100, 100)


def test_slice_preset_names_and_sizes(tmp_path):
    sheet = tmp_path / "sheet.png"
    make_sheet(sheet, 1600, 1600)
    out = tmp_path / "out"
    written = isl.slice_sheet(str(sheet), rows=4, cols=3, out_dir=str(out),
                              names=isl.APP12, sizes=[64])
    assert len(written) == 24
    assert (out / "phone.png").exists()
    assert (out / "app-store.png").exists()
    with Image.open(out / "64" / "phone.png") as im:
        assert im.size == (64, 64)


def test_slice_name_count_mismatch(tmp_path):
    sheet = tmp_path / "sheet.png"
    make_sheet(sheet)
    try:
        isl.slice_sheet(str(sheet), rows=2, cols=2, out_dir=str(tmp_path / "o"),
                        names=["only-one"])
        raise AssertionError("expected ValueError")
    except ValueError:
        pass
