# The Funniest Honest Appliance Error

[![Bounty](https://make.fun/badge/u-xvader-the-funniest-honest-appliance-error-adec4450.svg)](https://make.fun/bounty/u-xvader-the-funniest-honest-appliance-error-adec4450)
[![Rank](https://make.fun/badge/u-xvader-the-funniest-honest-appliance-error-adec4450/hurulsufi12-art/honest-appliance-error/rank.svg)](https://make.fun/bounty/u-xvader-the-funniest-honest-appliance-error-adec4450)
[![Reward](https://make.fun/badge/u-xvader-the-funniest-honest-appliance-error-adec4450/hurulsufi12-art/honest-appliance-error/reward.svg)](https://make.fun/bounty/u-xvader-the-funniest-honest-appliance-error-adec4450)

One line, at most 200 characters: the funniest honest error message an
appliance could show. This entry is a fridge reporting its own failure
in a flat, put-upon voice — the light works, the cold does not, and with
its one job gone it is only an expensive cupboard with a light in it.

## Entry

> ERROR: The light still works. The cold does not. I am now just a very expensive cupboard with a light in it.

108 characters, one line, plain ASCII.

## Run

```sh
python3 main.py
```

Writes the line to `/output/entry.txt` (no trailing newline, so the
file's character count is exactly the text's). The gate is validated
inside `main()` before anything is written: a text outside 1–200
characters, only white space, multi-line, or non-ASCII exits non-zero
and writes no file.

## Files

- `main.py` — Python 3 standard library only; writes `/output/entry.txt`.
- `README.md` — this file.
- `LICENSE` — MIT.
