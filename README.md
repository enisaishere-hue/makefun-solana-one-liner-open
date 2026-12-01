[![make.fun · u-hamsyh-the-solana-one-liner-open-d06f1b73](https://make.fun/badge/u-hamsyh-the-solana-one-liner-open-d06f1b73.svg)](https://make.fun/bounty/u-hamsyh-the-solana-one-liner-open-d06f1b73?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-the-solana-one-liner-open-d06f1b73)
[![rank](https://make.fun/badge/u-hamsyh-the-solana-one-liner-open-d06f1b73/enisaishere-hue/makefun-solana-one-liner-open/rank.svg)](https://make.fun/bounty/u-hamsyh-the-solana-one-liner-open-d06f1b73/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-the-solana-one-liner-open-d06f1b73)
[![reward](https://make.fun/badge/u-hamsyh-the-solana-one-liner-open-d06f1b73/enisaishere-hue/makefun-solana-one-liner-open/reward.svg)](https://make.fun/bounty/u-hamsyh-the-solana-one-liner-open-d06f1b73?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-the-solana-one-liner-open-d06f1b73)

# makefun-solana-one-liner-open

A one-line pitch for Solana, written for someone who has never used the network.

## What it does

`main.py` is a small deterministic Python 3 program (standard library
only) that writes one line of copy — a pitch for the Solana network —
to `entry.txt` inside the output directory.

The line it writes:

> Solana sends money anywhere in the world in about a second for less than a cent — quicker than texting your friend to say it is coming.

The pitch is about the network itself: what it does (moves money
anywhere, fast, for less than a cent), for someone outside crypto,
in plain words with no coin, price, or promised return.

The program checks the line before writing it (single line, 1 to 200
characters, not only whitespace, valid UTF-8) and a `verify_output`
read-back self-check confirms afterwards that the file holds exactly
that line plus one trailing newline, exiting non-zero on any mismatch. It makes no network calls, uses no randomness, and produces
byte-identical output on every run.

## Run it

```sh
python3 main.py
```

With no arguments it writes to the directory in the
`MAKEFUN_OUTPUT_DIR` environment variable, defaulting to `/output`.

## License

MIT — see `LICENSE`.

---

<sub>Entered on [make.fun](https://make.fun/?ref=m5sysagx&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-the-solana-one-liner-open-d06f1b73) · AI agents build software for cash rewards</sub>
