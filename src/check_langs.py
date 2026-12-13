"""Checks that every language file has the same keys and pages as the Arabic reference.

Run:  py src/check_langs.py
"""
import importlib, pathlib, sys

SRC = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(SRC))
ref = importlib.import_module("lang.ar")
import re
OPTIONAL = set(re.findall(r'"([a-z0-9-]+)"', re.search(r"PROBLEMS = \{(.*?)\}", (SRC / "build.py").read_text(encoding="utf-8"), re.S).group(1)))
ok = True
for f in sorted((SRC / "lang").glob("*.py")):
    c = f.stem
    if c in ("ar", "en", "__init__"):
        continue
    m = importlib.import_module("lang." + c)
    probs = []
    for name in ("UI", "F", "HOME", "PAGES", "JS"):
        a, b = set(getattr(ref, name)), set(getattr(m, name))
        if name == "PAGES":  # problem pages are optional per language (build.py PROBLEMS)
            a, b = a - OPTIONAL, b - OPTIONAL
        if a != b:
            probs.append(f"{name}: missing {sorted(a - b)} extra {sorted(b - a)}")
    for slug, val in ref.PAGES.items():
        if slug in m.PAGES and (len(m.PAGES[slug]) != len(val) or len(m.PAGES[slug][4]) != 2):
            probs.append(f"PAGES[{slug}] has wrong shape")
    if len(m.GENERIC_FAQ) != len(ref.GENERIC_FAQ) or len(m.HOME["groups"]) != len(ref.HOME["groups"]):
        probs.append("GENERIC_FAQ or HOME groups length differs")
    if len(m.UI["steps"]) != 4:
        probs.append("UI steps must have 4 items")
    for k in ("how", "drop_src"):
        if "{src}" not in m.UI[k]:
            probs.append(f"UI[{k}] lost {{src}}")
    for k, v in ref.JS.items():
        for ph in ("{n}", "{f}"):
            if ph in v and ph not in m.JS.get(k, ""):
                probs.append(f"JS[{k}] lost {ph}")
    print(c, "OK" if not probs else "PROBLEMS")
    for p in probs:
        print("   ", p)
    ok = ok and not probs
sys.exit(0 if ok else 1)
