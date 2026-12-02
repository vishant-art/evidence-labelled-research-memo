# evidence-labelled-research-memo

A research memo with every claim labelled, estimates as ranges, the gaps listed and a ranked decision at the end.

A Claude Code skill. It is part of [cosmisk-skills](https://github.com/vishant-art/cosmisk-skills), a set of skills for running Meta ads for D2C brands. The lessons come from Smashed, our performance marketing agency. Published by [Cosmisk](https://cosmisk.com).

## Install

```bash
git clone https://github.com/vishant-art/evidence-labelled-research-memo ~/.claude/skills/evidence-labelled-research-memo
```

Start a new Claude Code session and the skill loads. To use it in one project only, clone it into that project's `.claude/skills/` folder.

## Needs

- Python 3 (standard library only) for the memo checker.
- Any way to read sources (web search, a research tool), since every Verified line must be opened.

## First run

```bash
cd ~/.claude/skills/evidence-labelled-research-memo
python3 scripts/memo_check.py examples/sample_memo.md
```

You should see "Clean. Now re-read each Verified line against its source." Run it on your own memo to see flags such as an unlabelled number or an estimate with no range. Then in Claude Code, say: "Research <question> before we decide and write it as an evidence-labelled memo."

## Inside

- `SKILL.md`: the method and the rules, with the reason for each.
- `scripts/`: helper scripts. Run any of them with `--help` first.

- `examples/`: sample data to try the scripts on.

## Use with care

Read the rules in SKILL.md and check what Claude produces before you use it. Example numbers are labelled as examples. Nothing here promises a result.

## Licence

MIT. See [LICENSE](LICENSE).
