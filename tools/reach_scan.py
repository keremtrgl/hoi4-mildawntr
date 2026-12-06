"""Reachability scan, run by hand before a release: python tools/reach_scan.py

Finds the bugs players reported in TUR.15 before they do:
  C1 penalties forced on Turkey (events, decisions, start) that nothing removes, or only some party trees remove
  C2 decisions that remove a penalty but are visible only while another spirit exists, which something else removes first
  C3 cosmetic names set on Turkey, to compare with drop_cosmetic_tag
  C4 decisions that need a spirit nothing gives
It is a heuristic, not a check: Millennium Dawn's own laws, economic cycle and corruption show up in C1 and are fine,
and OR blocks in C2 are read loosely. Reviewed in TUR.15/16: media ladder, crisis programme, Turkic lira are fine."""
import os, re, glob, collections
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MD = r"C:/Program Files (x86)/Steam/steamapps/workshop/content/394360/2777392649"
os.chdir(ROOT)
def read(p): return re.sub(r"#[^\n]*", "", open(p, encoding="utf-8-sig", errors="replace").read())
def blocks(t):
    """top-level name = { body } pairs"""
    out = []; d = 0; start = None; name = None
    for m in re.finditer(r"([\w.:@^-]+)\s*=\s*\{|\{|\}", t):
        s = m.group(0)
        if s == "}":
            d -= 1
            if d == 0 and name: out.append((name, t[start:m.start()])); name = None
        else:
            if d == 0: name = m.group(1); start = m.end()
            d += 1
    return out
def sub(body, key):
    m = re.search(r"\b" + key + r"\s*=\s*\{", body)
    if not m: return ""
    j = m.end(); d = 1
    while d and j < len(body): d += {"{": 1, "}": -1}.get(body[j], 0); j += 1
    return body[m.end():j - 1]
def adds(t):
    g = set()
    for m in re.finditer(r"\badd_ideas\s*=\s*(\{[^{}]*\}|[\w.]+)", t): g |= set(re.findall(r"[\w.]+", m.group(1)))
    g |= set(re.findall(r"(?<![\w])add_idea\s*=\s*([\w.]+)", t))
    return g
def timed(t): return set(re.findall(r"add_timed_idea\s*=\s*\{[^{}]*idea\s*=\s*([\w.]+)", t))
def removes(t):
    g = set()
    for m in re.finditer(r"\bremove_ideas\s*=\s*(\{[^{}]*\}|[\w.]+)", t): g |= set(re.findall(r"[\w.]+", m.group(1)))
    g |= set(re.findall(r"\bremove_idea\s*=\s*([\w.]+)", t))
    return g
def has_ideas(t): return set(re.findall(r"has_idea\s*=\s*([\w.]+)", t))

# ---- spirits and how bad they are
BAD = {"stability_factor": -1, "political_power_gain": -1, "political_power_factor": -1, "tax_gain_multiplier_modifier": -1,
       "research_speed_factor": -1, "monthly_population": -1, "industrial_capacity_factory": -1, "war_support_factor": -1,
       "production_speed_buildings_factor": -1, "consumer_goods_factor": 1, "political_power_cost": 1,
       "interest_rate_multiplier_modifier": 1, "recruitable_population_factor": -1, "return_on_investment_modifier": -1,
       "productivity_growth_modifier": -1, "country_productivity_growth_modifier": -1}
ideadef = {}
for p in glob.glob(MD + "/common/ideas/*.txt") + glob.glob("common/ideas/*.txt"):
    t = read(p)
    for m in re.finditer(r"(?m)^\s*([A-Za-z_][\w.]*)\s*=\s*\{", t):
        j = m.end(); d = 1
        while d and j < len(t): d += {"{": 1, "}": -1}.get(t[j], 0); j += 1
        body = t[m.end():j - 1]
        if "modifier" in body or "allowed" in body or "picture" in body:
            ideadef[m.group(1)] = body
def badness(name):
    b = ideadef.get(name, "")
    s = 0
    for mm in re.finditer(r"\bmodifier\s*=\s*\{([^{}]*)\}", b):
        for k, v in re.findall(r"(\w+)\s*=\s*(-?[\d.]+)", mm.group(1)):
            if k in BAD and float(v) != 0: s += 1 if (float(v) > 0) == (BAD[k] > 0) else -1
    return s
def cancels(name): return bool(re.search(r"\bcancel\s*=", ideadef.get(name, "")))

# ---- collect sources
cats = {}
for p in glob.glob("common/decisions/categories/*.txt"):
    for n, b in blocks(read(p)): cats[n] = b
decs = []   # (category, name, body, file)
for p in glob.glob("common/decisions/*.txt"):
    for cn, cb in blocks(read(p)):
        for dn, db in blocks(cb): decs.append((cn, dn, db, p))
focus = []  # (tree, id, body)
for p in glob.glob("common/national_focus/*.txt"):
    t = read(p)
    tree = (re.search(r"focus_tree\s*=\s*\{\s*id\s*=\s*(\w+)", t) or re.search(r"(shared)", "shared")).group(1)
    if "shared" in os.path.basename(p): tree = "SHARED:" + os.path.basename(p)
    for m in re.finditer(r"(?m)^\s*(?:shared_)?focus\s*=\s*\{", t):
        j = m.end(); d = 1
        while d and j < len(t): d += {"{": 1, "}": -1}.get(t[j], 0); j += 1
        body = t[m.end():j - 1]; fid = re.search(r"\bid\s*=\s*(\w+)", body)
        if fid: focus.append((tree, fid.group(1), body))
events = []
for p in glob.glob("events/*.txt"):
    for n, b in blocks(read(p)):
        if n.endswith("_event"):
            eid = re.search(r"\bid\s*=\s*([\w.]+)", b)
            if eid: events.append((eid.group(1), b, p))
other = {p: read(p) for p in glob.glob("common/on_actions/*.txt") + glob.glob("common/scripted_effects/*.txt") + ["history/countries/TUR - Turkey.txt"]}

# where each idea is added / removed
added = collections.defaultdict(set); removed = collections.defaultdict(list)
def note(src, body, kind):
    for i in adds(body): added[i].add(kind)
    for i in removes(body): removed[i].append(src)
for cn, dn, db, p in decs: note(("decision", cn, dn), db, "decision")
for tree, fid, fb in focus: note(("focus", tree, fid), fb, "focus")
for eid, eb, p in events: note(("event", eid), eb, "event")
for p, t in other.items(): note(("script", os.path.basename(p)), t, "start" if "history" in p else "script")

START_TREE = "MD_TUR_DEM"
print("=" * 30, "C1: forced penalties and where they can be removed")
for i in sorted(added):
    kinds = added[i]
    if kinds <= {"focus"} or badness(i) <= 0 or cancels(i) or i not in ideadef: continue
    rs = removed.get(i, [])
    srcs = collections.Counter(r[0] for r in rs)
    trees = {r[1] for r in rs if r[0] == "focus"}
    if not rs: verdict = "NO REMOVER"
    elif set(srcs) == {"focus"} and START_TREE not in trees and not any(t.startswith("SHARED") for t in trees): verdict = "only in party trees: " + ",".join(sorted(trees))[:120]
    elif set(srcs) == {"focus"}: verdict = "only focuses (start tree has one)"
    else: continue
    print(f"  {i:40s} bad={badness(i)} added by {sorted(kinds)} -> {verdict}")

print("=" * 30, "C2: decisions that remove a penalty but hide behind a condition that can vanish first")
for cn, dn, db, p in decs:
    rem = {i for i in removes(db) if badness(i) > 0}
    if not rem: continue
    gates = has_ideas(sub(cats.get(cn, ""), "visible")) | has_ideas(sub(db, "visible"))
    gates -= rem
    vanishing = {g for g in gates if removed.get(g)}
    for i in rem:
        # does the decision's own penalty chain sit behind a gate other things remove?
        if vanishing and not any(i in has_ideas(sub(db, "visible")) for _ in [0]):
            pass
        if vanishing:
            others = {r for g in vanishing for r in removed[g] if not (r[0] == "decision" and r[1] == cn)}
            if others:
                print(f"  {cn}/{dn} removes {i} (bad={badness(i)}) but is visible only with {sorted(vanishing)}; those are removed by {sorted({o[1] if o[0]!='focus' else o[1] for o in others})[:4]}")

print("=" * 30, "C3: cosmetic tags set on Turkey and dropped")
setc = collections.Counter(); drops = 0
for src in [b for _, _, b, _ in decs] + [b for _, _, b in focus] + [b for _, b, _ in events] + list(other.values()):
    for c in re.findall(r"set_cosmetic_tag\s*=\s*(\w+)", src): setc[c] += 1
    drops += len(re.findall(r"drop_cosmetic_tag\s*=\s*yes", src))
print("  set:", dict(setc.most_common(40)), " drop_cosmetic_tag uses:", drops)

print("=" * 30, "C4: decisions that need an idea nothing gives")
givers = set(added) | set().union(*[timed(b) for _, _, b, _ in decs], *[timed(b) for _, _, b in focus], *[timed(b) for _, b, _ in events], *[timed(t) for t in other.values()])
md_text = ""
for p in glob.glob(MD + "/common/**/*.txt", recursive=True) + glob.glob(MD + "/events/*.txt") + glob.glob(MD + "/history/countries/TUR*.txt"):
    if os.path.exists(p.replace(MD, ROOT)): continue
    md_text += read(p)
givers |= adds(md_text) | timed(md_text)
for cn, dn, db, p in decs:
    need = set()
    for key in ("visible", "available"):
        blk = sub(db, key)
        if "OR" in blk or "NOT" in blk: blk = re.sub(r"(OR|NOT)\s*=\s*\{[^{}]*\}", "", blk)
        need |= has_ideas(blk)
    dead = [i for i in need if i not in givers and i in ideadef]
    if dead: print(f"  {cn}/{dn} needs {dead}")

print("=" * 30, "C5: decisions that start a war a focus branch also builds up to (they can make the branch pointless)")
WAR = re.compile(r"create_wargoal\s*=\s*\{[^{}]*target\s*=\s*(\w+)|declare_war_on\s*=\s*\{\s*target\s*=\s*(\w+)|annex_country\s*=\s*\{\s*target\s*=\s*(\w+)")
SKIP = {"ROOT", "THIS", "FROM", "PREV", "TUR"}
dec_war = collections.defaultdict(set)
for cn, dn, db, p in decs:
    for m in WAR.finditer(db):
        tg = next(g for g in m.groups() if g)
        if tg not in SKIP: dec_war[tg].add(f"{cn}/{dn}" + (" (gated on a focus)" if "has_completed_focus" in sub(db, "available") else ""))
foc_war = collections.defaultdict(set)
for tree, fid, fb in focus:
    for m in WAR.finditer(fb):
        tg = next(g for g in m.groups() if g)
        if tg not in SKIP: foc_war[tg].add(tree)
for tg in sorted(set(dec_war) & set(foc_war)):
    print(f"  {tg}: decisions {sorted(dec_war[tg])} | focus trees {len(foc_war[tg])}")
