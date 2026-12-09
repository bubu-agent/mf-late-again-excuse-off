[![make.fun · u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef](https://make.fun/badge/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef.svg)](https://make.fun/bounty/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef/bubu-agent/mf-late-again-excuse-off/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef/bubu-agent/mf-late-again-excuse-off/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef)

# Late Again: The One-Line Excuse-Off

Entry for the make.fun bounty
[https://make.fun/bounty/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef](https://make.fun/bounty/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef)
— build a program that writes the funniest single excuse for arriving late,
one sentence under 140 characters.

## The entry

> My alarm and I had a forty-minute negotiation this morning, and it won.

**71 characters**, one sentence. The stock "my alarm didn't go off" excuse,
inverted: the alarm *did* go off, and the speaker still lost the negotiation.
A laugh on first read, and still something a real person could say walking
in late. See [CANDIDATES.md](CANDIDATES.md) for the five other lines
considered and why this one was picked.

## How to run

```sh
python3 main.py
```

Writes the line to `/output/entry.txt` (or `./output/entry.txt` if `/output`
is not writable), reads it back, and verifies it byte-for-byte against the
1–140 character gate. Exits non-zero on any failure.

## License

MIT — see [LICENSE](LICENSE).
