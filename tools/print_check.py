#!/usr/bin/env python3
"""ProofBench print checker — Print-Ready AI's measured rules, applied.

Verdicts come from the guide's first-party tests (Print-Ready AI, §6):
  T1 upscale ladder · T2 150 vs 300 DPI · T4 legibility at physical size
  T5 mug wrap · T8 phone cases · T9 pattern seams · T10 oversize masters
  PG3 legibility floor (vision referee)
Where no test covers a case, the verdict is UNMEASURED — never a guess.

Usage:
  python tools/print_check.py IMAGE --print-width-mm 210 --print-height-mm 297 \
      --distance-m 1 [--text-mm 2.5] [--reversed] [--upscale lanczos:4] \
      [--target-width-px 7632] [--mug-offset-mm 10] [--case] [--pattern] [--json]
  --pattern runs the T9 seam check on IMAGE itself (a pattern tile).
"""
from __future__ import annotations

import argparse
import json
import math
import sys

PT_TO_MM = 0.3528

PASS = "PASS"
FAIL = "FAIL"
PARTIAL = "PARTIAL"
COST = "COST"
CLEANLY = "CLEANLY"
FAILS = "FAILS"
UNMEASURED = "UNMEASURED"
NOT_DEFENSIBLE = "NOT DEFENSIBLE"


def effective_dpi(px: float, inches: float) -> float:
    if inches <= 0:
        raise ValueError("print size must be positive")
    return px / inches


def dpi_verdict(dpi: float) -> tuple[str, str]:
    """T2: 150 DPI passes every pre-registered legibility criterion at
    0.5 m and 1 m in every combination. Below 150 was not a passing arm."""
    if dpi >= 150:
        return PASS, f"{dpi:.0f} DPI meets the T2 measured pass point (150 DPI)."
    return UNMEASURED, (
        f"{dpi:.0f} DPI is below the T2 measured pass point (150 DPI); "
        "the programme did not certify a lower floor."
    )


def text_verdict(height_mm: float, distance_m: float, reversed_text: bool = False) -> tuple[str, str]:
    """T4 + PG3. PG3 floor: <= 4 pt at every condition (left-censored).
    T4 on real AI lettering: at 0.5 m / 1 m nothing failed down to 1.63 mm;
    at 3 m the floor is 3.33 mm and the universal floor 4.52 mm.
    Reversed text carries a measured ~+3.9 pt-equivalent penalty."""
    eff_mm = height_mm
    note = ""
    if reversed_text:
        eff_pt = height_mm / PT_TO_MM - 3.9
        eff_mm = max(eff_pt, 0.0) * PT_TO_MM
        note = f" Reversed text judged at its penalised size ({eff_mm:.2f} mm equivalent, T4)."
    if distance_m <= 1.0:
        if eff_mm >= 1.63:
            return PASS, f"Text {height_mm:.2f} mm at {distance_m} m: nothing measured failed at or above 1.63 mm (T4)." + note
        return UNMEASURED, f"Text {height_mm:.2f} mm is below T4's smallest measured row (1.63 mm)." + note
    if distance_m <= 3.0:
        if eff_mm >= 4.52:
            return PASS, f"Text {height_mm:.2f} mm at {distance_m} m is at/above the 3 m universal floor (4.52 mm, T4)." + note
        if eff_mm >= 3.33:
            return PARTIAL, f"Text {height_mm:.2f} mm at {distance_m} m sits between the 3 m floor (3.33 mm) and the universal floor (4.52 mm): some measured lines failed here (T4)." + note
        return FAIL, f"Text {height_mm:.2f} mm at {distance_m} m is below the 3 m floor (3.33 mm, T4), where every measured failure was total." + note
    return UNMEASURED, f"Viewing distance {distance_m} m is beyond T4's measured range (max 3 m)."


def upscale_verdict(method: str, factor: float, target_width_px: int | None = None) -> tuple[str, str]:
    """T1: Lanczos invents 0.0/MP and is defensible to x4; Real-ESRGAN
    invents at every factor (32.5-3450.2/MP) — defensible at x1 only.
    T7: ESRGAN invention concentrates at file edges (2.119x face rate).
    T10 (oversize masters, target >= 6,500 px wide): Lanczos CONFIRMED to
    x7.45 at 0.0/MP on all arms; ESRGAN stays indefensible, its rates
    reading 0.25-32x its own x4 rate by resize direction and content."""
    m = method.strip().lower().replace("_", "-")
    oversize = target_width_px is not None and target_width_px >= 6500
    if m in ("lanczos", "lanczos3"):
        if oversize:
            if factor <= 7.45:
                return PASS, f"Lanczos x{factor:g} to a {target_width_px} px oversize master: within T10's confirmed range (max x7.45, 0.0 invented detail/MP on all arms)."
            return UNMEASURED, f"Lanczos x{factor:g}: beyond T10's measured oversize ceiling (x7.45)."
        if factor <= 4:
            return PASS, f"Lanczos x{factor:g}: within the T1 defensible range (max x4, 0.0 invented detail/MP at every factor)."
        return UNMEASURED, f"Lanczos x{factor:g}: beyond T1's largest measured factor (x4). For an oversize master (>= 6,500 px wide) pass --target-width-px: T10 extends the ceiling to x7.45."
    if m in ("real-esrgan", "realesrgan", "esrgan"):
        if factor <= 1:
            return PASS, "Real-ESRGAN x1: sharpening without upscale is the only defensible ESRGAN arm (T1)."
        note = (
            f"Real-ESRGAN x{factor:g}: invents detail at every factor (32.5-3450.2/MP, T1); "
            "invention concentrates at file edges at 2.119x the face rate (T7) — worst exactly where wraps and borders live."
        )
        if oversize:
            note += " At oversize widths its rates read 0.25-32x its own x4 rate by resize direction and content (T10) — indefensible in both directions."
        return NOT_DEFENSIBLE, note
    return UNMEASURED, f"Upscale method '{method}' was not in the T1/T10 ladders."


def mug_verdict(offset_from_centre_mm: float) -> tuple[str, str]:
    """T5: flat text on an 11 oz wrap reads at CER 0.0000 at every fill
    factor; failures are silhouette-edge occlusion only. The round-safe
    zone is the central 26 mm."""
    if abs(offset_from_centre_mm) <= 13:
        return PASS, "Text sits inside the central 26 mm round-safe zone (T5); on mugs, resolution is not the constraint."
    return FAIL, "Text sits outside the central 26 mm round-safe zone (T5); lines straddling the silhouette edges fail by occlusion."


def case_text_verdict(height_mm: float) -> tuple[str, str]:
    """T8 R2: at the 25 cm hand-held condition, case text read CER 0.0000
    through both pipelines down to the smallest line on the design,
    1.255 mm cap height — the floor is <= 1.255 mm, left-censored."""
    if height_mm >= 1.255:
        return PASS, f"Case text {height_mm:.3f} mm at 25 cm: at/above T8's smallest measured line (1.255 mm, CER 0.0000 through both pipelines)."
    return UNMEASURED, f"Case text {height_mm:.3f} mm is below T8's smallest measured line (1.255 mm)."


def case_edge_verdict(method: str) -> tuple[str, str]:
    """T8 R4: ESRGAN's invented detail gathers at a case file's edge
    (planted 1.115x the centre rate) and beside the camera cutout on
    detailed designs (2.282x — the test's only EDGE FAILS reading).
    Lanczos invents 0.0/MP everywhere."""
    m = method.strip().lower().replace("_", "-")
    if m in ("lanczos", "lanczos3"):
        return PASS, "Lanczos on a case file: verified 0.0 invented detail/MP on the planted centre region (T8 R4; the v15 audit scoped the claim to the measured region — programme-wide 0.0/MP rests on T1/T7)."
    if m in ("real-esrgan", "realesrgan", "esrgan"):
        return COST, (
            "Real-ESRGAN on a case file pays the edge cost (T8 R4): planted edge invention 1.115x the centre rate, "
            "and 2.282x beside the camera cutout on a detailed design (EDGE FAILS band). "
            "Keep faces, logos and fine text away from the cutout block, or use Lanczos."
        )
    return UNMEASURED, f"Upscale method '{method}' was not in T8's pipelines."


def check(px_w: int, px_h: int, print_w_mm: float, print_h_mm: float,
          distance_m: float = 1.0, text_mm: float | None = None,
          reversed_text: bool = False, upscale: str | None = None,
          mug_offset_mm: float | None = None, case: bool = False,
          target_width_px: int | None = None) -> dict:
    dpi_x = effective_dpi(px_w, print_w_mm / 25.4)
    dpi_y = effective_dpi(px_h, print_h_mm / 25.4)
    dpi = min(dpi_x, dpi_y)
    v, why = dpi_verdict(dpi)
    out = {
        "effective_dpi": round(dpi, 1),
        "dpi_verdict": v,
        "dpi_note": why,
        "checks": [],
    }
    if text_mm is not None:
        v, why = text_verdict(text_mm, distance_m, reversed_text)
        out["checks"].append({"check": "text_legibility", "verdict": v, "note": why})
    if upscale:
        method, _, f = upscale.partition(":")
        v, why = upscale_verdict(method, float(f) if f else 1.0, target_width_px)
        out["checks"].append({"check": "upscale", "verdict": v, "note": why})
    if mug_offset_mm is not None:
        v, why = mug_verdict(mug_offset_mm)
        out["checks"].append({"check": "mug_safe_zone", "verdict": v, "note": why})
    if case and text_mm is not None:
        v, why = case_text_verdict(text_mm)
        out["checks"].append({"check": "case_text_25cm", "verdict": v, "note": why})
    if case and upscale:
        method = upscale.partition(":")[0]
        v, why = case_edge_verdict(method)
        out["checks"].append({"check": "case_edge_invention", "verdict": v, "note": why})
    return out


def _srgb_to_lab(r: int, g: int, b: int) -> tuple[float, float, float]:
    def lin(c: int) -> float:
        c = c / 255.0
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    R, G, B = lin(r), lin(g), lin(b)
    X = (R * 0.4124 + G * 0.3576 + B * 0.1805) / 0.95047
    Y = R * 0.2126 + G * 0.7152 + B * 0.0722
    Z = (R * 0.0193 + G * 0.1192 + B * 0.9505) / 1.08883

    def f(t: float) -> float:
        return t ** (1 / 3) if t > 0.008856 else 7.787 * t + 16 / 116
    fx, fy, fz = f(X), f(Y), f(Z)
    return (116 * fy - 16, 500 * (fx - fy), 200 * (fy - fz))


def _dE00(lab1: tuple[float, float, float], lab2: tuple[float, float, float]) -> float:
    """CIEDE2000 colour difference (kL=kC=kH=1)."""
    L1, a1, b1 = lab1
    L2, a2, b2 = lab2
    C1 = math.hypot(a1, b1)
    C2 = math.hypot(a2, b2)
    Cbar = (C1 + C2) / 2
    G = 0.5 * (1 - math.sqrt(Cbar ** 7 / (Cbar ** 7 + 25 ** 7)))
    a1p, a2p = a1 * (1 + G), a2 * (1 + G)
    C1p = math.hypot(a1p, b1)
    C2p = math.hypot(a2p, b2)

    def hp(ap: float, b: float) -> float:
        if ap == 0 and b == 0:
            return 0.0
        h = math.degrees(math.atan2(b, ap))
        return h + 360 if h < 0 else h
    h1p, h2p = hp(a1p, b1), hp(a2p, b2)
    dLp = L2 - L1
    dCp = C2p - C1p
    if C1p * C2p == 0:
        dhp = 0.0
    else:
        dhp = h2p - h1p
        if dhp > 180:
            dhp -= 360
        elif dhp < -180:
            dhp += 360
    dHp = 2 * math.sqrt(C1p * C2p) * math.sin(math.radians(dhp) / 2)
    Lbarp = (L1 + L2) / 2
    Cbarp = (C1p + C2p) / 2
    if C1p * C2p == 0:
        hbarp = h1p + h2p
    elif abs(h1p - h2p) <= 180:
        hbarp = (h1p + h2p) / 2
    elif h1p + h2p < 360:
        hbarp = (h1p + h2p + 360) / 2
    else:
        hbarp = (h1p + h2p - 360) / 2
    T = (1 - 0.17 * math.cos(math.radians(hbarp - 30))
         + 0.24 * math.cos(math.radians(2 * hbarp))
         + 0.32 * math.cos(math.radians(3 * hbarp + 6))
         - 0.20 * math.cos(math.radians(4 * hbarp - 63)))
    dtheta = 30 * math.exp(-(((hbarp - 275) / 25) ** 2))
    Rc = 2 * math.sqrt(Cbarp ** 7 / (Cbarp ** 7 + 25 ** 7))
    Sl = 1 + (0.015 * (Lbarp - 50) ** 2) / math.sqrt(20 + (Lbarp - 50) ** 2)
    Sc = 1 + 0.045 * Cbarp
    Sh = 1 + 0.015 * Cbarp * T
    Rt = -math.sin(math.radians(2 * dtheta)) * Rc
    return math.sqrt((dLp / Sl) ** 2 + (dCp / Sc) ** 2 + (dHp / Sh) ** 2
                     + Rt * (dCp / Sc) * (dHp / Sh))


def seam_verdict(wrap_ratio: float, de_excess: float) -> str:
    """T9 R1 bands, pre-registered: CLEANLY if wrap <= 1.5 and excess
    <= 1.0; COST if wrap <= 4.0 and excess <= 3.0; else FAILS."""
    if wrap_ratio <= 1.5 and de_excess <= 1.0:
        return CLEANLY
    if wrap_ratio <= 4.0 and de_excess <= 3.0:
        return COST
    return FAILS


def _axis_seam(grid: list, axis: int) -> tuple[float, float]:
    """One axis of the T9 seam statistic on a Lab grid.
    axis 0 = vertical join (columns wrap), 1 = horizontal join (rows wrap).
    Returns (wrap ratio, seam-band dE00 excess). The grid is transposed by
    the caller for axis 1 so rows always index the non-wrapping direction."""
    import statistics
    n_lines = len(grid)          # rows (positions along the seam)
    n_cols = len(grid[0])        # columns (positions across the seam)

    def step_between(c1: int, c2: int) -> float:
        return sum(_dE00(grid[r][c1], grid[r][c2]) for r in range(n_lines)) / n_lines

    wrap_step = step_between(n_cols - 1, 0)
    interior = [x for x in range(n_cols - 1)]
    if len(interior) > 48:
        interior = [interior[int(i * (len(interior) - 1) / 47)] for i in range(48)]
    interior_steps = [step_between(x, x + 1) for x in interior]
    med = statistics.median(interior_steps)
    if med <= 1e-9:
        wrap_ratio = 0.0 if wrap_step <= 1e-9 else float("inf")
    else:
        wrap_ratio = wrap_step / med

    band = max(2, min(8, n_cols // 16))

    def band_stat(centre_left: int) -> float:
        # mirrored pairs straddling the join after centre_left
        tot, cnt = 0.0, 0
        for k in range(band):
            c1 = (centre_left - k) % n_cols
            c2 = (centre_left + 1 + k) % n_cols
            for r in range(n_lines):
                tot += _dE00(grid[r][c1], grid[r][c2])
                cnt += 1
        return tot / cnt

    seam_band = band_stat(n_cols - 1)
    centres = [n_cols // 4, n_cols // 2, (3 * n_cols) // 4]
    pseudo = statistics.median([band_stat(c) for c in centres])
    return wrap_ratio, seam_band - pseudo


def pattern_seam_check(image) -> dict:
    """T9: does this tile actually tile? Measures the tile as delivered
    (T9's native arm — the print arms only soften the seam, worth < 1
    dE00, and changed no verdict). Grades by T9's R1 bands on the worse
    axis. The Lab grid is sampled to at most ~400 px per side."""
    rgb = image.convert("RGB")
    w, h = rgb.size
    step = max(1, max(w, h) // 400)
    small = rgb.resize((max(8, w // step), max(8, h // step)))
    px = small.load()
    sw, sh = small.size
    grid = [[_srgb_to_lab(*px[x, y]) for x in range(sw)] for y in range(sh)]
    v_wrap, v_excess = _axis_seam(grid, 0)
    grid_t = [[grid[y][x] for y in range(sh)] for x in range(sw)]
    h_wrap, h_excess = _axis_seam(grid_t, 1)
    v_verdict = seam_verdict(v_wrap, v_excess)
    h_verdict = seam_verdict(h_wrap, h_excess)
    order = {CLEANLY: 0, COST: 1, FAILS: 2}
    verdict = v_verdict if order[v_verdict] >= order[h_verdict] else h_verdict
    note = (
        f"T9 seam check, worse axis rules: vertical join wrap {v_wrap:.2f}, dE00 excess {v_excess:.2f} ({v_verdict}); "
        f"horizontal join wrap {h_wrap:.2f}, dE00 excess {h_excess:.2f} ({h_verdict}). "
        "Bands: CLEANLY wrap <= 1.5 and excess <= 1.0; COST wrap <= 4.0 and excess <= 3.0; else FAILS. "
        "A broken wrap is healed at the tile (offset-and-heal) — no DPI or pipeline repairs it."
    )
    return {"check": "pattern_seam", "verdict": verdict, "note": note,
            "vertical": {"wrap_ratio": round(v_wrap, 3), "de_excess": round(v_excess, 3)},
            "horizontal": {"wrap_ratio": round(h_wrap, 3), "de_excess": round(h_excess, 3)}}


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description="ProofBench print checker (Print-Ready AI rules)")
    ap.add_argument("image", help="image file (pixel size read from the file)")
    ap.add_argument("--print-width-mm", type=float, required=True)
    ap.add_argument("--print-height-mm", type=float, required=True)
    ap.add_argument("--distance-m", type=float, default=1.0)
    ap.add_argument("--text-mm", type=float, default=None, help="smallest text height, mm")
    ap.add_argument("--reversed", action="store_true", help="smallest text is reversed (light on dark)")
    ap.add_argument("--upscale", default=None, help="e.g. lanczos:4 or real-esrgan:2")
    ap.add_argument("--target-width-px", type=int, default=None, help="width after upscaling, px (T10 oversize rules at >= 6500)")
    ap.add_argument("--mug-offset-mm", type=float, default=None, help="text offset from wrap centre, mm (T5 check)")
    ap.add_argument("--case", action="store_true", help="phone-case checks (T8): text at 25 cm, ESRGAN edge/cutout invention")
    ap.add_argument("--pattern", action="store_true", help="pattern-tile seam check on the image itself (T9)")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)

    from PIL import Image
    with Image.open(args.image) as im:
        px_w, px_h = im.size
        seam = pattern_seam_check(im) if args.pattern else None
    result = check(px_w, px_h, args.print_width_mm, args.print_height_mm,
                   args.distance_m, args.text_mm, args.reversed,
                   args.upscale, args.mug_offset_mm, args.case,
                   args.target_width_px)
    if seam is not None:
        result["checks"].append(seam)
    result["image"] = args.image
    result["pixels"] = [px_w, px_h]
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(f"{args.image}: {px_w}x{px_h} px at {args.print_width_mm:g}x{args.print_height_mm:g} mm")
        print(f"  effective DPI: {result['effective_dpi']} — {result['dpi_verdict']}: {result['dpi_note']}")
        for c in result["checks"]:
            print(f"  {c['check']}: {c['verdict']} — {c['note']}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
