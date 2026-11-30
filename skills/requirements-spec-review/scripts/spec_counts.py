#!/usr/bin/env python3
"""Count what a requirements review needs from a spec.

Reports requirement IDs (distinct, repeated, gaps, references to IDs never defined), lines holding
each obligation keyword, priority or compliance codes in table cells, placeholders, vague terms by
category, compound lines, duplicates, hidden characters and, for Word files, tracked changes and
comments. Every hit is a lead to read in context, not a finding.

Reads .docx (and .docm, .dotx, .dotm), .md and .txt; extract a PDF's text first. From a Word file it
reads the body, tracked changes and comments, marks headings with '#', and leaves out headers,
footers, footnotes and table-of-contents lines. Standard library only, Python 3.8 or later. It reads
one file and prints a report: no network, no subprocess, nothing written to disk. Word files are read
with a capped zip read and a regex tokenizer instead of an XML parser, so entity declarations in a
hostile file are never expanded.

    python3 spec_counts.py FILE [--max N] [--json] [--dump] [--id-pattern REGEX] [--terms FILE.json]
"""
import argparse
import html
import json
import os
import re
import sys
import zipfile
from collections import Counter, defaultdict

MAX_FILE = 50 * 2**20   # bytes read from the input file
MAX_PART = 64 * 2**20   # bytes unpacked from one part of a Word file
WORD_EXT = (".docx", ".docm", ".dotx", ".dotm")

DEFAULT_ID = r"\b(?:(?:[A-Z][A-Z0-9]{1,9}[-_.]){1,3}\d{1,5}(?:\.\d{1,4})*|[A-Z]{2,6}\d{2,5})\b"
KEYWORDS = ("shall", "must", "will", "should", "may", "required", "mandatory", "desirable", "optional")
KEYWORD_RE = re.compile(r"\b(" + "|".join(KEYWORDS) + r")\b", re.I)
HARD_RE = re.compile(r"\b(?:shall|must)\b", re.I)
MAND_RE = re.compile(r"\b(?:shall|must|mandatory|required)\b", re.I)
SOFT_RE = re.compile(r"\b(?:should|desirable|preferably|ideally|optionally|optional|nice to have)\b", re.I)
NEGATIVE_RE = re.compile(r"\b(?:shall|must|should|will|may)\s+not\b|\bcannot\b|\b(?:mustn|shan|won)['\u2019]t\b", re.I)
AND_OR_RE = re.compile(r"\band\s*/\s*or\b", re.I)
LIST_RE = re.compile(r"(?:(?<=\s)|(?<=:)|^)\(?(?:[a-h]|i{1,3}|iv|vi{0,3}|ix|x|\d{1,2})\)", re.I)
PRONOUN_RE = re.compile(r"(it|this|that|they|these|those)\s+(?:shall|must|should|will|may|can|is|are|has|have"
                        r"|needs?|requires?|includes?|allows?|provides?|supports?)\b", re.I)
PLACEHOLDER_RE = re.compile(
    r"\bTB[ACDR]\b|\bX{3,}\b|\?{2,}|\[\s*(?:\.{3}|\u2026)\s*\]"
    r"|\[\s*(?:insert|add|enter|tbd|tbc|to be)\b[^\]]{0,60}\]"
    r"|<\s*(?:insert|add|enter|tbd|name|date|value|number)\b[^<>]{0,60}>"
    r"|\{\{\s*[\w .]{1,40}\}\}|(?-i:\{[A-Z][A-Z0-9_ ]{1,40}\})"
    r"|\bto be (?:confirmed|decided|determined|advised|agreed|defined)\b|\blorem ipsum\b", re.I)
NUM = r"(?:\d[\d.,]*|one|two|three|four|five|six|seven|eight|nine|ten|once|twice)"
PRECISE_RE = re.compile(  # "at least 8", "one or more", "10 or higher": precise, so not vague
    r"\b(?:at\s+(?:least|most)|(?:(?:no|not)\s+)?(?:more|less|fewer|greater|higher|lower)\s+than"
    r"(?:\s+or\s+equal\s+to)?)\s+" + NUM + r"|\b" + NUM
    + r"\s+or\s+(?:more|less|fewer|greater|higher|lower|above|below|later|newer)\b", re.I)
MONTH_MAY = re.compile(r"\b\d{1,2}(?:st|nd|rd|th)?\s+May\b|\bMay\s+\d{1,4}\b")   # the month, not the keyword
SEPS = "[\\s\\-‐-–]+"   # between the words of a term: spaces, hyphens and dashes
HEAD_STYLE = re.compile(r"(?:heading\s?\d|title|subtitle)$", re.I)
TOC_STYLE = re.compile(r"(?:toc\s?\d|tocheading|contents\s?\d)$", re.I)
LEAD = re.compile(r"^[\s*_#>\-\u2022\u00b7()\[\]]*(?:\d+(?:\.\d+)*[.)]?\s+)?")
NUMERIC = re.compile(r"[\d.()\s]*")
SEP_ROW = re.compile(r"^[\s|:\-]+$")
DIRECTION = re.compile("[\u200e\u200f\u202a-\u202e\u2066-\u2069\u061c]")
ZERO_WIDTH = re.compile("[\u200b-\u200d\u2060-\u2064\ufeff]")
CONTROL = re.compile("[\x00-\x08\x0b-\x1f\x7f-\x9f]")
STOP = set("the and for with that this from into shall must will should may are its any all each".split())

MAND_CODES = {"m", "mandatory", "must", "must have", "essential", "required"}
DES_CODES = {"d", "desirable", "should", "should have", "could", "could have", "optional", "o",
             "nice to have", "preferred", "desired"}
STRICT_M, STRICT_D = {"m", "mandatory"}, {"d", "desirable", "o", "optional"}
ALL_CODES = MAND_CODES | DES_CODES

TERMS = {
    "subjective": ["user friendly", "easy to use", "easy", "simple", "simply", "intuitive", "seamless", "seamlessly",
                   "cost effective", "efficient", "efficiently", "flexible", "robust", "modern", "state of the art",
                   "best practice", "best practices", "industry standard", "high quality", "appropriate",
                   "appropriately", "adequate", "adequately", "reasonable", "suitable", "user centric", "elegant"],
    "ambiguous": ["almost always", "significant", "significantly", "minimal", "several", "some", "many", "few",
                  "various", "quickly", "fast", "rapidly", "timely", "promptly", "regularly", "frequently",
                  "periodically", "normally", "usually", "typically", "generally", "often", "sometimes",
                  "approximately", "large", "small", "huge", "acceptable"],
    "loophole": ["as far as possible", "if possible", "where possible", "wherever possible", "where practical",
                 "where practicable", "as appropriate", "as needed", "as required", "if needed", "if required",
                 "if necessary", "where necessary", "to the extent possible", "if feasible", "where feasible",
                 "where applicable", "as applicable"],
    "open_ended": ["etc", "and so on", "including but not limited to", "such as", "sufficient", "sufficiently",
                   "enough", "and more", "among others", "and others", "any other", "or similar", "and the like"],
    "superlative": ["best", "highest", "lowest", "fastest", "quickest", "greatest", "smallest", "most", "least",
                    "optimal", "optimum", "maximum possible", "minimum possible"],
    "comparative": ["better", "faster", "quicker", "higher", "lower", "more", "less", "fewer", "greater",
                    "easier", "improved", "enhanced", "superior"],
    "incomplete_reference": ["as per standard", "as per the standard", "relevant standard", "relevant standards",
                             "applicable standard", "applicable standards", "applicable law", "applicable laws",
                             "applicable regulations", "relevant regulations", "relevant legislation",
                             "industry standards", "see above", "see below", "as above", "as below", "as mentioned",
                             "mentioned above", "mentioned below", "as discussed", "as agreed",
                             "the relevant authority"],
    "service_term": ["real time", "near real time", "high availability", "highly available", "24x7", "24/7",
                     "scalable", "scalability", "secure", "securely", "performant", "high performance",
                     "responsive", "reliable", "reliably", "latest version", "latest technology",
                     "latest technologies", "industry leading", "world class", "enterprise grade", "best in class",
                     "cutting edge", "next generation"],
    "future_proofing": ["future proof", "future proofed", "future technology", "future technologies",
                        "future requirements", "future standards", "future needs", "any future",
                        "emerging technologies", "emerging standards", "as and when", "upcoming"],
    "absolute": ["always", "never", "at all times", "100%", "zero downtime", "no downtime", "unlimited",
                 "any number of", "without limit", "instantly", "instantaneous", "instantaneously", "infinite",
                 "all possible", "every possible", "error free"],
}
NAMES = {"subjective": "subjective language", "ambiguous": "ambiguous adverbs and adjectives",
         "loophole": "loopholes", "open_ended": "open-ended terms", "superlative": "superlatives",
         "comparative": "comparatives", "incomplete_reference": "incomplete references",
         "service_term": "undefined service terms", "future_proofing": "future-proofing",
         "absolute": "absolutes", "vague_pronoun": "requirements that open with a pronoun"}
ORDER = list(TERMS) + ["vague_pronoun"]

TOKEN = re.compile(r'''<(/?)([A-Za-z_][\w:.\-]*)((?:[^<>"']|"[^"<>]*"|'[^'<>]*')*)>|<[^<>]*>?|([^<]+)''')
ATTR = re.compile(r'''([\w:.\-]+)\s*=\s*(?:"([^"]*)"|'([^']*)')''')
SKIP_TAGS = ("w:del", "w:moveFrom", "mc:Fallback")   # deleted, moved-away and duplicate fallback text


def die(msg):
    sys.stderr.write("spec_counts: %s\n" % msg)
    sys.exit(2)


def clean(s):
    """Text safe to print: hidden direction and zero-width characters shown as <U+....>, controls dropped."""
    s = s.replace("\t", " ")
    s = DIRECTION.sub(lambda m: "<U+%04X>" % ord(m.group(0)), s)
    s = ZERO_WIDTH.sub(lambda m: "<U+%04X>" % ord(m.group(0)), s)
    return CONTROL.sub("", s)


def snippet(s, start, end, width=45):
    a, b = max(0, start - width), min(len(s), end + width)
    return ("..." if a else "") + s[a:b] + ("..." if b < len(s) else "")


def norm_term(s):
    return re.sub(SEPS, " ", s.strip().lower())


def build_terms(terms):
    lookup = {}
    for cat, words in terms.items():
        for t in words:
            k = norm_term(t)
            if k and k not in lookup:
                lookup[k] = cat
    if not lookup:
        return None, lookup
    alts = [r"(?<!\w)" + SEPS.join(re.escape(p) for p in k.split(" ")) + r"(?!\w)"
            for k in sorted(lookup, key=len, reverse=True)]
    return re.compile("|".join(alts), re.I), lookup


def load_terms(path):
    try:
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
    except (OSError, ValueError) as e:
        die("cannot read %s: %s" % (path, e))
    if not isinstance(data, dict) or not all(
            isinstance(v, list) and all(isinstance(t, str) for t in v) for v in data.values()):
        die("--terms needs a JSON object of {\"category\": [\"term\", ...]}")
    terms = dict(TERMS)
    terms.update(data)
    return terms


def attrs_of(s):
    out = {}
    for m in ATTR.finditer(s or ""):
        val = m.group(2) if m.group(2) is not None else m.group(3)
        out[m.group(1).split(":")[-1]] = html.unescape(val)
    return out


def read_word(path):
    try:
        z = zipfile.ZipFile(path)
    except (zipfile.BadZipFile, OSError) as e:
        die("cannot open %s as a Word file: %s" % (os.path.basename(path), e))
    with z:
        names = set(z.namelist())

        def part(name):
            if name not in names:
                return None
            try:
                with z.open(name) as f:
                    data = f.read(MAX_PART + 1)
            except Exception as e:  # encrypted, unsupported compression or a corrupt member
                die("cannot read %s: %s" % (name, e))
            if len(data) > MAX_PART:
                die("%s unpacks to more than %d MB, so it was not read" % (name, MAX_PART // 2**20))
            return data.decode("utf-8", "replace")

        body = part("word/document.xml")
        if body is None:
            die("no word/document.xml inside: not a Word document")
        return body_lines(body), word_extras(body, part("word/comments.xml"), part("word/commentsExtended.xml"))


def put(lines, rows, text):
    if rows and rows[-1]:
        rows[-1][-1].append(text)       # inside a table cell
    elif text.strip(" |"):
        lines.append(text)


def body_lines(xml):
    """Paragraphs become lines, headings marked '#'; a table row becomes one line, cells joined by ' | '."""
    lines, paras, styles, rows = [], [], [], []
    in_t, skip = False, 0
    for m in TOKEN.finditer(xml):
        close, tag, attrs, text = m.groups()
        if text is not None:
            if in_t and not skip and paras:
                paras[-1].append(html.unescape(text))
            continue
        if not tag:
            continue
        selfclose = (attrs or "").rstrip().endswith("/")
        if tag in SKIP_TAGS:
            if not selfclose:
                skip = max(0, skip - 1) if close else skip + 1
        elif close:
            if tag == "w:t":
                in_t = False
            elif tag == "w:p" and paras:
                line, style = " ".join("".join(paras.pop()).split()), styles.pop()
                if TOC_STYLE.match(style):
                    continue
                put(lines, rows, "# " + line if line and not rows and HEAD_STYLE.match(style) else line)
            elif tag == "w:tr" and rows:
                cells = rows.pop()
                put(lines, rows, " | ".join(" ".join(p for p in cell if p) for cell in cells))
        elif tag == "w:p":
            if not selfclose:
                paras.append([])
                styles.append("")
        elif tag == "w:pStyle":
            if styles and not styles[-1]:        # the first one; a tracked formatting change holds the old style
                styles[-1] = attrs_of(attrs).get("val", "")
        elif tag == "w:t":
            in_t = not selfclose
        elif tag in ("w:tab", "w:br", "w:cr", "w:noBreakHyphen"):
            if paras and not skip:
                paras[-1].append("-" if tag == "w:noBreakHyphen" else " ")
        elif tag == "w:tr":
            rows.append([])
        elif tag == "w:tc" and rows:
            rows[-1].append([])
    return lines


def word_extras(body, comments_xml, ext_xml):
    extras = {"insertions": len(re.findall(r"<w:ins\b", body)),
              "deletions": len(re.findall(r"<w:del\b", body)), "comments": []}
    found, cur, in_t = [], None, False
    for m in TOKEN.finditer(comments_xml or ""):
        close, tag, attrs, text = m.groups()
        if text is not None:
            if cur is not None and in_t:
                cur["parts"].append(html.unescape(text))
        elif tag == "w:comment":
            if close and cur is not None:
                found.append(cur)
                cur = None
            elif not close:
                a = attrs_of(attrs)
                cur = {"id": a.get("id", ""), "author": a.get("author", ""), "date": a.get("date", "")[:10],
                       "parts": [], "paras": []}
        elif tag == "w:p" and not close and cur is not None:
            if cur["parts"]:
                cur["parts"].append(" ")
            pid = attrs_of(attrs).get("paraId")
            if pid:
                cur["paras"].append(pid)
        elif tag == "w:t":
            in_t = not close and not (attrs or "").rstrip().endswith("/")
    done, parent = set(), {}
    for m in TOKEN.finditer(ext_xml or ""):          # commentsExtended: resolved flags and reply threads
        if m.group(2) and m.group(2).endswith(":commentEx") and not m.group(1):
            a = attrs_of(m.group(3))
            if a.get("done") == "1":
                done.add(a.get("paraId"))
            if a.get("paraIdParent"):
                parent[a.get("paraId")] = a["paraIdParent"]
    for c in found:
        last = c["paras"][-1] if c["paras"] else None
        root, seen = last, set()
        while root in parent and root not in seen:
            seen.add(root)
            root = parent[root]
        if not ext_xml or not last:
            status = "unknown"
        else:
            status = "resolved" if (last in done or root in done) else "open"
        extras["comments"].append({"id": c["id"], "author": clean(c["author"]), "date": c["date"],
                                   "status": status, "reply": last in parent,
                                   "text": clean(" ".join("".join(c["parts"]).split()))[:300]})
    return extras


def load(path):
    if os.path.getsize(path) > MAX_FILE:
        die("the file is larger than %d MB" % (MAX_FILE // 2**20))
    if path.lower().endswith(WORD_EXT):
        lines, extras = read_word(path)
        return "Word", lines, extras
    with open(path, "rb") as f:
        raw = f.read(MAX_FILE + 1)
    if raw[:4] == b"%PDF":
        die("this is a PDF: extract its text first (the pdf skill), then run this on the .txt")
    if raw[:2] == b"PK":
        die("this is a zip-based file; only Word files (.docx) are read that way")
    if raw[:2] in (b"\xff\xfe", b"\xfe\xff"):
        return "text", raw.decode("utf-16", "replace").splitlines(), None
    if b"\x00" in raw[:4096]:
        die("this looks like a binary file, not text")
    return "text", raw.decode("utf-8-sig", "replace").splitlines(), None


def fenced(lines):
    """Line numbers inside Markdown code fences, left out of the counts."""
    skip, inside = set(), False
    for n, line in enumerate(lines, 1):
        if re.match(r"\s*(```|~~~)", line):
            inside = not inside
            skip.add(n)
        elif inside:
            skip.add(n)
    return skip


def cells_of(s):
    if "|" in s and (s.startswith("|") or " | " in s):
        return [c.strip() for c in s.strip("|").split("|")]
    return [s]


def opening_id(cells, id_re):
    """The ID that opens a line or table row (first cell, or second after a row number)."""
    for cell in cells[:2]:
        m = id_re.match(LEAD.sub("", cell, count=1))
        if m:
            return m.group(0)
        if not NUMERIC.fullmatch(cell):
            return None
    return None


def series_key(ident):
    m = re.match(r"^(.*?)(\d+)$", ident)
    return (m.group(1), int(m.group(2)), len(m.group(2))) if m else None


def build_ids(openers, mentions, label, max_n):
    defined = set(openers)
    base = defined or set(mentions)
    series, widths, prefixes = defaultdict(set), defaultdict(Counter), Counter()
    for i in base:
        k = series_key(i)
        if k:
            prefixes[k[0]] += 1
            series[k[0]].add(k[1])
            widths[k[0]][k[2]] += 1
    gaps = []
    for p in sorted(series):
        nums = series[p]
        if len(nums) < 3:
            continue
        lo, hi = min(nums), max(nums)
        missing = hi - lo + 1 - len(nums)
        if 0 < missing <= max(5, len(nums) // 5):    # more than that is a numbering scheme, not gaps
            w = widths[p].most_common(1)[0][0]
            gaps += ["%s%0*d" % (p, w, x) for x in range(lo, hi + 1) if x not in nums]
    repeated = [{"id": i, "lines": ls} for i, ls in sorted(openers.items()) if len(ls) > 1]
    undefined, others = [], []
    if defined:
        keys = {series_key(i)[:2] for i in defined if series_key(i)}
        prefixes_defined = {k[0] for k in keys}
        for i, ls in sorted(mentions.items()):
            k = series_key(i)
            if k and k[0] in prefixes_defined:
                if k[:2] not in keys:
                    undefined.append({"id": i, "lines": ls[:max_n]})
            elif i not in defined:
                others.append(i)
    return {"pattern": label, "basis": "opening" if defined else "anywhere", "distinct": len(base),
            "opening_lines": sum(len(v) for v in openers.values()),
            "other_prefixes": {"count": len(others), "samples": others[:max_n]},
            "by_prefix": dict(prefixes.most_common(max_n)),
            "repeated": {"count": len(repeated), "samples": repeated[:max_n]},
            "gaps": {"count": len(gaps), "samples": gaps[:max_n * 3]},
            "undefined_references": {"count": len(undefined), "samples": undefined[:max_n]}}


def add_vague(vague, cat, key, n, smp):
    v = vague.setdefault(cat, {"hits": 0, "lines": [], "terms": Counter(), "samples": []})
    v["hits"] += 1
    v["terms"][key] += 1
    if not v["lines"] or v["lines"][-1] != n:
        v["lines"].append(n)
        v["samples"].append(smp)


def analyse(lines, skip, id_re, label, term_re, lookup, max_n):
    def sample(n, ident, text):
        return {"line": n, "id": ident or "", "text": clean(text)}

    def cap(xs):
        return {"count": len(xs), "samples": xs[:max_n]}

    openers, mentions = defaultdict(list), defaultdict(list)
    kw, codes = Counter(), Counter()
    coded = {"mandatory": 0, "desirable": 0}
    negative, mismatch, placeholders, vague = [], [], [], {}
    ph_hits, req_lines = 0, 0
    compound = {"two_or_more_shall_must": [], "and_or": [], "mandatory_and_desirable_words": [], "inline_lists": []}
    hidden = {"direction_controls": 0, "zero_width": 0, "lines": []}
    exact, bags = defaultdict(list), defaultdict(list)

    for n, raw in enumerate(lines, 1):
        s = raw.strip()
        if n in skip or not s or SEP_ROW.match(s):
            continue
        d, z = len(DIRECTION.findall(s)), len(ZERO_WIDTH.findall(s))
        if d or z:
            hidden["direction_controls"] += d
            hidden["zero_width"] += z
            hidden["lines"].append(n)
        cells = cells_of(s)
        ident = opening_id(cells, id_re)
        if ident:
            openers[ident].append(n)
        for m in id_re.finditer(s):
            if m.group(0) != ident:
                mentions[m.group(0)].append(n)
        hits = list(PLACEHOLDER_RE.finditer(s))
        if hits:
            ph_hits += len(hits)
            more = " (+%d more)" % (len(hits) - 1) if len(hits) > 1 else ""
            placeholders.append(sample(n, ident, snippet(s, hits[0].start(), hits[0].end()) + more))
        if s.startswith("#") or (len(cells) > 1 and not ident and all(
                len(c.split()) <= 3 and c.strip(" *").lower() not in ALL_CODES for c in cells)):
            continue                                  # a heading or a header row: IDs and placeholders only

        code = None                                   # first priority or compliance code cell in a table row
        for c in cells[1:]:
            v = c.strip(" *").lower()
            if (v in ALL_CODES or re.fullmatch(r"[a-z]{1,3}", v)) and not PLACEHOLDER_RE.fullmatch(v):
                key = c.strip(" *")
                codes[key.upper() if len(key) <= 3 else key] += 1
                code = v
                break
        body = " | ".join(c for c in cells if c.strip(" *").lower() != code) if code else s
        if code in MAND_CODES:
            coded["mandatory"] += 1
        elif code in DES_CODES:
            coded["desirable"] += 1
        if code in STRICT_M and not MAND_RE.search(body) and SOFT_RE.search(body):
            mismatch.append(sample(n, ident, "mandatory code, softer wording: " + body[:140]))
        elif code in STRICT_D and HARD_RE.search(body):
            mismatch.append(sample(n, ident, "desirable code, shall or must wording: " + body[:140]))

        found = {k.lower() for k in KEYWORD_RE.findall(MONTH_MAY.sub(" ", body))}
        kw.update(found)
        hard = len(HARD_RE.findall(body))
        is_req = bool(ident or hard)
        req_lines += is_req

        m = NEGATIVE_RE.search(body)
        if m:
            negative.append(sample(n, ident, snippet(body, m.start(), m.end())))
        if term_re is not None:
            masked = PRECISE_RE.sub(lambda x: " " * len(x.group(0)), body)
            for t in term_re.finditer(masked):
                key = norm_term(t.group(0))
                if key in lookup:
                    add_vague(vague, lookup[key], key, n, sample(n, ident, snippet(body, t.start(), t.end())))
        if found:
            at = body.find(ident) if ident else -1
            rest = body[at + len(ident):] if at >= 0 else LEAD.sub("", cells[0], count=1)
            rest = rest.lstrip(" :|.-)\t")
            p = PRONOUN_RE.match(rest)
            if p:
                add_vague(vague, "vague_pronoun", p.group(1).lower(), n, sample(n, ident, rest[:100]))

        if hard >= 2:
            compound["two_or_more_shall_must"].append(sample(n, ident, body[:160]))
        m = AND_OR_RE.search(body)
        if m:
            compound["and_or"].append(sample(n, ident, snippet(body, m.start(), m.end())))
        if MAND_RE.search(body) and SOFT_RE.search(body):
            compound["mandatory_and_desirable_words"].append(sample(n, ident, body[:160]))
        if found and len(LIST_RE.findall(body)) >= 2:
            compound["inline_lists"].append(sample(n, ident, body[:160]))

        if is_req:
            norm = " ".join(re.sub(r"[^\w\s]", " ", id_re.sub(" ", body).lower()).split())
            if len(norm) >= 20:
                exact[norm].append(n)
                toks = frozenset(t for t in norm.split() if len(t) > 2 and t not in STOP)
                if len(toks) >= 5:
                    bags[toks].append((n, norm))

    def group(ls):
        return {"lines": ls, "text": clean(lines[ls[0] - 1].strip()[:120])}

    dup_exact = [group(ls) for ls in exact.values() if len(ls) > 1]
    dup_near = [group([x for x, _ in items]) for items in bags.values()
                if len(items) > 1 and len({nm for _, nm in items}) > 1]
    total = coded["mandatory"] + coded["desirable"]
    rank = {c: i for i, c in enumerate(ORDER)}
    return {
        "requirement_lines": req_lines,
        "ids": build_ids(openers, mentions, label, max_n),
        "obligations": {k: kw.get(k, 0) for k in KEYWORDS},
        "negative_statements": cap(negative),
        "codes": dict(codes.most_common(max_n + 5)),
        "coded_rows": dict(coded, mandatory_share=round(coded["mandatory"] / total, 2) if total else None),
        "code_mismatches": cap(mismatch),
        "placeholders": {"lines": len(placeholders), "hits": ph_hits, "samples": placeholders[:max_n]},
        "vague": {cat: {"hits": v["hits"], "lines": len(v["lines"]), "terms": dict(v["terms"].most_common(max_n)),
                        "samples": v["samples"][:max_n]}
                  for cat, v in sorted(vague.items(), key=lambda kv: rank.get(kv[0], len(ORDER)))},
        "compound": {k: cap(v) for k, v in compound.items()},
        "duplicates": {"exact": cap(dup_exact), "same_words": cap(dup_near)},
        "hidden_characters": dict(hidden, lines=hidden["lines"][:max_n]),
    }


def fmt(s):
    return "    L%d %s%s" % (s["line"], s["id"] + ": " if s["id"] else "", s["text"])


def show(w, title, block):
    w("  %s: %d" % (title, block["count"]))
    for s in block["samples"]:
        w(fmt(s))
    if block["count"] > len(block["samples"]):
        w("    ... %d more" % (block["count"] - len(block["samples"])))


def render(R):
    out = []
    w = out.append
    w("spec_counts: %s (%s, %d lines)" % (R["file"], R["kind"], R["lines"]))
    w("Line numbers refer to the extracted text (--dump prints it). Every count is a lead to check in context.")
    w("")
    w("Lines that look like requirements (an ID opens them, or they say shall or must): %d" % R["requirement_lines"])
    I = R["ids"]
    w("")
    w("Requirement IDs (%s pattern)" % ("default" if I["pattern"] == "default" else "pattern " + I["pattern"]))
    if I["basis"] == "opening":
        w("  defined (an ID opens the line or table row): %d distinct on %d lines" % (I["distinct"], I["opening_lines"]))
        if I["other_prefixes"]["count"]:
            w("  ID-like tokens with other prefixes, only inside text (%d): %s"
              % (I["other_prefixes"]["count"], ", ".join(I["other_prefixes"]["samples"])))
    else:
        w("  no line opens with an ID; %d distinct IDs appear inside text. Check --dump, or set --id-pattern"
          % I["distinct"])
    if I["by_prefix"]:
        w("  by prefix: " + ", ".join("%s %d" % kv for kv in I["by_prefix"].items()))
    if I["repeated"]["count"]:
        w("  opening more than one line (%d): %s" % (I["repeated"]["count"], "; ".join(
            "%s (lines %s)" % (r["id"], ", ".join(map(str, r["lines"][:6]))) for r in I["repeated"]["samples"])))
    if I["gaps"]["count"]:
        w("  gaps in numbering (%d): %s" % (I["gaps"]["count"], ", ".join(I["gaps"]["samples"])))
    if I["undefined_references"]["count"]:
        w("  referred to but never defined (%d): %s" % (I["undefined_references"]["count"], "; ".join(
            "%s (line %s)" % (r["id"], ", ".join(map(str, r["lines"][:4])))
            for r in I["undefined_references"]["samples"])))
    w("")
    w("Obligation keywords, lines holding each ('will' also counts plain future tense; 'may' skips dates like 5 May)")
    w("  " + " | ".join("%s %d" % kv for kv in R["obligations"].items()))
    show(w, "negative statements (shall not, must not, cannot)", R["negative_statements"])
    if R["codes"]:
        w("  codes in table cells (first per row): " + ", ".join("%s %d" % kv for kv in R["codes"].items()))
        c = R["coded_rows"]
        if c["mandatory_share"] is not None:
            w("  mandatory share of coded rows: %d%% (%d mandatory, %d desirable or lower)"
              % (round(c["mandatory_share"] * 100), c["mandatory"], c["desirable"]))
    show(w, "code and wording disagree", R["code_mismatches"])
    w("")
    P = R["placeholders"]
    w("Placeholders: %d hits on %d lines" % (P["hits"], P["lines"]))
    for s in P["samples"]:
        w(fmt(s))
    if P["lines"] > len(P["samples"]):
        w("    ... %d more lines" % (P["lines"] - len(P["samples"])))
    w("")
    w("Vague terms by category")
    if not R["vague"]:
        w("  none found")
    for cat, v in R["vague"].items():
        w("  %s: %d hits on %d lines (%s)" % (NAMES.get(cat, cat), v["hits"], v["lines"],
                                            ", ".join("%s %d" % kv for kv in v["terms"].items())))
        for s in v["samples"]:
            w(fmt(s))
        if v["lines"] > len(v["samples"]):
            w("    ... %d more lines" % (v["lines"] - len(v["samples"])))
    w("")
    w("Compound lines")
    for k, title in (("two_or_more_shall_must", "two or more shall or must"), ("and_or", "and/or"),
                     ("mandatory_and_desirable_words", "mandatory and desirable words together"),
                     ("inline_lists", "lists inside one requirement")):
        show(w, title, R["compound"][k])
    w("")
    w("Duplicates among requirement lines")
    for k, title in (("exact", "exact"), ("same_words", "same words, order or codes differ")):
        D = R["duplicates"][k]
        w("  %s: %d groups" % (title, D["count"]))
        for g in D["samples"]:
            w("    lines %s: %s" % (", ".join(map(str, g["lines"][:8])), g["text"]))
    H = R["hidden_characters"]
    if H["direction_controls"] or H["zero_width"]:
        w("")
        w("Hidden characters: %d direction controls and %d zero-width, on lines %s (shown as <U+....>)"
          % (H["direction_controls"], H["zero_width"], ", ".join(map(str, H["lines"]))))
    Wd = R.get("word")
    if Wd:
        w("")
        w("Word file")
        if Wd["insertions"] or Wd["deletions"]:
            w("  tracked changes still in the file: %d insertions, %d deletions (deleted text is left out above)"
              % (Wd["insertions"], Wd["deletions"]))
        else:
            w("  no tracked changes")
        cs = Wd["comments"]
        if cs:
            st = Counter(c["status"] for c in cs)
            w("  comments: %d (%d open, %d resolved, %d status unknown)"
              % (len(cs), st["open"], st["resolved"], st["unknown"]))
            pending = [c for c in cs if c["status"] != "resolved"]
            for c in pending[:R["max"]]:
                w("    #%s %s%s, %s %s: %s" % (c["id"], c["status"], " reply" if c["reply"] else "",
                                             c["author"] or "no author", c["date"], c["text"]))
            if len(pending) > R["max"]:
                w("    ... %d more not resolved (raise --max, or use --json)" % (len(pending) - R["max"]))
        else:
            w("  no comments")
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser(description="Count what a requirements review needs from a spec (.docx, .md "
                                 "or .txt). Every count is a lead to check in context, not a finding.")
    ap.add_argument("file", help="the spec: .docx, .docm, .dotx, .dotm, .md or .txt")
    ap.add_argument("--max", type=int, default=10, help="examples shown per list (default 10)")
    ap.add_argument("--json", action="store_true", help="print the report as JSON")
    ap.add_argument("--dump", action="store_true", help="print the extracted text with line numbers, then stop")
    ap.add_argument("--id-pattern", default=DEFAULT_ID, help="regular expression for requirement IDs")
    ap.add_argument("--terms", help="JSON file of {category: [terms]}: replaces those categories and adds new "
                                    "ones; an empty list turns a category off")
    a = ap.parse_args()
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    max_n = max(1, a.max)
    try:
        id_re = re.compile(a.id_pattern)
    except re.error as e:
        die("bad --id-pattern: %s" % e)
    term_re, lookup = build_terms(load_terms(a.terms) if a.terms else TERMS)
    if not os.path.isfile(a.file):
        die("no such file: %s" % a.file)
    kind, lines, extras = load(a.file)
    if a.dump:
        for n, line in enumerate(lines, 1):
            print("%5d  %s" % (n, clean(line)))
        return
    label = "default" if a.id_pattern == DEFAULT_ID else a.id_pattern
    R = {"file": os.path.basename(a.file), "kind": kind, "lines": len(lines), "max": max_n}
    R.update(analyse(lines, fenced(lines) if kind == "text" else set(), id_re, label, term_re, lookup, max_n))
    if extras:
        R["word"] = extras
    print(json.dumps(R, indent=1, ensure_ascii=False) if a.json else render(R))


if __name__ == "__main__":
    main()
