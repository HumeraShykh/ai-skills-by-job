#!/usr/bin/env python3
"""Build one zip per skill for upload to Claude.ai, plus a zip of the full library.

Usage: python3 scripts/package_release.py [repo_root] [output_dir]

Default output folder: <repo_root>/release-zips (ignored by git).
Each <skill-name>.zip contains one top-level folder <skill-name>/ with SKILL.md and example.md.
File dates are fixed so the same input always gives the same zip. Standard library only.
"""
import glob, os, sys, zipfile

ROOT = sys.argv[1] if len(sys.argv) > 1 else "."
OUT = sys.argv[2] if len(sys.argv) > 2 else os.path.join(ROOT, "release-zips")
STAMP = (2026, 1, 1, 0, 0, 0)

skills = []
for p in sorted(glob.glob(os.path.join(ROOT, "skills", "*", "*", "SKILL.md"))):
    folder = os.path.dirname(p)
    cat, name = os.path.relpath(folder, os.path.join(ROOT, "skills")).split(os.sep)
    skills.append((cat, name, folder))

names = [n for _, n, _ in skills]
dupes = sorted({n for n in names if names.count(n) > 1})
if dupes:
    sys.exit(f"Duplicate skill folder names cannot share a zip name: {dupes}")

os.makedirs(OUT, exist_ok=True)
for old in glob.glob(os.path.join(OUT, "*.zip")):
    os.remove(old)

def add(zf, src, arc):
    info = zipfile.ZipInfo(arc, date_time=STAMP)
    info.compress_type = zipfile.ZIP_DEFLATED
    info.external_attr = 0o644 << 16
    with open(src, "rb") as fh:
        zf.writestr(info, fh.read())

for cat, name, folder in skills:
    with zipfile.ZipFile(os.path.join(OUT, f"{name}.zip"), "w") as zf:
        for fn in ("SKILL.md", "example.md"):
            add(zf, os.path.join(folder, fn), f"{name}/{fn}")

skip_dirs = {".git", "release-zips", "__pycache__"}
with zipfile.ZipFile(os.path.join(OUT, "ai-skills-by-job-full.zip"), "w") as zf:
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = sorted(d for d in dirnames if d not in skip_dirs)
        for fn in sorted(filenames):
            src = os.path.join(dirpath, fn)
            rel = os.path.relpath(src, ROOT)
            add(zf, src, os.path.join("ai-skills-by-job", rel))

print(f"Wrote {len(skills)} skill zips and ai-skills-by-job-full.zip to {OUT}")
