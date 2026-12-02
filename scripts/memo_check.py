#!/usr/bin/env python3
"""Check a research memo: every factual line labelled, estimates as ranges, gaps and a ranked decision present.

Usage:
  python3 memo_check.py memo.md [--labels "Verified,Secondary,Inference"]

Rules checked:
  UNLABELLED     a bullet or table row with a number has no evidence label, confidence label
                 or link (Gaps and Decision sections are exempt)
  ESTIMATE       an estimate or forecast line has no range or no confidence label
  VAGUE_SOURCE   "studies show", "research says", "experts agree" with no link
  MISSING        no "Gaps" section, or no ranked decision / recommendation section
Exit code 1 if anything is flagged.
"""
import argparse
import re
import sys

NUM = re.compile(r"\d")
LINK = re.compile(r"https?://|\]\(|doi\s?10\.", re.I)
ESTIMATE_WORDS = re.compile(r"\b(?:estimate[ds]?|expect(?:ed)?|projected|forecast|we will reach|should reach|likely to (?:reach|get|be))\b", re.I)
RANGE = re.compile(r"\d[\d.,]*\s?%?\s?(?:-|–|to)\s?\d")
CONFIDENCE = re.compile(r"\b(?:low|medium|moderate|high)\s+confidence\b|\bconfidence:\s*(?:low|medium|moderate|high)\b", re.I)
DATE = re.compile(r"\b(?:19|20)\d\d-\d\d(?:-\d\d)?\b")
VAGUE = re.compile(r"\b(?:studies|research|experts|data)\s+(?:show|shows|say|says|suggest|suggests|agree|prove|proves)\b", re.I)


def main():
    ap = argparse.ArgumentParser(description=__doc__.strip().splitlines()[0])
    ap.add_argument("memo")
    ap.add_argument("--labels", default="Verified,Secondary,Inference",
                    help="comma-separated evidence labels your memo uses")
    a = ap.parse_args()
    labels = [l.strip() for l in a.labels.split(",") if l.strip()]
    label_rx = re.compile(r"\b(?:" + "|".join(re.escape(l) for l in labels) + r")\b", re.I)

    with open(a.memo, encoding="utf-8") as fh:
        lines = fh.read().splitlines()

    flags = []
    in_code = False
    in_labels_legend = False
    skip_label_section = False
    for n, line in enumerate(lines, 1):
        s = line.strip()
        if s.startswith("```"):
            in_code = not in_code
            continue
        if in_code or not s:
            continue
        if s.startswith("#"):
            in_labels_legend = bool(re.search(r"label|legend|how to read", s, re.I))
            skip_label_section = bool(re.search(r"gap|decision|ranked|recommend", s, re.I))
            continue
        if in_labels_legend:
            continue
        is_item = s.startswith(("-", "*", "|")) or re.match(r"^\d+\.\s", s)
        if s.startswith("|") and re.match(r"^\|[\s:|-]+\|?$", s):
            continue
        if (is_item and not skip_label_section and NUM.search(re.sub(r"^\d+\.\s", "", s))
                and not label_rx.search(s) and not LINK.search(s) and not CONFIDENCE.search(s)):
            flags.append((n, "UNLABELLED", "Add a label (" + "/".join(labels) + ") or a source link.", s))
        if ESTIMATE_WORDS.search(s) and NUM.search(s):
            if not RANGE.search(DATE.sub(" ", s)):
                flags.append((n, "ESTIMATE", "Give the estimate as a range.", s))
            if not CONFIDENCE.search(s):
                flags.append((n, "ESTIMATE", "Add a confidence label (low/medium/high) and the method.", s))
        if VAGUE.search(s) and not LINK.search(s):
            flags.append((n, "VAGUE_SOURCE", "Name and link the study, or label it Inference.", s))

    heads = [l.lower() for l in lines if l.lstrip().startswith("#")]
    if not any("gap" in h for h in heads):
        flags.append((0, "MISSING", 'Add a "Gaps I could not close" section.', ""))
    if not any(re.search(r"decision|ranked|recommend", h) for h in heads):
        flags.append((0, "MISSING", "Add a ranked decision or recommendation section.", ""))

    for n, tag, fix, s in flags:
        where = f"line {n}" if n else "memo"
        print(f"{where}: {tag}: {fix}")
        if s:
            print(f"    {s[:120]}")
    print(f"\n{len(flags)} flag(s)." if flags else "Clean. Now re-read each Verified line against its source.")
    return 1 if flags else 0


if __name__ == "__main__":
    sys.exit(main())
