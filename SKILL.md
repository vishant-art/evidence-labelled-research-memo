---
name: evidence-labelled-research-memo
description: Write a research memo where every claim carries a label (Verified, Secondary or Inference) and a source, estimates are given only as ranges with a confidence label and the method, there is a "Gaps I could not close" section, and it ends in a ranked decision. Includes a checker script. Use for "research this before we decide", "write up the evidence", "what does the research say about X", "decision memo", or any research a team will act on.
---

# Evidence-labelled research memo

A memo format for research that feeds a decision. The reader can see, line by line, what was read in a source, what was only repeated by others, and what is the writer's own reasoning. It ends in a ranked call, so the research is used.

## When to use

- Before a pricing, offer, product or channel decision that will cost real money or time.
- When an AI agent or a junior researcher gathers evidence for someone else to act on.
- When the topic is full of blog claims that cite each other (growth benchmarks, conversion rates, "studies show").

Pair it with a research tool or skill for the gathering (web search, a deep-research skill, a second model to check findings). This skill is about how the result is written and checked. For buyer quotes, use the [`buyer-voice-mining`](https://github.com/vishant-art/buyer-voice-mining) skill and cite its counts here.

## Inputs you need

- The decision the memo serves, in one sentence.
- Your own numbers for the situation (current conversion, spend, churn), with their source.
- Who wrote the brief, and which ideas the brief already contained (see "Brief bias" below).

## The labels

| Label | Meaning | Use when |
|---|---|---|
| **Verified** | Read in the linked source during this session | You opened the study, report or page and saw the number |
| **Secondary** | Repeated in blogs or summaries; no primary data found | Everyone cites it and nobody links the original |
| **Inference** | The writer's own reasoning | Applying a finding to your case, or joining two facts |

For technical and engineering memos, an equivalent set works: **Repository fact** (seen in the code or data), **External evidence** (docs, standards, papers), **Engineering judgment** (reasoning). Pick one set per memo and state it at the top.

Why: without labels, a reader cannot tell a peer-reviewed field experiment from a vendor's blog post from the writer's hunch, and treats all three as equally solid. Labelling also forces the writer to notice how much of the memo is inference.

## Method

### 1. Write the question and your own numbers first

One line for the question. Then the numbers you already have, with where they came from. Everything later is judged against these.

### 2. Gather, and label as you go

For each piece of evidence, write one bullet or table row:
- the finding with its number,
- the source (authors, publication, year, link),
- the label,
- and, where it matters, the strength: sample size, whether it was replicated, whether it is peer reviewed, whether you read the paper or only a summary.

Rules:
- Prefer primary sources: the paper, the official report, the company's own post. A blog citing a blog is Secondary at best.
- When summaries disagree on a number (one says 15% to 34%, another 8% to 31%), do not pick one. Say they disagree and quote neither as exact.
- Note when a classic study was cited from memory or a standard reference rather than re-read in this session.
- Note controversies that affect trust (an author's other work questioned, a result that failed to replicate).

### 3. Estimates: a range, a confidence label and the method

Any number that is not read from a source is an estimate. Write it as:

"Example: paid conversion from 1% to 1.2-2%. Confidence: low. Method: our current rate plus the head-start effect from the loyalty-card study, scaled down by half because our goal is software use, not purchases."

Never give a single exact figure for an estimate. "Insufficient evidence" is a valid answer.

Why: an exact made-up number is read as a fact by the next person, and then quoted in a deck. A range with the method shown can be argued with and improved.

### 4. Write the gaps

A section titled **Gaps I could not close**: claims with no primary source, data that does not exist for your market, studies not re-read, sources that were blocked.

Why: gaps are where the decision is most likely to be wrong. Listing them tells the reader what to test, and tells the next researcher where to start.

### 5. Watch for brief bias

If the brief already contained an idea ("for example, could we offer a free month?"), research tends to find support for it and rank it first. Say so in the gaps section when it happens, and list the evidence against the idea as clearly as the evidence for it.

Why: in one real memo, the top-ranked offer was the founder's own example from the brief. The ranking was not independent. The fix was to state it, list the evidence for and against, and change the decision from "launch" to "build behind a switch and test on half of new users".

### 6. End with a ranked decision

Rank the options. For each: what to do, why (pointing to the labelled evidence above), the main risk, and how it will be measured. Also list what is **not** recommended and why.

Prefer decisions that can be tested cheaply (behind a switch, on part of the traffic, for a fixed period) when the evidence is mostly Secondary or Inference.

### 7. Check the memo

```
python3 scripts/memo_check.py memo.md
```

It flags:
- bullets or table rows with a number but no label, confidence label or link (the Gaps and Decision sections are exempt);
- estimate or forecast lines with no range or no confidence label;
- "studies show", "research says", "experts agree" with no link;
- a missing Gaps section or missing ranked decision.

Use `--labels "Repository fact,External evidence,Engineering judgment"` for the technical label set. Try it on `examples/sample_memo.md`.

The script checks the format. It cannot check that a Verified line matches its source. Re-open the source for every Verified number before sending.

### 8. Save the memo before you reply

Save the memo as a dated file in the team's knowledge base or research folder (`YYYY-MM-DD-topic.md`) before you summarise it in chat or email. Link the decision record to it.

Why: research that lives only in a chat thread is lost at the next session, and the same question gets researched again a month later.

## Common traps

- Labelling a figure Verified because it appears in a reputable blog that does not link its source.
- Turning a range into a point when writing the summary ("about 1.5%").
- A long evidence section and no decision.
- Burying "we could not find any data for our market" in the middle of a paragraph.
- Citing a benchmark from a different product type (enterprise software for a consumer app) without saying so.
- Quoting the most favourable of several conflicting numbers.

## Worked example

See `examples/sample_memo.md`. The app and its numbers are made up, the benchmark report is a placeholder, and the studies are shown for format only; re-check any source before you quote it. In short:

- Question: will a 30-day trial convert better than 7 days?
- Evidence: a pre-filled loyalty card lifted completion from 19% to 34% (Nunes and Drèze, 2006, Verified); a 2026 conversion report puts good no-card trial conversion at 4-6% (Verified); a field experiment found trial length mattered less than the renewal default (Verified from a summary); a "10-40% lift" for reverse trials has no primary source (Secondary).
- Estimate: 1.2-2% paid conversion, low confidence, method stated.
- Gaps: no data for low-priced apps in the target market; brief included the 30-day idea.
- Decision: build it behind a switch and test on half of new installs; ship a guided first action now; do not ask for a card upfront.

## What good output looks like

- The question and your own numbers at the top.
- Every factual line labelled, with a source.
- Estimates as ranges with confidence and method.
- A gaps section that names what is missing.
- A ranked decision with measures, and what is not recommended.
- The checker is clean, every Verified line was re-read, and the memo is saved before the summary is sent.
