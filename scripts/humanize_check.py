#!/usr/bin/env python3
"""Mechanical checks for the humanization skill. Python 3.8+, no dependencies.

  humanize_check.py preserve ORIGINAL REVISED [--strict] [--json]
      Fails (exit 1) when a number, URL, link target, code span, code block,
      or quotation found in ORIGINAL is absent from REVISED. Numbers match
      on their digits, so "34-item" and "34 items" agree. Numbers that only
      appear in headings (section ordinals) are reported, not failed. Warns
      on new items and on a length ratio outside 0.6-1.4, the bounds
      SlopShape v2 used for its own rewording gate (Appendix J). --strict
      turns the "new item" warnings into failures.

  humanize_check.py shape FILE [--fail-on-structural] [--json]
      Lists review cues keyed to step 3 of SKILL.md. English patterns only.
      A lint that points at lines to reread: it is not a detector, does not
      infer authorship, and prints no score.
"""
import argparse
import json
import re
import sys
from collections import Counter

FENCE = re.compile(r"^(```|~~~)[^\n]*\n.*?^\1[ \t]*$", re.S | re.M)
INLINE_CODE = re.compile(r"`[^`\n]+`")
URL = re.compile(r"https?://[^\s<>\"'`\])]+")
LINK_TARGET = re.compile(r"\]\(\s*<?([^)\s>]+)>?[^)]*\)")
CORE = re.compile(r"\d+(?:[.,]\d+)*%?")
HEADING_LINE = re.compile(r"^#{1,6}\s.*$", re.M)
QUOTE = re.compile(r"[\"\u201c]([^\"\u201c\u201d\n]{12,400})[\"\u201d]")
QUOTED = re.compile(r"[\"\u201c][^\"\u201c\u201d\n]{1,400}[\"\u201d]")
WORD = re.compile(r"[^\W_]+(?:['\u2019-][^\W_]+)*")
EDGE = ".,;:!?()[]{}<>\"'\u201c\u201d\u2018\u2019*_~|"


def read(path):
    with open(path, encoding="utf-8") as handle:
        return handle.read()


def norm_space(text):
    return re.sub(r"\s+", " ", text).strip()


def extract(text):
    """Return {category: Counter} of the items a revision must not lose."""
    fences = [m.group(0).strip() for m in FENCE.finditer(text)]
    prose = FENCE.sub("\n", text)
    inline = INLINE_CODE.findall(prose)
    prose_nocode = INLINE_CODE.sub(" ", prose)
    targets = [t for t in LINK_TARGET.findall(prose_nocode)]
    urls = [u.rstrip(".,;:!?") for u in URL.findall(prose_nocode)]
    bare = URL.sub(" ", LINK_TARGET.sub("] ", prose_nocode))
    quotes = [norm_space(q) for q in QUOTE.findall(bare) if len(q.split()) >= 3]
    def number_tokens(chunk):
        found = []
        for token in chunk.split():
            token = token.strip(EDGE)
            while token.endswith((".", ",", ";", ":")):
                token = token[:-1]
            if token and any(ch.isdigit() for ch in token):
                found.append(token)
        return found

    heading_numbers = number_tokens(" ".join(HEADING_LINE.findall(bare)))
    numbers = number_tokens(HEADING_LINE.sub(" ", bare))
    return {
        "code block": Counter(fences),
        "code span": Counter(inline),
        "url": Counter(urls),
        "link target": Counter(targets),
        "quotation": Counter(quotes),
        "number or id": Counter(numbers),
        "heading number": Counter(heading_numbers),
    }


def cores(counter):
    """Digit groups of every token in a Counter, e.g. '34-item' -> {'34'}."""
    found = set()
    for token in counter:
        found.update(c.rstrip(".,") for c in CORE.findall(token))
    return found


def strip_quotes(text):
    """Remove quoted spans; the skill exempts quoted material from shape rules."""
    return QUOTED.sub(" ", text)


def sentences(text):
    prose = INLINE_CODE.sub(" ", FENCE.sub("\n", text))
    parts = re.split(r"(?<=[.!?])\s+|\n{2,}", prose)
    return [norm_space(p).lower() for p in parts if len(p.split()) >= 4]


def word_count(text):
    return len(WORD.findall(FENCE.sub("\n", text)))


def short(item, limit=90):
    item = norm_space(item)
    return item if len(item) <= limit else item[: limit - 1] + "\u2026"


def cmd_preserve(args):
    original, revised = read(args.original), read(args.revised)
    before, after = extract(original), extract(revised)
    missing, added, reduced, headings = [], [], [], []
    numeric = ("number or id", "heading number")
    cores_before = cores(before["number or id"]) | cores(before["heading number"])
    cores_after = cores(after["number or id"]) | cores(after["heading number"])

    def digits_kept(item, pool):
        own = [c.rstrip(".,") for c in CORE.findall(item)]
        return bool(own) and all(c in pool for c in own)

    for category in before:
        for item, count in before[category].items():
            have = after[category].get(item, 0)
            if category in numeric:
                have += sum(after[other].get(item, 0) for other in numeric if other != category)
            if have == 0:
                if category in numeric and digits_kept(item, cores_after):
                    continue
                if category == "heading number":
                    headings.append(item)
                else:
                    missing.append((category, item))
            elif have < count:
                reduced.append((category, item, count, have))
        for item in after[category]:
            if item in before[category]:
                continue
            if category in numeric:
                if any(item in before[other] for other in numeric) or digits_kept(item, cores_before):
                    continue
                if category == "heading number":
                    continue
            added.append((category, item))
    words_before, words_after = word_count(original), word_count(revised)
    ratio = words_after / words_before if words_before else 0.0
    old_sentences = set(sentences(original))
    new_sentences = sentences(revised)
    kept = sum(1 for s in new_sentences if s in old_sentences)
    unchanged = kept / len(new_sentences) if new_sentences else 0.0
    warnings = []
    if headings:
        warnings.append("numbers dropped from headings (ordinals?): " + ", ".join(sorted(headings)))
    if not 0.6 <= ratio <= 1.4:
        warnings.append(f"length ratio {ratio:.2f} is outside 0.6-1.4")
    if unchanged >= 0.9:
        warnings.append(f"{unchanged:.0%} of revised sentences are verbatim from the original: close to a copy")
    failed = bool(missing) or (args.strict and bool(added))
    if args.json:
        print(json.dumps({
            "ok": not failed,
            "missing": [{"category": c, "item": i} for c, i in missing],
            "new": [{"category": c, "item": i} for c, i in added],
            "repeated_less": [{"category": c, "item": i, "before": b, "after": a} for c, i, b, a in reduced],
            "words": {"original": words_before, "revised": words_after, "ratio": round(ratio, 3)},
            "sentences_unchanged": round(unchanged, 3),
            "warnings": warnings,
        }, ensure_ascii=False, indent=2))
        return 1 if failed else 0
    print(f"preserve: {args.original} -> {args.revised}")
    print(f"  words {words_before} -> {words_after} (ratio {ratio:.2f}); {unchanged:.0%} of revised sentences unchanged")
    if missing:
        print(f"  MISSING from revision ({len(missing)}): restore, or flag the change to the user")
        for category, item in missing:
            print(f"    [{category}] {short(item)}")
    if added:
        label = "NEW in revision" if args.strict else "new in revision"
        print(f"  {label} ({len(added)}): confirm each comes from supplied material")
        for category, item in added:
            print(f"    [{category}] {short(item)}")
    if reduced:
        print(f"  repeated less often ({len(reduced)}): fine if a restatement was removed")
        for category, item, count, have in reduced:
            print(f"    [{category}] {short(item)}  {count} -> {have}")
    for warning in warnings:
        print(f"  warning: {warning}")
    print("  result: " + ("FAIL" if failed else "ok"))
    return 1 if failed else 0


ROADMAP = [
    r"\bin this (post|article|guide|piece|blog|tutorial|essay)\b[^.?!\n]{0,80}\b(we|i|you)(['\u2019]ll| will|['\u2019]re going to| are going to)\b",
    r"\b(we|i)(['\u2019]ll| will) (cover|explore|walk (you )?through|look at|dive into|discuss|break down|examine|show you|explain|go over|unpack)\b",
    r"\bthis (post|article|guide|piece|tutorial) (covers|explores|explains|walks|will|looks at|breaks down|outlines|dives)\b",
    r"\bhere['\u2019]?s what (you['\u2019]ll learn|we['\u2019]ll cover|you need to know)\b",
    r"\blet['\u2019]?s (dive|jump|dig) (right )?in\b",
    r"\bread on to (learn|find out|discover|see)\b",
    r"\bby the end of this (post|article|guide)\b",
]
CLOSER_HEADING = r"^(conclusions?|summary|final thoughts|key takeaways?|takeaways?|wrapping up|wrap[- ]up|in closing|closing thoughts|the bottom line|bottom line|recap|in summary|to sum up)\b"
CLOSER_OPENER = r"^(in conclusion|in summary|in short|to sum up|to summari[sz]e|to recap|ultimately|all in all|at the end of the day|in the end|overall|the bottom line is|as we['\u2019]ve seen|as you can see|long story short)\b"
LEGACY = [
    r"\bgone are the days\b",
    r"\bthe old way\b",
    r"\b(traditional|legacy|old-school|outdated|conventional) (approach(es)?|methods?|tools?|systems?|solutions?|process(es)?|ways?|models?|checklists?)\b",
    r"\bno longer (enough|sufficient|cuts it|works)\b",
    r"\bbuilt for a (slower|different|bygone|simpler) era\b",
    r"\b(modern|next-gen(eration)?) (teams?|businesses|companies|organi[sz]ations|solutions?|approach(es)?|platforms?)\b",
]
STAKES = [
    r"\bin today['\u2019]?s (fast-paced|competitive|digital|ever-changing|ever-evolving|rapidly (changing|evolving)|crowded|complex)\b",
    r"\b(more|as) (important|critical|crucial) (than|as) ever\b",
    r"\bnow more than ever\b",
    r"\b(can['\u2019]?t|cannot|can no longer) afford\b",
    r"\bthe stakes (are|have never been|couldn['\u2019]?t be) (high|higher)\b",
    r"\b(fall|falling|left|lagging) behind\b",
    r"\bmake or break\b",
    r"\bthe cost of (inaction|doing nothing|getting it wrong)\b",
]
PARTICIPATION = (
    r"\b(leave a comment|in the comments|reply to (this|us|me)|email (us|me)|write to (us|me)|contact us|get in touch"
    r"|reach out|join (our|the|us)\b[^.\n]{0,40}|subscribe|sign up|rsvp|take (the|our) survey|send (us )?(your )?feedback"
    r"|let (us|me) know|tell us|open an issue|pull requests?|office hours)\b"
    r"|mailto:|[\w.+-]+@[\w-]+\.[\w.-]+|github\.com|discord\.gg"
)
TITLE_FORMULA = r"^(how to\b|\d+ (ways|tips|steps|reasons|things|strategies|secrets|mistakes|best)\b|the (ultimate|complete|definitive|essential) guide\b|.*\beverything you need to know\b|(unlock|boost|master|supercharge|transform|maximi[sz]e)\b)"
ATTRIBUTION = r"\b(according to|said|says|told|wrote|writes|reported|reports|found that|cited)\b"
STOCK = [
    r"\bit['\u2019]?s (important|worth) (to note|noting)\b", r"\bwhen it comes to\b",
    r"\bplays? an? (crucial|vital|key|pivotal) role\b", r"\ba testament to\b", r"\bdelve\b",
    r"\bnavigat(e|ing) the (landscape|complexit(y|ies)|world)\b", r"\bin the (realm|world) of\b",
    r"\bgame[- ]changer\b", r"\bunlock the (power|potential)\b", r"\bseamless(ly)?\b",
    r"\bat its core\b", r"\bin today['\u2019]?s world\b", r"\blook no further\b",
    r"\bwhether you['\u2019]?re\b[^.\n]{0,60}\bor\b", r"\bnot only\b[^.\n]{0,80}\bbut also\b",
]


def cmd_shape(args):
    text = read(args.file)
    lines = FENCE.sub(lambda m: "\n" * m.group(0).count("\n"), text).split("\n")
    heading = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")
    title = None
    heads = []
    for number, line in enumerate(lines, 1):
        match = heading.match(line)
        if match:
            level, label = len(match.group(1)), match.group(2)
            if title is None and level == 1:
                title = (number, label)
            else:
                heads.append((number, level, label))
        elif title is None and line.strip() and not heads:
            title = (number, line.strip().strip("*_ "))
    paragraphs, start, buffer = [], None, []
    for number, line in enumerate(lines + [""], 1):
        if line.strip() and not heading.match(line):
            if not buffer:
                start = number
            buffer.append(line.strip())
        elif buffer:
            paragraphs.append((start, " ".join(buffer)))
            buffer = []
    if title and paragraphs and paragraphs[0][0] == title[0]:
        paragraphs = paragraphs[1:]
    first_unit = heads[0][0] if heads else (paragraphs[2][0] if len(paragraphs) > 2 else len(lines) + 1)
    structural, surface, editorial = [], [], []

    def scan(patterns, line_no, body):
        body = strip_quotes(body)
        for pattern in patterns:
            found = re.search(pattern, body, re.I)
            if found:
                lo, hi = max(0, found.start() - 30), min(len(body), found.end() + 40)
                return short(body[lo:hi], 100)
        return None

    for line_no, body in paragraphs:
        hit = scan(ROADMAP, line_no, body)
        if hit:
            where = "before the first unit" if line_no < first_unit else "mid-text"
            structural.append((line_no, f"flow announced {where}", "strong", hit))
        hit = scan(LEGACY, line_no, body)
        if hit:
            structural.append((line_no, "legacy-versus-modern framing", "strong", hit))
        hit = scan(STAKES, line_no, body)
        if hit:
            structural.append((line_no, "stakes escalation", "weak", hit))
        for pattern in STOCK:
            found = re.search(pattern, strip_quotes(body), re.I)
            if found:
                surface.append((line_no, found.group(0)))
    for line_no, _level, label in heads:
        if re.search(CLOSER_HEADING, label.strip("*_ "), re.I):
            structural.append((line_no, "summary or conclusion stage", "strong", label))
    for line_no, body in paragraphs[-2:]:
        if re.search(CLOSER_OPENER, body, re.I):
            structural.append((line_no, "closing restatement", "strong", short(body, 100)))
    body_text = " ".join(body for _n, body in paragraphs)
    confirm = []
    if paragraphs and not re.search(PARTICIPATION, body_text, re.I):
        confirm.append("no reader route beyond the page was found (a product call to action does not count). "
                       "Strong finding, but correct as is when no real channel exists.")
    first_person = len(re.findall(r"\b(i|i['\u2019]m|i['\u2019]ve|my|me|we|we['\u2019]re|we['\u2019]ve|our|us)\b", body_text, re.I))
    second_person = len(re.findall(r"\b(you|your|you['\u2019]re)\b", body_text, re.I))
    attributions = len(re.findall(ATTRIBUTION, body_text, re.I)) + len(QUOTE.findall(body_text))
    if paragraphs and first_person == 0 and attributions == 0:
        confirm.append("no first person and no attributed source: check who is speaking (detached explainer voice is a weak cue).")
    if title and re.search(TITLE_FORMULA, title[1], re.I):
        editorial.append((title[0], "formulaic title", title[1]))
    sections = []
    bounds = [h[0] for h in heads if h[1] == 2] + [len(lines) + 1]
    for begin, end in zip(bounds, bounds[1:]):
        kinds = []
        for line in lines[begin:end - 1]:
            stripped = line.strip()
            if not stripped:
                continue
            kind = ("h" if heading.match(line) else "ul" if re.match(r"[-*+]\s", stripped)
                    else "ol" if re.match(r"\d+[.)]\s", stripped) else "quote" if stripped.startswith(">")
                    else "table" if stripped.startswith("|") else "p")
            if not kinds or kinds[-1] != kind:
                kinds.append(kind)
        sections.append(tuple(kinds))
    if len(sections) >= 3:
        pattern, count = Counter(sections).most_common(1)[0]
        if len(pattern) >= 2 and count / len(sections) >= 0.75:
            editorial.append((bounds[0], "repeated section template",
                              f"{count} of {len(sections)} sections are {' > '.join(pattern)}"))
    words = word_count(text)
    structural.sort()
    report = {
        "file": args.file, "words": words, "sections": len(sections),
        "voice": {"first_person": first_person, "second_person": second_person, "attributions": attributions},
        "structural": [{"line": n, "cue": c, "basis": b, "text": t} for n, c, b, t in structural],
        "confirm": confirm,
        "editorial": [{"line": n, "cue": c, "text": t} for n, c, t in editorial],
        "surface": [{"line": n, "text": t} for n, t in surface],
    }
    strong = any(basis == "strong" for _n, _c, basis, _t in structural)
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
        return 2 if args.fail_on_structural and strong else 0
    print(f"shape: {args.file}  ({words} words, {len(sections)} H2 sections; "
          f"first person {first_person}, second person {second_person}, attributions {attributions})")
    if words >= 800:
        print("  length: 800+ words. Short posts leaned human in the study; length alone did not separate the groups.")
    print("  structural cues (SKILL.md step 3):" + ("" if structural else " none"))
    for line_no, cue, basis, excerpt in structural:
        print(f"    L{line_no:<4} {cue} [{basis}]  {excerpt}")
    if confirm:
        print("  to confirm by reading (cannot be decided from the text):")
        for note in confirm:
            print(f"    - {note}")
    if editorial:
        print("  editorial notes (no study basis):")
        for line_no, cue, excerpt in editorial:
            print(f"    L{line_no:<4} {cue}: {excerpt}")
    if surface:
        print("  surface cues (sentence pass, lowest priority):")
        for line_no, phrase in surface:
            print(f"    L{line_no:<4} {phrase}")
    print("  Cues mark lines to reread. A cue can be the right choice; no cue does not mean the structure is sound.")
    return 2 if args.fail_on_structural and strong else 0


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    preserve = sub.add_parser("preserve", help="check that a revision kept numbers, links, code, and quotations")
    preserve.add_argument("original")
    preserve.add_argument("revised")
    preserve.add_argument("--strict", action="store_true", help="fail on new numbers, links, code, or quotations too")
    preserve.add_argument("--json", action="store_true")
    preserve.set_defaults(run=cmd_preserve)
    shape = sub.add_parser("shape", help="list structural review cues (English patterns)")
    shape.add_argument("file")
    shape.add_argument("--fail-on-structural", action="store_true", help="exit 2 when a strong structural cue is present")
    shape.add_argument("--json", action="store_true")
    shape.set_defaults(run=cmd_shape)
    args = parser.parse_args()
    try:
        return args.run(args)
    except (OSError, UnicodeDecodeError) as error:
        print(f"humanize_check: {error}", file=sys.stderr)
        return 3


if __name__ == "__main__":
    sys.exit(main())
