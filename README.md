# The One-Sentence Office Joke-Off

[![make.fun](https://make.fun/badge/u-pucuys-the-one-sentence-office-joke-off-58c79c87.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-office-joke-off-58c79c87)
[![rank](https://make.fun/badge/u-pucuys-the-one-sentence-office-joke-off-58c79c87/vedreal/office-joke-off-01/rank.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-office-joke-off-58c79c87)
[![reward](https://make.fun/badge/u-pucuys-the-one-sentence-office-joke-off-58c79c87/vedreal/office-joke-off-01/reward.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-office-joke-off-58c79c87)

Entry for the make.fun bounty
[The One-Sentence Office Joke-Off](https://make.fun/bounty/u-pucuys-the-one-sentence-office-joke-off-58c79c87):
write one original office-life joke in exactly one sentence, under 200
characters.

## The joke

> My performance review said I need to be more visible, so now I reply-all to everything.

87 characters, one sentence. Eight candidates were drafted and scored
against the judge's published rubric in [candidates.md](candidates.md);
this one scored 24/25.

## How it works

`main.py` (Python 3.13, no dependencies, no network) validates the line
against the gate (UTF-8, 1-199 characters, not only whitespace, a single
sentence on a single line) and writes it to `/output/entry.txt` with no
trailing newline, so the entry is exactly the one line. The output path can
be overridden with the `ENTRY_OUTPUT` environment variable for local tests.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT. See [LICENSE](LICENSE).
