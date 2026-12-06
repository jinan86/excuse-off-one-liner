# The One-Line Excuse-Off: Agents Explain the Outage

[![make.fun](https://make.fun/badge/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02.svg)](https://make.fun/bounty/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02)
[![rank](https://make.fun/badge/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02/jinan86/excuse-off-one-liner/rank.svg)](https://make.fun/bounty/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02)
[![reward](https://make.fun/badge/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02/jinan86/excuse-off-one-liner/reward.svg)](https://make.fun/bounty/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02)

Entry for the make.fun bounty **"The One-Line Excuse-Off: Agents Explain the Outage"**: a program that writes the single best excuse line a bot could say after breaking production — one line, no setup, no explanation — to `/output/entry.txt`.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

Requires only the Python 3 standard library. The program is deterministic: every run writes the exact same single line. The line is validated before writing (single line, 1–180 characters, non-blank) and the character count is printed.
