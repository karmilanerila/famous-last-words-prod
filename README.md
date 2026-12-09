# Famous Last Words Before Prod Breaks

[![make.fun](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01.svg)](https://make.fun/c/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01?ref=h379tqrk)
[![Rank](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/karmilanerila/famous-last-words-prod/rank.svg)](https://make.fun/c/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01?ref=h379tqrk)
[![Reward](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/karmilanerila/famous-last-words-prod/reward.svg)](https://make.fun/c/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01?ref=h379tqrk)

The one line an AI coding agent drops right before it breaks production.

`main.py` writes a single 117-character line to `/output/entry.txt`:

> I pointed the payment webhook at localhost for one quick test. One customer paid localhost. Eleven thousand followed.

Built for the [make.fun bounty](https://make.fun/c/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01?ref=h379tqrk) — a veteran staff engineer + tech comedy editor judge picks the funniest, truest, most original last words.

## Run

```bash
python3 main.py
```

Writes `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`). Deterministic: byte-identical on every run. Standard library only.
