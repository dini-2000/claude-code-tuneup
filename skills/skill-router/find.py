#!/usr/bin/env python3
"""Search the on-demand skills by a task's key terms (catalog.tsv next to this file).

    python3 ~/.claude/skills/skill-router/find.py "DCF valuation of a listed bank"
    python3 ~/.claude/skills/skill-router/find.py --packs     # the install packs, and how much of each is installed

Prints the five closest installed skills, says when none fits well, and names the pack of a closer match that is not installed."""
import math, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)  # the skills folder, when this file sits in an install
STOP = set("""a able about above account accounts across actually after again against ain all almost already alright also always am an and any anybody anyone anything are aren around as ask asks at bad based basically be because been before being below best better between big bit both but by came can case cases certain chat chats claude come comes coming couldn covering covers current currently day days did didn do does doesn doing don done down during e e.g each early easy eight either else end enough etc even ever every everyone everything example examples fact feel feels felt few first five for former four from full further g gave general get gets getting give given gives giving goes going gone good got great guess guidance guide hadn half handoff handover hard has hasn have haven having he help helps her here hers herself high him himself his hmm how i if in include includes including instead into is isn it its itself just keep keeping keeps kept kind knew know knows large last late later latter least less let lets level levels like literally little ll long look looked looking looks lot lots low made main make makes making many may maybe me mean means meant mentions mightn month months more most much must mustn my myself need needed needing needn needs neither never new next nine no nor not nothing now of off often okay old on once one only or other our ours ourselves out over own part particular parts per phrases please point points possible pretty previous probably provide provides put puts putting quite rather re real really recent recently right said same saw say says second see seem seemed seems seen sees session sessions seven several shan she short should shouldn simple six skill skills small so some somebody someone something sometimes soon sort start step steps still stuff such sure take taken takes taking task tasks tell tells ten than thank thanks that the their theirs them themselves then there these they thing things think thinks third this those thought three through time times to today token tokens told tomorrow too took tried tries trigger triggers try trying twice two uh um umm under until up use used user users uses using ve very via want wanted wanting wants was wasn way ways we week weeks well went were weren what when where whether which while who whole whom why will with within without won work wouldn yeah year years yes yesterday yet you your yours yourself yourselves""".split())
SUFFIXES = (("ational", "ate"), ("ization", "ize"), ("isation", "ize"), ("ations", "ate"), ("ation", "ate"), ("ysis", "yze"),
            ("yses", "yze"), ("ytics", "yze"), ("ytic", "yze"), ("ies", "y"), ("ied", "y"), ("ing", ""), ("ers", "er"),
            ("ed", ""), ("es", "e"), ("s", ""))


def stem(w):
    if len(w) <= 4 or (w.endswith(("ss", "us", "is")) and not w.endswith("ysis")): return w
    for a, b in SUFFIXES:
        if w.endswith(a) and len(w) - len(a) >= 3:
            w = w[:-len(a)] + b
            break
    if w.endswith("ise"): w = w[:-3] + "ize"
    return w[:-1] if w.endswith("e") and len(w) > 4 else w


# Work acronyms and the ways skills spell them out. A description or query that uses either form gets the acronym as a term,
# so "FRS" finds "functional requirements specification" and the reverse. Two-letter acronyms count here though words() drops them.
SYN = {"ba": "business analyst|business analysis", "brd": "business requirements document", "frs": "functional requirements specification|functional specification",
       "srs": "software requirements specification|system requirements specification", "prd": "product requirements document",
       "urs": "user requirements specification", "nfr": "non functional requirement|nonfunctional requirement", "uat": "user acceptance testing|user acceptance test",
       "sow": "statement of work", "rfp": "request for proposal", "rfi": "request for information", "rfq": "request for quotation|request for quote",
       "sop": "standard operating procedure", "sla": "service level agreement", "kpi": "key performance indicator", "okr": "objectives and key results",
       "adr": "architecture decision record", "erd": "entity relationship diagram", "bpmn": "business process model and notation|business process modeling notation",
       "uml": "unified modeling language", "mvp": "minimum viable product", "poc": "proof of concept", "roi": "return on investment", "gtm": "go to market",
       "qa": "quality assurance", "ux": "user experience", "ui": "user interface", "hr": "human resources",
       "tor": "terms of reference", "frd": "functional requirements document", "rtm": "requirements traceability matrix|traceability matrix",
       "pm": "product manager|project manager|product management|project management"}
SYN = {a: [[stem(w) for w in p.split()] for p in v.split("|")] for a, v in SYN.items()}


def acronyms(text):
    """The SYN acronyms that text uses or spells out."""
    raw = re.findall(r"[a-z0-9]+", text.lower()); st = [stem(w) for w in raw]; toks = set(raw)
    def spelled(p): return any(st[i:i + len(p)] == p for i in range(len(st) - len(p) + 1))
    return {a for a, ps in SYN.items() if a in toks or any(spelled(p) for p in ps)}


FORMATS = re.compile(r"\b(docx|pptx?|xlsx?|pdfs?|powerpoint|excel|spreadsheets?|google (docs|sheets|slides)|(ms|microsoft) word|word (documents?|files?))\b", re.I)


def words(text):
    return [stem(w) for w in re.findall(r"[a-z0-9]+", text.lower()) if w not in STOP and len(w) > 2]


def grams(ws):
    return set(ws) | {a + " " + b for a, b in zip(ws, ws[1:])}


def joined(text):
    """A word and the number beside it as one term, the way skill names write them: SOC 2 -> soc2, ISO 27001 -> iso27001, 10-K -> 10k."""
    raw = re.findall(r"[a-z0-9]+", text.lower())
    return {a + b for a, b in zip(raw, raw[1:])
            if (a.isalpha() and b.isdigit() and a not in STOP) or (a.isdigit() and b.isalpha() and len(b) <= 2)}


def load():
    skills, df = {}, {}
    with open(os.path.join(HERE, "catalog.tsv"), encoding="utf-8") as f:
        next(f)
        for line in f:
            name, flags, desc = line.rstrip("\n").split("\t", 2)
            if "auto" in flags: continue
            parts = [stem(p) for p in name.split("-") if p not in STOP]
            skills[name] = {"terms": grams(words(desc)) | joined(desc) | acronyms(desc) | set(parts), "name": parts, "full": [stem(p) for p in name.split("-")], "flags": flags, "desc": desc}
    for s in skills.values():
        for t in s["terms"]: df[t] = df.get(t, 0) + 1
    return skills, {t: math.log((len(skills) + 1) / (c + 0.5)) for t, c in df.items()}


def rank(q, skills, idf, typed=frozenset()):
    """(score, name, matched terms) for every skill sharing a term with the query term set q, best first. On equal scores the
    skill whose name the query spells out (typed: the query's words as written) comes first, then the shorter description,
    so a bundle index that lists a skill does not outrank it."""
    out, said = [], {stem(w) for w in typed}
    for name, s in skills.items():
        m = q & s["terms"]
        if not m: continue
        score = sum(idf[t] * (2 if t in s["name"] else 1) for t in m) + (4 if s["name"] and all(p in said for p in s["full"]) else 0)
        parts = name.split("-")
        out.append((-round(score, 1), -sum(p in typed for p in parts) / len(parts), len(s["terms"]), name, m))
    return [(-score, name, m) for score, _, _, name, m in sorted(out, key=lambda x: x[:3])]


def packs():
    """[(key, title, description, skills)] from packs.tsv beside this file; [] without one."""
    p = os.path.join(HERE, "packs.tsv")
    if not os.path.isfile(p): return []
    with open(p, encoding="utf-8") as f:
        rows = [(l.rstrip("\n").split("\t") + ["", "", ""])[:4] for l in f.readlines()[1:] if l.strip()]
    return [(k, t, d, s.split()) for k, t, d, s in rows]


def installed(names):
    """The skills with a folder beside the router; all of them when none has one, as when the catalog is read outside an install."""
    have = {n for n in names if os.path.isfile(os.path.join(ROOT, n, "SKILL.md"))}
    return have or set(names)


def setup_cmd(keys):
    """The command that adds these packs, from the clone that setup.sh noted in source.txt when there is one."""
    src, flag = os.path.join(HERE, "source.txt"), "--pack=" + ",".join(keys)
    clone = open(src, encoding="utf-8").read().strip() if os.path.isfile(src) else ""
    if clone and os.path.isfile(os.path.join(clone, "setup.sh")): return 'bash "%s" %s' % (os.path.join(clone, "setup.sh"), flag)
    return f"./setup.sh {flag} in a clone of https://github.com/dini-2000/claude-code-tuneup"


def list_packs(root):
    """Every pack in packs.tsv, with its size and how many of its skills have a folder in root."""
    rows = packs()
    if not rows: return print("No packs.tsv beside find.py.")
    def size(names):
        h = sum(os.path.isfile(os.path.join(root, n, "SKILL.md")) for n in names)
        return f"{len(names)} skills" + (", all installed" if h == len(names) else f", {h} installed" if h else "")
    print(f"Packs by domain. setup.sh --pack=<name> adds one to the essentials; a domain's pack holds all its parts. Installed means in {root.replace(os.path.expanduser('~'), '~', 1)}.")
    for key, title, about, names in rows:
        if "/" in key: print(f"    {key:<31} {title}: {about} ({size(names)})")
        else: print(f"\n  {key:<33} {title}: {about} ({size([n for k, _, _, ns in rows if k.startswith(key + '/') for n in ns])})")


def main():
    if sys.argv[1:2] == ["--packs"]:
        return list_packs(os.path.abspath(os.path.expanduser(sys.argv[2])) if len(sys.argv) > 2 else ROOT)
    query = " ".join(sys.argv[1:])
    skills, idf = load()
    q = grams(words(query)) | {t for t in joined(query) | acronyms(query) if t in idf}
    if not q: sys.exit('usage: find.py "<key terms of the task>"   or   find.py --packs')
    typed = set(re.findall(r"[a-z0-9]+", query.lower())) | joined(query)
    ranked, have = rank(q, skills, idf, typed), installed(skills)
    top = [r for r in ranked if r[1] in have][:5]
    more = [r[1] for r in ranked if r[1] not in have and r[0] > (top[0][0] if top else 0)][:3]
    if not top and not more: return print("No skill shares a term with this task: none fits.")
    if top:
        unknown = max(idf.values())
        weight = sum(idf.get(t, unknown) for t in q if " " not in t)
        cover = sum(idf[t] for t in top[0][2] if " " not in t) / weight
        print("Closest skills (read ~/.claude/skills/<name>/SKILL.md before using one):")
        for score, name, m in top:
            s = skills[name]
            first = re.split(r"(?<=[.!?])\s", s["desc"], 1)[0][:150]
            print(f"- {name}{' [' + s['flags'] + ']' if s['flags'] else ''}: {first}")
        print(f"Best match covers {cover:.0%} of the terms." + (" Weak: no skill covers most of this task. Use one only if its method clearly helps; otherwise say none fits and carry on." if cover < 0.45 else ""))
    else:
        print("No installed skill shares a term with this task.")
    if more:
        where = {n: k for k, _, _, names in packs() for n in names}
        keys = list(dict.fromkeys(where[n] for n in more if n in where))
        print("Not installed, but closer to this task: " + ", ".join(n + (f" (pack {where[n]})" if n in where else "") for n in more) + "."
              + (f" To add {'that pack' if len(keys) == 1 else 'those packs'}, ask the user, then run: {setup_cmd(keys)}" if keys else ""))
    if FORMATS.search(query): print("File formats: use the skill in your own skill list for the file itself (docx, pdf, pptx, xlsx, or a tool for Google files); this search finds skills for the kind of work.")

if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):  # a Windows pipe uses the ANSI code page, which cannot print some descriptions' arrows
        sys.stdout.reconfigure(encoding="utf-8")
    main()
