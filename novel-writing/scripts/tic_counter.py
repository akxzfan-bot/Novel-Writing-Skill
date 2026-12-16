#!/usr/bin/env python3
"""Count common machine-prose tics in a plain-text passage.

Usage: python scripts/tic_counter.py FILE [--json] [--mode fiction|prose]

--mode fiction (default): measures patterns in manuscript prose.
--mode prose: measures patterns in author-facing text such as critiques, notes,
synopses, queries, and replies.

Reports counts for em dashes, dash connectors, contrastive pivots (including
semicolon, colon, and "X passed; Y remained" forms), stock phrases, default
names, and filter words, plus sentence-length statistics and candidate lines
for review. Counts are diagnostic signals, not universal quality thresholds.
Curly quotes and apostrophes are normalized first.

Two measures are candidates for a reader to judge, not verdicts:
- triad candidates: three-item lists of single words ("tired, hungry, and cold").
- short paragraph closers: a paragraph whose last sentence is six words or
  fewer. The tool cannot tell whether a closer is reflective, so it also lists
  the final sentence of each scene (split on ---, * * *, or a heading).

Counts are heuristics. Read the flagged lines before acting on a number.
"""
import json
import re
import statistics
import sys

STOCK = [
    r"breath (?:he|she|they|i) (?:didn't|did not|hadn't) know",
    r"let out a breath", r"sucked in a breath", r"heart (?:hammered|pounded|skipped|raced)",
    r"pulse quickened", r"stomach (?:dropped|knotted|twisted|lurched)",
    r"shiver ran", r"chill (?:crept|ran)", r"goosebumps",
    r"eyes (?:widened|narrowed|sparkled|glinted)", r"\borbs\b",
    r"jaw (?:tightened|clenched)", r"knuckles (?:turned )?white", r"nostrils flared",
    r"a mixture of", r"a flicker of", r"a hint of", r"ghost of a smile", r"a ghost of",
    r"something shifted", r"something in (?:his|her|their) chest", r"the air between",
    r"the weight of", r"couldn't help but", r"could not help but", r"found (?:himself|herself|themselves)",
    r"silence stretched", r"silence was deafening", r"time seemed to slow", r"world narrowed",
    r"barely above a whisper", r"\bsmirk(?:ed|s)?\b", r"chuckled darkly", r"a beat passed",
]
NAMES = [
    "Elara", "Elena", "Elias", "Eleanor", "Lyra", "Lila", "Mira", "Kael", "Kaelen",
    "Thorne", "Vance", "Voss", "Silas", "Aldric", "Seraphina", "Aria", "Finn", "Jax",
    "Marcus", "Maya", "Evelyn", "Lena", "Sarah Chen", "Dr. Chen",
]
AI_WORDS = [
    "additionally", "align with", "bolstered", "crucial", "deep dive", "delve", "enduring",
    "garner", "highlight(?:s|ed|ing)?", "interplay", "intricate", "intricacies", "meticulous(?:ly)?",
    "pivotal", "robust", "showcas(?:e|es|ed|ing)", "tapestry", "testament", "underscor(?:e|es|ed|ing)",
    "vibrant", "landscape",
    "palpable", "symphony of", "dance of", "shrouded", "veil of", "echoes of", "unbidden",
    "visceral", "cacophony", "ethereal", "kaleidoscope", "labyrinthine", "ministrations",
    "a sense of", "little did",
]
RIDERS = r",\s+(?:highlighting|underscoring|emphasizing|ensuring|reflecting|symbolizing|contributing to|cultivating|fostering|encompassing|showcasing|revealing|betraying)\b"
RESIDUE = [
    r"\b(?:I )?hope this helps\b", r"\bgreat question\b", r"\bcertainly!", r"\bof course!",
    r"\blet me know if\b", r"\bwould you like me to\b", r"\bwant me to\b",
    r"\bhere(?:'s| is) (?:a|the|your|an)\b",
]
FILTER = r"\b(?:felt|saw|noticed|seemed|realized|watched|heard|wondered)\b"
PIVOTS = [
    r"\bnot (?:just |only |merely )?[^.;!?\n]{1,60}?,? but\b",
    r"\b(?:wasn't|isn't|weren't|aren't|didn't|doesn't) [^.;!?\n]{1,50}?[.;,:\u2014\u2013-]\s*(?:it|he|she|they|that|this) (?:was|were|is|are)\b",
    r"\b(?:was|is|were|are) not [^.;!?\n]{1,50}?[.;,:\u2014\u2013-]\s*(?:it|he|she|they|that|this) (?:was|were|is|are)\b",
    r"\bless [^.;!?\n]{1,40}? than\b",
    # not X; Y and not X: Y
    r"\b(?:(?:was|is|were|are) not|not (?:just|only|merely)) [^.;:!?\n]{1,40}[;:]\s+(?:it|he|she|they|that|this|but|something)\b",
    # replacement pivot: "the anger had passed; the older hurt remained"
    r"\b(?:passed|gone|faded|ebbed|lifted|worn off|burned out)\b[^.!?\n]{0,25}[;:]\s*[^.!?\n]{0,50}\b(?:remained|stayed|lingered|endured|was left|was all that)\b",
    # substitute after a semicolon or colon: "; the older hurt"
    r"[;:]\s*(?:the |a |an |what |something )?(?:older|deeper|truer|quieter|heavier|colder|realer|worse)\b",
]
TRIAD = r"\b([A-Za-z'-]+),\s+([A-Za-z'-]+),?\s+(?:and|or)\s+([A-Za-z'-]+)\b"


def words(text):
    return re.findall(r"[^\W_]+(?:['\u2019-][^\W_]+)*", text)


def sentences(text):
    parts = re.split(r"(?<=[.!?])[\"'\u201d\u2019)]*\s+", text)
    return [p for p in parts if re.search(r"\w", p)]


def normalize(text):
    """Straighten curly quotes and apostrophes so contraction patterns match."""
    return (text.replace("\u2019", "'").replace("\u2018", "'")
                .replace("\u201c", '"').replace("\u201d", '"'))


def merged_count(text, patterns, flags=re.I):
    """Count matches, merging overlaps so one pivot found by two patterns counts once."""
    spans = sorted((m.start(), m.end()) for p in patterns for m in re.finditer(p, text, flags))
    n, end = 0, -1
    for s, e in spans:
        if s >= end:
            n += 1
            end = e
        else:
            end = max(end, e)
    return n


def paragraph_closers(text, max_words=6):
    """Last sentences of multi-sentence narration paragraphs that are max_words or fewer."""
    hits = []
    for para in re.split(r"\n\s*\n", text):
        para = para.strip()
        if not para or re.match(r'^(?:---|#|\||-|\*|"|\u2013|\u2014)', para):
            continue
        sents = sentences(para)
        if len(sents) < 2:
            continue
        last = sents[-1].strip()
        if '"' in last:
            continue
        if len(words(last)) <= max_words:
            hits.append(last)
    return hits


def scene_endings(text):
    """Final sentence of each scene, for a reader to judge. Notes blocks are skipped."""
    segs = re.split(r"\n\s*(?:-{3,}|\*\s*\*\s*\*|#{1,6}\s.*)\s*\n", "\n" + text + "\n")
    out = []
    for seg in segs:
        seg = seg.strip()
        if not seg or re.match(r"(?i)[*_]*(?:notes?|change note|ghi ch\u00fa)\b", seg):
            continue
        sents = sentences(seg)
        if sents:
            out.append(sents[-1].strip())
    return out


def repeated_openings(text, run=3):
    """Count runs of `run` or more consecutive sentences sharing a first word."""
    firsts = []
    for para in re.split(r"\n\s*\n", text):
        for sent in sentences(para):
            w = re.findall(r"[\w'\u2019]+", sent)
            firsts.append(w[0].lower() if w else "")
    runs, count = 0, 1
    for a, b in zip(firsts, firsts[1:]):
        count = count + 1 if a and a == b else 1
        if count == run:
            runs += 1
    return runs


def find_lines(text, patterns, flags=re.I):
    """Return short, deduplicated snippets around each match."""
    seen, hits = set(), []
    for pat in patterns:
        for m in re.finditer(pat, text, flags):
            a, b = max(m.start() - 40, 0), min(m.end() + 40, len(text))
            snippet = " ".join(text[a:b].split())
            if snippet not in seen:
                seen.add(snippet)
                hits.append("..." + snippet + "...")
    return hits



def strip_notes(text):
    """Return prose text with any trailing horizontal-rule Notes block removed."""
    parts = re.split(r"\n\s*-{3,}\s*\n", text.strip())
    if len(parts) > 1 and re.match(r"(?i)[*_]*(?:notes?|change note|ghi ch\u00fa)\b", parts[-1].strip()):
        return "\n\n---\n\n".join(parts[:-1]).strip()
    return text


def paragraph_stats(text):
    """Return (mean_words, cv) across non-heading, non-rule paragraphs."""
    paras = []
    for para in re.split(r"\n\s*\n", text):
        para = para.strip()
        if not para or re.match(r"^(?:---|#|\*\s*\*\s*\*)", para):
            continue
        w = len(words(para))
        if w > 0:
            paras.append(w)
    if not paras:
        return 0.0, 0.0
    mean = statistics.mean(paras)
    sd = statistics.pstdev(paras) if len(paras) > 1 else 0.0
    return round(mean, 1), (round(sd / mean, 2) if mean else 0.0)


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    text = normalize(open(sys.argv[1], encoding="utf-8").read())
    n = max(len(words(text)), 1)
    per = lambda c: round(c * 1000 / n, 2)

    mode = "prose" if ("--mode" in sys.argv and sys.argv[sys.argv.index("--mode") + 1] == "prose") else "fiction"
    em_all = text.count("\u2014") + text.count(" -- ")
    interrupts = len(re.findall(r"\u2014[\"\u201d]", text))
    em = em_all if mode == "prose" else max(em_all - interrupts, 0)
    dash_connectors = len(re.findall(r"\w\s+(?:—|--|–)\s+\w", text))
    pivots = merged_count(text, PIVOTS)
    stock = sum(len(re.findall(p, text, re.I)) for p in STOCK)
    names = sum(len(re.findall(r"\b" + re.escape(nm) + r"\b", text)) for nm in NAMES)
    filt = len(re.findall(FILTER, text, re.I))
    ai_words = sum(len(re.findall(r"\b" + w + r"\b", text, re.I)) for w in AI_WORDS)
    riders = len(re.findall(RIDERS, text, re.I))
    residue = sum(len(re.findall(p, text, re.I)) for p in RESIDUE)
    bold = text.count("**") // 2
    openings = repeated_openings(text)
    triads = len(re.findall(TRIAD, text))
    closers = paragraph_closers(text)
    endings = scene_endings(text)
    prose_text = strip_notes(text)
    prose_n = len(words(prose_text))
    para_mean, para_var = paragraph_stats(prose_text)
    lens = [len(words(s)) for s in sentences(text)] or [0]
    mean = statistics.mean(lens)
    sd = statistics.pstdev(lens) if len(lens) > 1 else 0.0

    report = {
        "words": n,
        "prose_words": prose_n,
        "em_dashes_per_1000": per(em),
        "dash_connectors": dash_connectors,
        "contrastive_pivots_per_1000": per(pivots),
        "stock_phrases_per_1000": per(stock),
        "default_name_mentions": names,
        "filter_words_per_1000": per(filt),
        "mode": mode,
        "ai_words_per_1000": per(ai_words),
        "ing_riders_per_1000": per(riders),
        "chat_residue_hits": residue,
        "bold_spans": bold,
        "repeated_opening_runs": openings,
        "triad_candidates_per_1000": per(triads),
        "short_paragraph_closers": len(closers),
        "scene_final_sentences": endings[:12],
        "sentence_length_mean": round(mean, 1),
        "sentence_length_variation": round(sd / mean, 2) if mean else 0,
        "paragraph_length_mean": para_mean,
        "paragraph_length_variation": para_var,
        "flagged_pivot_lines": find_lines(text, PIVOTS)[:8],
        "flagged_stock_lines": find_lines(text, STOCK)[:8],
    }
    if "--json" in sys.argv:
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return
    print(f"words: {n}  (prose excluding notes: {prose_n})")
    print(f"mode: {mode}")
    print(f"em dashes / 1000:           {report['em_dashes_per_1000']}  (diagnostic)")
    print(f"dash connectors:            {report['dash_connectors']}  (review in context)")
    print(f"contrastive pivots / 1000:  {report['contrastive_pivots_per_1000']}  (diagnostic)")
    print(f"stock phrases / 1000:       {report['stock_phrases_per_1000']}  (diagnostic)")
    print(f"default-name mentions:      {names}")
    print(f"AI words / 1000:            {report['ai_words_per_1000']}  (informational; cluster = tell)")
    print(f"-ing riders / 1000:         {report['ing_riders_per_1000']}")
    print(f"chat residue hits:          {residue}  (review in context)")
    print(f"bold spans:                 {bold}  (review against requested format)")
    print(f"repeated-opening runs:      {openings}")
    print(f"triad candidates / 1000:    {report['triad_candidates_per_1000']}  (candidates; vary list length unless there are three real items)")
    print(f"short paragraph closers:    {len(closers)}  (candidates; a reader decides whether each is reflective)")
    print(f"filter words / 1000:        {report['filter_words_per_1000']}  (informational)")
    print(f"sentence length mean/var:   {report['sentence_length_mean']} / {report['sentence_length_variation']}  (low variation suggests uniform rhythm)")
    print(f"paragraph length mean/var:  {para_mean} / {para_var}  (low variation suggests uniform paragraphs)")
    if endings:
        print("\nscene_final_sentences (review for repetitive reflective endings):")
        for s in endings[:12]:
            print("  -", s)
    if closers:
        print("\nshort_paragraph_closers:")
        for s in closers[:8]:
            print("  -", s)
    for key in ("flagged_pivot_lines", "flagged_stock_lines"):
        if report[key]:
            print(f"\n{key}:")
            for line in report[key]:
                print("  -", line)


if __name__ == "__main__":
    main()
