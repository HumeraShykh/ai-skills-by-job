#!/usr/bin/env python3
"""Validator for ai-skills-by-job. Usage: python3 scripts/validate.py [repo_root]

Checks the skill format, the Agent Skills frontmatter, links (including the example and
related-skill links inside each SKILL.md), content rules, the site data, the plugin manifests
and the eval files. Exits 0 when every check passes and 1 otherwise. Standard library only."""
import sys, os, re, json, glob, itertools
from collections import Counter

ROOT = sys.argv[1] if len(sys.argv) > 1 else "."
EXPECTED = {"website-design": 8, "excel-and-sheets": 8, "writing": 10, "marketing": 10, "research": 8, "seo": 8,
            "social-media": 10, "ads": 6, "sales": 8, "small-business": 8, "online-shops": 8, "cvs-and-jobs": 8}
SECTIONS = ["## When to use", "## Inputs to ask for", "## Steps", "## Output format", "## Quality checklist", "## Avoid"]
HYPE = ["revolutionary", "ultimate", "10x", "game-changer", "game changer", "cutting-edge", "world-class", "best-in-class",
        "supercharge", "unlock", "skyrocket", "effortless", "magic", "guaranteed", "guarantee"]
PLACEHOLDERS = [r"\bTBD\b", r"\bTODO\b", r"\bFIXME\b", r"lorem ipsum", r"\[insert", r"\[placeholder", r"\bxxx\b"]
SECRET = [r"sk-[A-Za-z0-9]{20,}", r"ghp_[A-Za-z0-9]{20,}", r"AKIA[0-9A-Z]{16}", r"-----BEGIN [A-Z ]*PRIVATE KEY"]


ALLOWED_FIELDS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
DESC_BUDGET = 29000
# Phrases that mention a banned word only to rule it out. Each entry is (file, exact phrase).
HYPE_ALLOWLIST = [
    ("LAUNCH-CHECKLIST.md", "with no hype or guaranteed claims"),
]

def unquote(v):
    v = v.strip()
    if len(v) >= 2 and v[0] == v[-1] and v[0] in "\"'":
        return v[1:-1]
    return v

def parse_frontmatter(lines):
    """Parse the simple YAML subset used by skill frontmatter. Returns (dict, error or None)."""
    out, err, cur = {}, None, None
    for line in lines:
        if not line.strip():
            continue
        if line.startswith("  "):
            if cur != "metadata":
                err = err or f"unexpected indented line '{line.strip()}'"
                continue
            if ":" not in line:
                err = err or f"bad metadata line '{line.strip()}'"
                continue
            k, v = line.strip().split(":", 1)
            out["metadata"][k.strip()] = unquote(v)
            continue
        if ":" not in line:
            err = err or f"bad frontmatter line '{line}'"
            continue
        k, v = line.split(":", 1)
        k = k.strip()
        if k in out:
            err = err or f"duplicate field '{k}'"
        if k == "metadata":
            if v.strip():
                err = err or "metadata must be a block mapping, not inline"
            out[k] = {}
        else:
            out[k] = unquote(v)
        cur = k
    return out, err

results = []
def check(name, fails, info=""):
    results.append((name, fails, info))

def words(t): return len(t.split())
def read(p): return open(p, encoding="utf-8").read()

fails = []
cats = sorted(d for d in os.listdir(os.path.join(ROOT, "skills")) if os.path.isdir(os.path.join(ROOT, "skills", d)))
if sorted(EXPECTED) != cats: fails.append(f"categories differ: {cats}")
skills = []
for c in cats:
    dirs = sorted(d for d in os.listdir(os.path.join(ROOT, "skills", c)) if os.path.isdir(os.path.join(ROOT, "skills", c, d)))
    if len(dirs) != EXPECTED.get(c): fails.append(f"{c}: {len(dirs)} skills, expected {EXPECTED.get(c)}")
    for d in dirs:
        for f in ("SKILL.md", "example.md"):
            if not os.path.isfile(os.path.join(ROOT, "skills", c, d, f)): fails.append(f"{c}/{d}: missing {f}")
        skills.append((c, d))
check("100 skill folders, each with SKILL.md and example.md", fails, f"{len(skills)} skill folders in {len(cats)} categories")

fm_fail, name_fail, use_fail, sec_fail, cnt_fail, wc_fail, head_fail = [], [], [], [], [], [], []
desc_total = [0]
sw, ew = [], []
for c, d in skills:
    p = os.path.join(ROOT, "skills", c, d, "SKILL.md")
    t = read(p)
    m = re.match(r"^---\n(.*?)\n---\n", t, re.S)
    if not m:
        fm_fail.append(f"{d}: no frontmatter"); continue
    parsed, fm_err = parse_frontmatter(m.group(1).split("\n"))
    if fm_err: fm_fail.append(f"{d}: {fm_err}")
    keys = list(parsed)
    extra = [k for k in keys if k not in ALLOWED_FIELDS]
    if extra: fm_fail.append(f"{d}: frontmatter fields not allowed by the spec: {extra}")
    if keys[:2] != ["name", "description"]: fm_fail.append(f"{d}: frontmatter must start with name, description; got {keys}")
    if parsed.get("license") != "MIT": fm_fail.append(f"{d}: license must be MIT")
    meta = parsed.get("metadata")
    if not isinstance(meta, dict) or set(meta) != {"version"} or not re.fullmatch(r"\d+\.\d+\.\d+", str(meta.get("version", ""))): fm_fail.append(f"{d}: metadata must be a block mapping with only version \"x.y.z\"")
    name = parsed.get("name", "") if isinstance(parsed.get("name"), str) else ""
    if not (re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name) and len(name) <= 64 and name == d): name_fail.append(f"{d}: name '{name}'")
    desc_raw = parsed.get("description", "") if isinstance(parsed.get("description"), str) else ""
    lines = ["name: " + name, 'description: "' + desc_raw + '"']
    desc_total[0] += len(desc_raw)
    dm = re.match(r'^description:\s*"(.*)"\s*$', lines[1]) if len(lines) > 1 else None
    desc = dm.group(1) if dm else ""
    if not dm: fm_fail.append(f"{d}: description not a quoted string")
    if len(desc) > 1024: fm_fail.append(f"{d}: description {len(desc)} chars")
    if "Use when" not in desc: use_fail.append(f"{d}: description lacks 'Use when'")
    elif not desc.split("Use when")[0].strip().endswith("."): use_fail.append(f"{d}: 'Use when' does not start the second part")
    body = t[m.end():]
    heads = re.findall(r"^## .*$", body, re.M)
    if heads != SECTIONS: sec_fail.append(f"{d}: sections {heads}")
    h1 = re.findall(r"^# .*$", body, re.M)
    if len(h1) != 1 or not body.strip().startswith("# "): sec_fail.append(f"{d}: title heading problem")
    parts = {}
    for i, s in enumerate(SECTIONS):
        a = body.find("\n" + s + "\n")
        if a < 0: continue
        b = body.find("\n" + SECTIONS[i + 1] + "\n") if i + 1 < len(SECTIONS) else len(body)
        parts[s] = body[a + len(s) + 2:b]
    def items(sec, pat): return re.findall(pat, parts.get(sec, ""), re.M)
    n_when = len(items("## When to use", r"^- "))
    n_in = len(items("## Inputs to ask for", r"^\d+\. "))
    n_steps = len(items("## Steps", r"^\d+\. "))
    n_chk = len(items("## Quality checklist", r"^- \[ \] "))
    n_av = len(items("## Avoid", r"^- "))
    if n_when != 3: cnt_fail.append(f"{d}: When to use has {n_when} bullets")
    if not 1 <= n_in <= 5: cnt_fail.append(f"{d}: Inputs has {n_in}")
    if not 5 <= n_steps <= 10: cnt_fail.append(f"{d}: Steps has {n_steps}")
    if not 4 <= n_chk <= 6: cnt_fail.append(f"{d}: checklist has {n_chk}")
    if not 3 <= n_av <= 5: cnt_fail.append(f"{d}: Avoid has {n_av}")
    nums = [int(x) for x in re.findall(r"^(\d+)\. ", parts.get("## Steps", ""), re.M)]
    if nums != list(range(1, len(nums) + 1)): cnt_fail.append(f"{d}: step numbering {nums}")
    w = words(t); sw.append((w, d))
    if not 150 <= w <= 450: wc_fail.append(f"{d}: SKILL.md {w} words")
    for h in re.findall(r"^#+ .*$", body, re.M):
        if "?" in h: head_fail.append(f"{d}: question in heading '{h}'")
    ep = os.path.join(ROOT, "skills", c, d, "example.md")
    e = read(ep)
    eh = re.findall(r"^## .*$", e, re.M)
    if eh != ["## Example input", "## Example output"]: sec_fail.append(f"{d}: example sections {eh}")
    if not re.match(r"^# Example: ", e): sec_fail.append(f"{d}: example title")
    inp = e.split("## Example input")[-1].split("## Example output")[0]
    il = [l for l in inp.strip().split("\n") if l.strip()]
    if not 2 <= len(il) <= 5: cnt_fail.append(f"{d}: example input has {len(il)} lines")
    w = words(e); ew.append((w, d))
    if not 150 <= w <= 600: wc_fail.append(f"{d}: example.md {w} words")
    for h in re.findall(r"^#+ .*$", e, re.M):
        if "?" in h: head_fail.append(f"{d}: question in example heading '{h}'")
    fmt = parts.get("## Output format", "")
    out = e.split("## Example output")[-1]
    for lab in re.findall(r"`(### [^`]+)`", fmt):
        if lab not in out: sec_fail.append(f"{d}: example output lacks '{lab}'")

check("Frontmatter uses only spec fields: name, description, license: MIT, metadata.version", fm_fail)
check("name rule (lowercase, digits, single hyphens, <=64, equals folder)", name_fail)
check("Description contains 'Use when' starting its second part", use_fail)
check("Section order in SKILL.md and example.md; example output follows Output format headings", sec_fail)
check("Item counts (when 3, inputs 1-5, steps 5-10, checklist 4-6, avoid 3-5, input lines 2-5)", cnt_fail)
check("Word counts (SKILL.md 150-450, example.md 150-600)", wc_fail,
      f"SKILL.md {min(sw)[0]}-{max(sw)[0]} words; example.md {min(ew)[0]}-{max(ew)[0]} words")
check("No questions in headings", head_fail)

def shingles(t, k=5):
    ws = re.findall(r"\w+", t.lower())
    return set(tuple(ws[i:i + k]) for i in range(len(ws) - k + 1))
texts = {d: read(os.path.join(ROOT, "skills", c, d, "SKILL.md")) + read(os.path.join(ROOT, "skills", c, d, "example.md")) for c, d in skills}
S = {d: shingles(t) for d, t in texts.items()}
pairs = []
for a, b in itertools.combinations(sorted(S), 2):
    j = len(S[a] & S[b]) / max(1, len(S[a] | S[b]))
    pairs.append((j, a, b))
pairs.sort(reverse=True)
dup = [f"{a} ~ {b}: {j:.3f}" for j, a, b in pairs if j >= 0.15]
check("Near-duplicate similarity (5-word shingle Jaccard < 0.15)", dup, f"highest pair {pairs[0][1]} ~ {pairs[0][2]} = {pairs[0][0]:.3f}")

sent = Counter()
for d, t in texts.items():
    for s in set(x.strip() for x in re.split(r"(?<=[.!?])\s+|\n", t)):
        if len(s.split()) >= 8 and not s.startswith("|") and "Target length" not in s: sent[s] += 1
rep = [f"'{s[:80]}' in {n} skills" for s, n in sent.most_common() if n >= 3]
check("No sentence of 8+ words repeated in 3 or more skills", rep)

link_fail = []
md_files = [os.path.join(ROOT, f) for f in ("README.md", "CATEGORIES.md")] + glob.glob(os.path.join(ROOT, "skills", "*", "README.md"))
nlinks = 0
for f in md_files:
    t = read(f)
    for target in re.findall(r"\]\(([^)\s]+)\)", t) + re.findall(r'(?:href|src|srcset)="([^"]+)"', t):
        if re.match(r"^(https?:|mailto:|#)", target): continue
        nlinks += 1
        path = os.path.normpath(os.path.join(os.path.dirname(f), target.split("#")[0]))
        if not os.path.exists(path): link_fail.append(f"{os.path.relpath(f, ROOT)} -> {target}")
check("Relative links in README.md, CATEGORIES.md and category READMEs resolve", link_fail, f"{nlinks} relative links checked")

idx_fail = []
cat_md = read(os.path.join(ROOT, "CATEGORIES.md"))
for c, d in skills:
    if f"(skills/{c}/{d}/SKILL.md)" not in cat_md: idx_fail.append(f"CATEGORIES.md missing {c}/{d}")
    if f"]({d}/SKILL.md)" not in read(os.path.join(ROOT, "skills", c, "README.md")): idx_fail.append(f"{c}/README.md missing {d}")
check("Index files list every skill", idx_fail)

ban_fail, ph_fail, sec_fail2 = [], [], []
all_text_files = [p for p in glob.glob(os.path.join(ROOT, "**", "*"), recursive=True)
                  if os.path.isfile(p) and "/.git/" not in p and p.endswith((".md", ".html", ".json", ".css", ".js", ".svg", ".txt"))]
for p in all_text_files:
    t = read(p)
    rel = os.path.relpath(p, ROOT)
    low = t.lower()
    for h in HYPE:
        for mm in re.finditer(r"\b" + re.escape(h) + r"\b", low):
            allowed = False
            for af, phrase in HYPE_ALLOWLIST:
                if rel != af: continue
                start = low.rfind(phrase, max(0, mm.start() - len(phrase)), mm.start() + len(phrase))
                if start != -1 and start <= mm.start() and mm.end() <= start + len(phrase):
                    allowed = True
            if allowed: continue
            ctx = low[max(0, mm.start() - 60): mm.end() + 20]
            ban_fail.append(f"{rel}: '{h}' ... {ctx.strip()[:110]}")
    for pat in PLACEHOLDERS:
        if re.search(pat, t, re.I): ph_fail.append(f"{rel}: {pat}")
    for pat in SECRET:
        if re.search(pat, t): sec_fail2.append(f"{rel}: possible secret")
check("No hype words", ban_fail)
check("No TBD or placeholders", ph_fail)
check("No secrets", sec_fail2)

js_fail = []
try:
    data = json.load(open(os.path.join(ROOT, "docs", "skills.json"), encoding="utf-8"))
    js = {(s["category"], s["slug"]): s for s in data["skills"]}
    if set(js) != set(skills): js_fail.append("skills.json skill set differs from folders")
    for c, d in skills:
        s = js.get((c, d))
        if not s: continue
        t = read(os.path.join(ROOT, "skills", c, d, "SKILL.md"))
        if s.get("skillMd") != t: js_fail.append(f"{d}: skillMd differs from file")
        desc = re.search(r'^description: "(.*)"$', t, re.M).group(1)
        if s.get("description") != desc: js_fail.append(f"{d}: description differs")
        if s.get("short") != desc.split(" Use when")[0]: js_fail.append(f"{d}: short differs")
        title = re.search(r"^# (.*)$", t, re.M).group(1)
        if s.get("title") != title: js_fail.append(f"{d}: title differs")
    if data["stats"] != {"skills": 100, "roles": 12, "examples": 100}: js_fail.append(f"stats {data['stats']}")
    for cat in data["categories"]:
        slugs = sorted(d for c, d in skills if c == cat["slug"])
        if sorted(cat["skills"]) != slugs or cat["count"] != len(slugs): js_fail.append(f"category {cat['slug']} list differs")
    for p in data["popular"]:
        if (p["category"], p["slug"]) not in js: js_fail.append(f"popular unknown {p['slug']}")
except Exception as ex:
    js_fail.append(f"error: {ex}")
check("docs/skills.json matches the skill files", js_fail)

style_fail = []
css = read(os.path.join(ROOT, "docs", "styles.css")).lower()
for col in ("#faf9f5", "#d97757", "#b85c3e"):
    if col not in css: style_fail.append(f"styles.css missing {col}")
for f in ("README.md", "docs/index.html"):
    if "Not affiliated with Anthropic." not in read(os.path.join(ROOT, f)): style_fail.append(f"{f}: footer text missing")
check("Site and README style kept (cream, terracotta, accent, footer)", style_fail)


# ---- Added checks: skill links, description budget, plugin manifests, evals, hidden characters ----
skill_link_fail, ex_missing, rel_count = [], 0, 0
skill_set = set(skills)
for c, d in skills:
    p = os.path.join(ROOT, "skills", c, d, "SKILL.md")
    t = read(p)
    body = t.split("\n---\n", 1)[1]
    if "\nExample: [example.md](example.md)\n" not in body:
        skill_link_fail.append(f"{c}/{d}: missing 'Example: [example.md](example.md)' line")
    else:
        ex_missing += 1
    tail = body.split("\n## Avoid\n", 1)[-1]
    for ln in tail.split("\n"):
        if ln.startswith("Related skills:"):
            links = re.findall(r"\[([^\]]+)\]\(([^)]+)\)", ln)
            if not links: skill_link_fail.append(f"{c}/{d}: Related skills line has no links")
            for label, target in links:
                tp = os.path.normpath(os.path.join(os.path.dirname(p), target))
                if not os.path.isfile(tp):
                    skill_link_fail.append(f"{c}/{d}: related link missing {target}"); continue
                parts = os.path.relpath(tp, os.path.join(ROOT, "skills")).split(os.sep)
                if len(parts) != 3 or (parts[0], parts[1]) not in skill_set or parts[2] != "SKILL.md":
                    skill_link_fail.append(f"{c}/{d}: related link not a skill {target}"); continue
                if (parts[0], parts[1]) == (c, d): skill_link_fail.append(f"{c}/{d}: related link points to itself")
                want = re.search(r"^# (.*)$", read(tp), re.M).group(1).strip()
                if label != want: skill_link_fail.append(f"{c}/{d}: related label '{label}' != title '{want}'")
                rel_count += 1
    for target in re.findall(r"\]\(([^)\s]+)\)", body):
        if re.match(r"^(https?:|mailto:|#)", target): continue
        if not os.path.exists(os.path.normpath(os.path.join(os.path.dirname(p), target.split("#")[0]))):
            skill_link_fail.append(f"{c}/{d}: broken link {target}")
check("Each SKILL.md links to its example.md; related-skill links resolve and use the skill title", skill_link_fail,
      f"{ex_missing} example links, {rel_count} related-skill links")

budget_fail = [] if desc_total[0] <= DESC_BUDGET else [f"total description length {desc_total[0]} > {DESC_BUDGET}"]
check(f"Total description length stays within {DESC_BUDGET} characters", budget_fail, f"{desc_total[0]} characters")

plug_fail = []
try:
    cats = sorted(c for c in EXPECTED)
    pj = json.load(open(os.path.join(ROOT, ".claude-plugin", "plugin.json"), encoding="utf-8"))
    mk = json.load(open(os.path.join(ROOT, ".claude-plugin", "marketplace.json"), encoding="utf-8"))
    if pj.get("name") != "ai-skills-by-job": plug_fail.append("plugin.json name")
    want = [f"./skills/{c}" for c in cats]
    if sorted(pj.get("skills", [])) != sorted(want): plug_fail.append(f"plugin.json skills paths {pj.get('skills')}")
    if mk.get("name") != "ai-skills-by-job": plug_fail.append("marketplace name")
    names = [x.get("name") for x in mk.get("plugins", [])]
    if names != ["ai-skills-by-job"]: plug_fail.append(f"marketplace plugins {names}")
    for x in mk.get("plugins", []):
        if x.get("source") != "./": plug_fail.append(f"marketplace source {x.get('source')}")
    if not re.fullmatch(r"\d+\.\d+\.\d+", str(pj.get("version", ""))): plug_fail.append("plugin.json version")
except Exception as ex:
    plug_fail.append(f"error: {ex}")
check("Plugin manifests list the 12 category folders so all nested skills load", plug_fail)

eval_fail, n_cases, n_skills_eval = [], 0, 0
ev_root = os.path.join(ROOT, "evals")
try:
    files = sorted(glob.glob(os.path.join(ev_root, "skills", "*", "*.json")))
    n_skills_eval = len(files)
    if not 10 <= n_skills_eval <= 12: eval_fail.append(f"{n_skills_eval} skill eval files, expected 10-12")
    cats_seen = set()
    for f in files:
        rel = os.path.relpath(f, ROOT)
        data = json.load(open(f, encoding="utf-8"))
        sk = data.get("skill", "")
        parts = sk.split("/")
        if len(parts) != 2 or tuple(parts) not in skill_set: eval_fail.append(f"{rel}: unknown skill '{sk}'"); continue
        cats_seen.add(parts[0])
        if os.path.basename(f) != parts[1] + ".json" or os.path.basename(os.path.dirname(f)) != parts[0]:
            eval_fail.append(f"{rel}: path does not match skill")
        cases = data.get("cases", [])
        if not 3 <= len(cases) <= 4: eval_fail.append(f"{rel}: {len(cases)} cases, expected 3-4")
        ids = set()
        kinds = set()
        for case in cases:
            n_cases += 1
            cid = case.get("id")
            if not cid or cid in ids: eval_fail.append(f"{rel}: missing or duplicate case id {cid}")
            ids.add(cid)
            kinds.add(case.get("kind"))
            if not str(case.get("prompt", "")).strip(): eval_fail.append(f"{rel}/{cid}: empty prompt")
            if not str(case.get("expected_output", "")).strip(): eval_fail.append(f"{rel}/{cid}: empty expected_output")
            checks = case.get("checks", [])
            if len(checks) < 2: eval_fail.append(f"{rel}/{cid}: fewer than 2 checks")
            for ch in checks:
                if not isinstance(ch, str) or len(ch.split()) < 3: eval_fail.append(f"{rel}/{cid}: weak check {ch!r}")
        if "missing-input" not in kinds: eval_fail.append(f"{rel}: no missing-input case")
    if len(cats_seen) < 10: eval_fail.append(f"eval skills cover {len(cats_seen)} categories, expected at least 10")
    sel = json.load(open(os.path.join(ev_root, "selection", "prompts.json"), encoding="utf-8"))
    prompts = sel.get("prompts", [])
    if len(prompts) < 20: eval_fail.append(f"selection set has {len(prompts)} prompts, expected at least 20")
    sids = set()
    kinds = Counter(p.get("kind") for p in prompts)
    for p in prompts:
        pid = p.get("id")
        if not pid or pid in sids: eval_fail.append(f"selection: missing or duplicate id {pid}")
        sids.add(pid)
        if not str(p.get("prompt", "")).strip(): eval_fail.append(f"selection/{pid}: empty prompt")
        exp = p.get("expected_skills")
        if not isinstance(exp, list): eval_fail.append(f"selection/{pid}: expected_skills must be a list"); continue
        if p.get("kind") == "none" and exp: eval_fail.append(f"selection/{pid}: kind none must have no expected skills")
        if p.get("kind") != "none" and not exp: eval_fail.append(f"selection/{pid}: expected_skills empty")
        for e in exp:
            if tuple(e.split("/")) not in skill_set: eval_fail.append(f"selection/{pid}: unknown skill {e}")
    for k in ("direct", "indirect", "near-miss", "none"):
        if kinds.get(k, 0) < 3: eval_fail.append(f"selection: fewer than 3 '{k}' prompts")
except Exception as ex:
    eval_fail.append(f"error: {ex}")
check("Eval files: 10-12 skills, 3-4 cases each with checks; selection prompt set is well formed", eval_fail,
      f"{n_skills_eval} skill eval files, {n_cases} cases")

hidden_fail = []
INVIS = re.compile("[\u200b\u200c\u200d\u2060\ufeff\u202a-\u202e\u2066-\u2069]")
for p in all_text_files:
    if not p.endswith(".md"): continue
    t = read(p)
    rel = os.path.relpath(p, ROOT)
    if "<!--" in t: hidden_fail.append(f"{rel}: HTML comment")
    if INVIS.search(t): hidden_fail.append(f"{rel}: invisible Unicode character")
check("No hidden HTML comments or invisible characters in Markdown files", hidden_fail)

ok = True
for name, fails, info in results:
    status = "PASS" if not fails else "FAIL"
    if fails: ok = False
    print(f"[{status}] {name}" + (f" ({info})" if info else ""))
    for f in fails[:30]: print("    -", f)
    if len(fails) > 30: print(f"    ... {len(fails) - 30} more")
print("ALL CHECKS PASSED" if ok else "SOME CHECKS FAILED")
sys.exit(0 if ok else 1)
