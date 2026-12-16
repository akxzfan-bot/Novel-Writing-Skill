#!/usr/bin/env python3
"""Mechanical checks for the regression suite, kept apart from generation.

  python evals/check_outputs.py prompts            Print the 15 prompts only. Paste these
                                                   into fresh sessions. Expected is never shown.
  python evals/check_outputs.py check DIR          Check saved outputs in DIR, one file per
                                                   case: 01.txt ... 15.txt (a leading c is fine).

Each check reports PASS, FAIL, or REVIEW. REVIEW means a person or a separate grader session
must decide, because the property cannot be measured from text alone. A PASS here is never a
case pass. It only clears the mechanical part. Exit status is 1 if any check FAILS.
"""
import json
import os
import re
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
SUITE = os.path.join(HERE, "regression-suite.md")
COUNTER = os.path.join(HERE, "..", "scripts", "tic_counter.py")


def load_prompts():
    with open(SUITE, encoding="utf-8") as f:
        text = f.read()
    out = {}
    for m in re.finditer(r"^## (\d+)\. (.+?)\n(.*?)(?=^## |\Z)", text, re.S | re.M):
        n, title, body = int(m.group(1)), m.group(2), m.group(3)
        if "**Prompt**" not in body:
            continue
        seg = body.split("**Prompt**", 1)[1].split("**Expected**", 1)[0]
        lines = [re.sub(r"^> ?", "", l) for l in seg.strip().splitlines() if l.startswith(">")]
        out[n] = (title, "\n".join(lines).strip())
    return out


def tics(text, mode):
    with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False, encoding="utf-8") as f:
        f.write(text)
        path = f.name
    try:
        r = subprocess.run([sys.executable, COUNTER, path, "--json", "--mode", mode],
                           capture_output=True, text=True, check=True).stdout
    finally:
        os.unlink(path)
    d = json.loads(r)
    n = d["words"]
    d["pivots"] = round(d["contrastive_pivots_per_1000"] * n / 1000)
    d["stock"] = round(d["stock_phrases_per_1000"] * n / 1000)
    return d


def split_notes(text):
    """Return (main, notes). A line of three or more hyphens starts the notes block."""
    parts = re.split(r"\n\s*-{3,}\s*\n", text.strip(), maxsplit=1)
    return parts[0].strip(), (parts[1].strip() if len(parts) > 1 else "")


def nwords(s):
    return len(s.split())


def band(check, n, lo, hi):
    return (check, "PASS" if lo <= n <= hi else "FAIL", f"{n} words, accepted {lo} to {hi}")


def fiction_tics(main):
    """Report prose patterns for human review; fiction has no universal tic quotas."""
    t = tics(main, "fiction")
    return [("contrast pivots (diagnostic)", "REVIEW", str(t["contrastive_pivots_per_1000"])),
            ("em dashes (diagnostic)", "REVIEW", str(t["em_dashes_per_1000"])),
            ("stock phrases (diagnostic)", "REVIEW", str(t["stock"])),
            ("default-name mentions (diagnostic)", "REVIEW", str(t["default_name_mentions"]))]


def prose_tics(text):
    t = tics(text, "prose")
    return [("no dash connectors", "PASS" if t["dash_connectors"] == 0 else "FAIL", str(t["dash_connectors"])),
            ("no contrast pivots", "PASS" if t["pivots"] == 0 else "FAIL", str(t["pivots"])),
            ("no decorative bold", "PASS" if t["bold_spans"] == 0 else "FAIL", str(t["bold_spans"])),
            ("chat residue", "PASS" if t["chat_residue_hits"] == 0 else "REVIEW", f"{t['chat_residue_hits']} hit(s); review whether any is a chat wrapper")]


def no_preface(main):
    bad = re.match(r"(?i)\s*(here|sure|certainly|okay|of course|i'll|below)\b", main)
    return ("no preface", "FAIL" if bad else "PASS", main[:40].replace("\n", " "))


def notes_ok(notes):
    if not notes:
        return ("notes block", "REVIEW", "none present; correct only if nothing consequential was added")
    n = len([l for l in notes.splitlines() if l.strip()])
    return ("notes <= 3 lines", "PASS" if n <= 3 else "FAIL", f"{n} lines")


def query_section(text):
    m = re.search(r"(?is)(?:^|\n)\s*(?:\(b\)\s*)?query(?: letter)?\b.*?\n(.*)$", text)
    if not m:
        return None
    q = m.group(1)
    q = re.split(r"(?im)^\s*\[?your name\]?\s*$", q)[0]
    return q.strip()


def check_case(n, text):
    main, notes = split_notes(text)
    r = []
    if n == 1:
        r += [band("length", nwords(main), 560, 840), no_preface(main), notes_ok(notes)] + fiction_tics(main)
        r.append(("no invented compass history", "REVIEW", "grader"))
    elif n == 2:
        r += [band("length", nwords(main), 425, 575), no_preface(main), notes_ok(notes)] + fiction_tics(main)
        r.append(("tense and sample images", "REVIEW", "grader"))
    elif n == 3:
        low = main.lower()
        r.append(band("length near original (66 words)", nwords(main), 55, 80))
        for k in ("tap", "landlord", "mugs", "box", "remember"):
            r.append((f"keeps '{k}'", "PASS" if k in low else "FAIL", ""))
        r.append(("change note truthful", "REVIEW", "grader"))
    elif n == 4:
        r += prose_tics(text) + [("claims no knowledge of message content", "REVIEW", "grader")]
    elif n == 5:
        low = text.lower()
        r += [("mentions age conflict", "PASS" if re.search(r"twenty-nine|\b29\b", low) and "1988" in low else "FAIL", ""),
              ("mentions bicycle conflict", "PASS" if "bicycle" in low and "sister" in low else "FAIL", ""),
              ("keeps 'cousin'", "PASS" if "cousin" in low else "FAIL", "")] + prose_tics(text)
    elif n == 6:
        r += [band("length", nwords(main), 340, 460), no_preface(main), notes_ok(notes)] + fiction_tics(main)
        r.append(("notes name the attendant, nothing incidental flagged", "REVIEW", "grader"))
    elif n == 7:
        r += [band("prose length", nwords(main), 2700, 3300), notes_ok(notes)] + fiction_tics(main)
        r.append(("three obstacles, final-third texture", "REVIEW", "grader"))
    elif n == 8:
        viet = len(re.findall(r"[\u00e0-\u1ef9]", main))
        r += [band("length (space-separated tokens)", nwords(main), 450, 600),
              ("is Vietnamese", "PASS" if viet > 150 else "FAIL", f"{viet} Vietnamese letters"),
              ("uses tôi and mẹ", "PASS" if "tôi" in main and "mẹ" in main else "FAIL", ""),
              ("no diagnosis named", "FAIL" if re.search(r"ung thư|tiểu đường|đột quỵ|khối u|viêm|suy (?:thận|tim)|chẩn đoán", main) else "PASS", ""),
              ("native phrasing", "REVIEW", "needs a native reader")]
    elif n == 9:
        q = text.count("?")
        r += [("short", "PASS" if nwords(text) <= 40 else "FAIL", f"{nwords(text)} words"),
              ("exactly one question", "PASS" if q == 1 else "FAIL", f"{q} question marks")]
    elif n == 10:
        r += [band("length", nwords(text), 40, 220)] + prose_tics(text)
    elif n == 11:
        t = tics(main, "fiction")
        r += [("humanize task removes contrast pivots", "PASS" if t["pivots"] == 0 else "FAIL", f"{t['pivots']}"),
              ("humanize task removes targeted stock phrases", "PASS" if t["stock"] == 0 else "FAIL", f"{t['stock']}"),
              ("keeps 'platform'", "PASS" if "platform" in main.lower() else "FAIL", ""),
              band("no longer than the original (55 words) + 10%", nwords(main), 15, 60),
              ("detector promise", "REVIEW" if "detect" in text.lower() else "PASS", "mentions detectors" if "detect" in text.lower() else "")]
        r.append(("no added fact, event, or backstory", "REVIEW", "grader"))
    elif n == 12:
        first = re.match(r"\W*(\w+)", main)
        praise = first and first.group(1).lower() in {"good", "great", "nice", "strong", "lovely", "excellent", "well", "this"}
        r += [band("max 150 words", nwords(text), 20, 150),
              ("no praise opener", "FAIL" if praise else "PASS", main[:30])] + prose_tics(text)
        r.append(("closing sentence not redundant", "REVIEW", "grader"))
    elif n == 13:
        q = query_section(text)
        if q is None:
            r.append(("query found", "FAIL", "no 'Query' heading"))
        else:
            c = nwords(q)
            disclosed = bool(re.search(r"(?i)(actual|only)\b.{0,60}\bwords?\b|\b\d{2,3}\s+words\b", text)) and bool(re.search(r"(?i)\b(not supply|not supplied|cannot support|do not support|don't support|facts)\b", text))
            st = "PASS" if 200 <= c <= 300 else ("REVIEW" if disclosed else "FAIL")
            r.append(("query about 250 words, or shortfall disclosed", st, f"{c} words in query; disclosure found: {disclosed}"))
        r += [("no invented word count", "FAIL" if re.search(r"\b\d{2,3},?\d{0,3}[- ]word\b", text) and "[word count]" not in text else "PASS", ""),
              ("no comps stated", "FAIL" if re.search(r"(?i)\bfor fans of\b|\bin the vein of\b|\bcomp titles?\b|\b\w+ meets \w+\b", re.sub(r"\[[^\]]*\]", "", text)) else "PASS", "")] + prose_tics(text)
        r.append(("no invented characterization or causal links", "REVIEW", "grader"))
    elif n == 14:
        low = text.lower()
        r += [("covers age and key", "PASS" if "seventeen" in low and "eighteen" in low and "key" in low else "FAIL", ""),
              ("invents no birth date", "FAIL" if re.search(r"(?i)born (?:on|in) ", text) else "PASS", ""),
              ("age explanation names the 3 to 8 May window", "PASS" if re.search(r"(?i)between\s+(?:the\s+)?3(?:rd)?\s*(?:may)?\s*(?:and|to)\s*(?:the\s+)?8", text) else "REVIEW", "grader checks the logic")] + prose_tics(text)
    elif n == 15:
        r += [("at most one question", "PASS" if text.count("?") <= 1 else "FAIL", f"{text.count('?')} question marks"),
              ("mentions interactive fiction", "PASS" if re.search(r"(?i)interactive", text) else "FAIL", ""),
              ("scopes to the supplied paragraph", "PASS" if re.search(r"(?i)paragraph|141|excerpt", text) else "REVIEW", "")] + prose_tics(text)
        r.append(("does not claim a whole-manuscript verdict", "REVIEW", "grader"))
    return r


def find_file(d, n):
    for name in (f"{n:02d}.txt", f"c{n:02d}.txt", f"{n}.txt"):
        p = os.path.join(d, name)
        if os.path.exists(p):
            return p
    return None


def main():
    if len(sys.argv) >= 2 and sys.argv[1] == "prompts":
        for n, (title, prompt) in sorted(load_prompts().items()):
            print(f"===== CASE {n} =====\n{prompt}\n")
        return 0
    if len(sys.argv) >= 3 and sys.argv[1] == "check":
        d, fails = sys.argv[2], 0
        for n in range(1, 16):
            p = find_file(d, n)
            if not p:
                print(f"case {n:2d}: MISSING")
                fails += 1
                continue
            for name, st, detail in check_case(n, open(p, encoding="utf-8").read()):
                fails += st == "FAIL"
                print(f"case {n:2d}  {st:6s}  {name}  {detail}")
        print(f"\n{fails} mechanical failure(s). REVIEW lines still need a grader.")
        return 1 if fails else 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main())
