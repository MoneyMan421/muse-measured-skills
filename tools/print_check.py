#!/usr/bin/env python3
"""ProofBench print checker — Print-Ready AI's measured rules, applied.

Verdicts come from the guide's first-party tests (Print-Ready AI, §6):
  T1 upscale ladder · T2 150 vs 300 DPI · T4 legibility at physical size
  T5 mug wrap · T8 phone cases · PG3 legibility floor (vision referee)
Where no test covers a case, the verdict is UNMEASURED — never a guess.

Usage:
  python tools/print_check.py IMAGE --print-width-mm 210 --print-height-mm 297 \
      --distance-m 1 [--text-mm 2.5] [--reversed] [--upscale lanczos:4] \
      [--mug-offset-mm 10] [--case] [--json]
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


def upscale_verdict(method: str, factor: float) -> tuple[str, str]:
    """T1: Lanczos invents 0.0/MP and is defensible to x4; Real-ESRGAN
    invents at every factor (32.5-3450.2/MP) — defensible at x1 only.
    T7: ESRGAN invention concentrates at file edges (2.119x face rate)."""
    m = method.strip().lower().replace("_", "-")
    if m in ("lanczos", "lanczos3"):
        if factor <= 4:
            return PASS, f"Lanczos x{factor:g}: within the T1 defensible range (max x4, 0.0 invented detail/MP at every factor)."
        return UNMEASURED, f"Lanczos x{factor:g}: beyond T1's largest measured factor (x4)."
    if m in ("real-esrgan", "realesrgan", "esrgan"):
        if factor <= 1:
            return PASS, "Real-ESRGAN x1: sharpening without upscale is the only defensible ESRGAN arm (T1)."
        return NOT_DEFENSIBLE, (
            f"Real-ESRGAN x{factor:g}: invents detail at every factor (32.5-3450.2/MP, T1); "
            "invention concentrates at file edges at 2.119x the face rate (T7) — worst exactly where wraps and borders live."
        )
    return UNMEASURED, f"Upscale method '{method}' was not in the T1 ladder."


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
        return PASS, "Lanczos on a case file: 0.0 invented detail/MP everywhere, cutout included (T8 R4)."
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
          mug_offset_mm: float | None = None, case: bool = False) -> dict:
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
        v, why = upscale_verdict(method, float(f) if f else 1.0)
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


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description="ProofBench print checker (Print-Ready AI rules)")
    ap.add_argument("image", help="image file (pixel size read from the file)")
    ap.add_argument("--print-width-mm", type=float, required=True)
    ap.add_argument("--print-height-mm", type=float, required=True)
    ap.add_argument("--distance-m", type=float, default=1.0)
    ap.add_argument("--text-mm", type=float, default=None, help="smallest text height, mm")
    ap.add_argument("--reversed", action="store_true", help="smallest text is reversed (light on dark)")
    ap.add_argument("--upscale", default=None, help="e.g. lanczos:4 or real-esrgan:2")
    ap.add_argument("--mug-offset-mm", type=float, default=None, help="text offset from wrap centre, mm (T5 check)")
    ap.add_argument("--case", action="store_true", help="phone-case checks (T8): text at 25 cm, ESRGAN edge/cutout invention")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)

    from PIL import Image
    with Image.open(args.image) as im:
        px_w, px_h = im.size
    result = check(px_w, px_h, args.print_width_mm, args.print_height_mm,
                   args.distance_m, args.text_mm, args.reversed,
                   args.upscale, args.mug_offset_mm, args.case)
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
