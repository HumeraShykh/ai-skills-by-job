#!/usr/bin/env python3
"""Check the structure of the eval files. Does not call any model.

Usage:
  python3 scripts/check_evals.py [repo_root]          validate eval files
  python3 scripts/check_evals.py [repo_root] --list   also list every case and selection prompt

How to run the evals with a model is described in evals/README.md.
Standard library only.
"""
import glob, json, os, sys

args = [a for a in sys.argv[1:] if not a.startswith("--")]
ROOT = args[0] if args else "."
LIST = "--list" in sys.argv
errors = []

skills = set()
for p in glob.glob(os.path.join(ROOT, "skills", "*", "*", "SKILL.md")):
    parts = os.path.relpath(p, os.path.join(ROOT, "skills")).split(os.sep)
    skills.add((parts[0], parts[1]))

files = sorted(glob.glob(os.path.join(ROOT, "evals", "skills", "*", "*.json")))
cases_total = 0
kinds_total = {}
for f in files:
    rel = os.path.relpath(f, ROOT)
    try:
        data = json.load(open(f, encoding="utf-8"))
    except Exception as ex:
        errors.append(f"{rel}: invalid JSON ({ex})")
        continue
    sk = data.get("skill", "")
    if tuple(sk.split("/")) not in skills:
        errors.append(f"{rel}: unknown skill '{sk}'")
    cases = data.get("cases")
    if not isinstance(cases, list) or not 3 <= len(cases) <= 4:
        errors.append(f"{rel}: expected 3-4 cases")
        continue
    seen = set()
    for c in cases:
        cases_total += 1
        cid = c.get("id")
        if not cid or cid in seen:
            errors.append(f"{rel}: missing or duplicate case id {cid}")
        seen.add(cid)
        kinds_total[c.get("kind")] = kinds_total.get(c.get("kind"), 0) + 1
        for key in ("prompt", "expected_output"):
            if not str(c.get(key, "")).strip():
                errors.append(f"{rel}/{cid}: empty {key}")
        if not isinstance(c.get("checks"), list) or len(c["checks"]) < 2:
            errors.append(f"{rel}/{cid}: needs at least 2 checks")
        if LIST:
            print(f"{sk} | {cid} | {c.get('kind')} | {c.get('prompt')[:90]}")

sel_path = os.path.join(ROOT, "evals", "selection", "prompts.json")
sel_kinds = {}
try:
    sel = json.load(open(sel_path, encoding="utf-8"))
    for p in sel.get("prompts", []):
        sel_kinds[p.get("kind")] = sel_kinds.get(p.get("kind"), 0) + 1
        for e in p.get("expected_skills", []):
            if tuple(e.split("/")) not in skills:
                errors.append(f"selection/{p.get('id')}: unknown skill {e}")
        if LIST:
            print(f"selection | {p.get('id')} | {p.get('kind')} | {p.get('prompt')[:90]}")
except Exception as ex:
    errors.append(f"evals/selection/prompts.json: {ex}")

print(f"Skill eval files: {len(files)}; cases: {cases_total}; case kinds: {kinds_total}")
print(f"Selection prompts: {sum(sel_kinds.values())}; kinds: {sel_kinds}")
if errors:
    print("EVAL FILE ERRORS:")
    for e in errors:
        print("  -", e)
    sys.exit(1)
print("Eval files are well formed.")
