#!/usr/bin/env python3
"""Validate the DL 1.01 companion material: required files present and
non-empty, Python artefacts compile, repo URL correct, trace CSVs have
the stated shapes (120 steps; 17 / 25 / 37 recorded layers), no
placeholders."""
import csv, py_compile, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
REPO_URL = "https://github.com/ranadhir19/deep-learning-complete-course"
REQUIRED = ["README.md", "exercise.md", "reference_solution.md",
            "gradient_journey.py",
            "traces/trace_a.csv", "traces/trace_b.csv", "traces/trace_c.csv"]
TRACE_COLS = {"traces/trace_a.csv": 17, "traces/trace_b.csv": 25,
              "traces/trace_c.csv": 37}
def main():
    ok = True
    for rel in REQUIRED:
        p = HERE / rel
        if not p.exists() or p.stat().st_size == 0:
            print("FAIL missing/empty:", rel); ok = False
    for p in HERE.rglob("*.py"):
        if p.name == "validate.py": continue
        try: py_compile.compile(str(p), doraise=True)
        except Exception as e: print("FAIL compile:", p, e); ok = False
    for rel, ncols in TRACE_COLS.items():
        p = HERE / rel
        if not p.exists(): continue
        rows = list(csv.reader(open(p)))
        if len(rows) != 121:
            print("FAIL trace rows:", rel, len(rows)); ok = False
        if len(rows[0]) != ncols + 2:
            print("FAIL trace cols:", rel, len(rows[0])); ok = False
    text = ""
    for p in HERE.rglob("*"):
        if p.is_file() and p.suffix in (".md", ".py", ".txt"):
            text += p.read_text(encoding="utf-8", errors="ignore") + "\n"
    if REPO_URL not in text:
        print("FAIL repo URL not found:", REPO_URL); ok = False
    for marker in ("TODO_"+"PLACEHOLDER", "Lorem "+"ipsum", "XXX_"+"REPLACE_ME"):
        if marker in text: print("FAIL placeholder marker:", marker); ok = False
    print("VALIDATE:", "PASS" if ok else "FAIL")
    return 0 if ok else 1
if __name__ == "__main__":
    sys.exit(main())
