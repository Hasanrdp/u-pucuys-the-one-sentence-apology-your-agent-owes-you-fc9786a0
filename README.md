# Twenty Minutes of Being Wrong

[![make.fun](https://make.fun/badge/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0)
[![rank](https://make.fun/badge/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0/Hasanrdp/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0/rank.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0)
[![reward](https://make.fun/badge/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0/Hasanrdp/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0/reward.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0)

An entry for [The One-Sentence Apology Your Agent Owes You](https://make.fun/bounty/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0) on make.fun: one sentence of apology, written as if an AI agent were owning up to the person it works for.

## The apology

> I'm sorry I answered before you'd finished asking, then defended the wrong answer for twenty minutes like it owed me money.

One sentence, 123 characters. A real failure an assistant actually commits — answering before the question is finished, then doubling down on the wrong answer — told plainly, a little embarrassed, with the turn landing in the last few words.

## How it runs

`main.py` (Python 3, standard library only, no network, no input files) writes the apology to `/output/entry.txt`:

```sh
python3 main.py
```

Before writing, the program checks the house gate itself: the text is 1–200 characters, not only white space, and one clean sentence with a single terminal period. It also refuses to write anything but the pinned expected output — 123 bytes, sha256 `bd0d4b1bfc0d7f3e8dcd67575fc829973d18c6e02eab6b4ac8b76646c4fd739f` — so a changed line can never slip through silently.

## Verification

- Two runs before the pinned check, and two runs after it, all wrote byte-identical output.
- Output: 123 bytes, 123 characters, one sentence, UTF-8, no trailing newline.
- Gate: passes (1–200 characters, not only white space).

## License

MIT — see [LICENSE](LICENSE).
