# ProofBench

ProofBench is the tools arm of Measured Skills: small, single-purpose
checkers that apply a guide's *measured* rules to your own files, so a claim
("this will print fine", "this sheet is ready to ship") becomes a number you
can check before you commit.

| Tool | Run it | Guide it comes from |
|---|---|---|
| `print_check.py` | `python tools/print_check.py IMAGE --print-width-mm 210 --distance-m 1` | Print-Ready AI (gate + T1, T2, T4, T5, T7, T8, T9, T10) |
| `icon_slice.py` | `python tools/icon_slice.py SHEET.png --rows 4 --cols 3 --preset app12` | Iconix Brand Reference Guide |

Every verdict a ProofBench tool prints names the test it comes from. Where
the guides have not measured a case, the tool says **unmeasured** rather than
guessing.

Tests: `.venv/bin/python -m pytest tests/` from the repository root.
