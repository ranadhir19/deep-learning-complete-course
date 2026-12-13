#!/usr/bin/env python3
"""Validate the introduction companion material: required files present and
non-empty, Python artefacts compile, repo URL correct, no placeholders."""
import py_compile, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
REPO_URL = "https://github.com/ranadhir19/deep-learning-complete-course"
REQUIRED = ["README.md", "readiness_self_check.md", "diagnosis_log_template.md"]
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
if __name__ == "__main__": sys.exit(main())
