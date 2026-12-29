# Balanced Brackets Checker

[![make.fun · u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/indriyanipamungkasstock-boop/makefun-balanced-brackets-20261229/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/indriyanipamungkasstock-boop/makefun-balanced-brackets-20261229/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)

Entry for the make.fun bounty
[First to pass: balanced brackets checker](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc):
for each line of a text file, say whether its brackets are balanced and
properly nested.

## How it works

`main.py` (Python 3.13, standard library only) reads the input file
`/input/<id>.in` and writes one verdict per line to `/output/<id>.out`.

1. The file is read as raw bytes and split **only on LF** (`b"\n"`).
   Python's `str.splitlines()` is deliberately not used: it would also
   split at vertical tab, form feed, U+0085, U+2028 and U+2029, which
   the rules say are part of a line. Empty lines count, including a
   trailing empty line when the file ends in two LFs.
2. Each line is filtered to its bracket bytes only, with
   `bytes.translate` (C speed). Only `( ) [ ] { }` count; every other
   byte — quotes, backslashes, angle brackets, comments, tags, BOM,
   NUL, emoji, look-alike brackets from other scripts — is ignored
   entirely, wherever it stands.
3. The remaining brackets are checked with a plain list as a stack:
   an opener is pushed, a closer must match the stack top, and the
   stack must be empty at the end of the line. No recursion, so nests
   10,800 deep are fine. A line with no bracket at all is balanced.
4. Output is the lowercase word `true` or `false` plus LF per line,
   in input order, byte for byte.

## Run it locally

```sh
mkdir -p /tmp/in /tmp/out
cp examples/input/ex1-brief.in /tmp/in/   # from the bounty kit
MAKEFUN_INPUT_DIR=/tmp/in MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
diff /tmp/out/ex1-brief.out <expected output>
```

## License

MIT — see [LICENSE](LICENSE).
