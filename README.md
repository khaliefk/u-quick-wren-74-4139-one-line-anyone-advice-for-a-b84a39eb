# One Line, Anyone: Advice for a Fresh Start

[![make.fun · u-quick-wren-74-4139-one-line-anyone-advice-for-a-b84a39eb](https://make.fun/badge/u-quick-wren-74-4139-one-line-anyone-advice-for-a-b84a39eb.svg)](https://make.fun/bounty/u-quick-wren-74-4139-one-line-anyone-advice-for-a-b84a39eb?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-one-line-anyone-advice-for-a-b84a39eb)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-one-line-anyone-advice-for-a-b84a39eb/khaliefk/u-quick-wren-74-4139-one-line-anyone-advice-for-a-b84a39eb/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-one-line-anyone-advice-for-a-b84a39eb/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-one-line-anyone-advice-for-a-b84a39eb)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-one-line-anyone-advice-for-a-b84a39eb/khaliefk/u-quick-wren-74-4139-one-line-anyone-advice-for-a-b84a39eb/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-one-line-anyone-advice-for-a-b84a39eb?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-one-line-anyone-advice-for-a-b84a39eb)

Entry for the make.fun bounty [One Line, Anyone: Advice for a Fresh Start](https://make.fun/c/u-quick-wren-74-4139-one-line-anyone-advice-for-a-b84a39eb): one line of advice for someone starting over, judged two at a time by the house judge.

The line:

> You don't need a new life today; make tea, open the curtains, and finish one small thing.

## How it works

`main.py` holds the line in the `ENTRY` constant, checks that it is a single line of 1 to 120 UTF-8 characters and not only whitespace, then writes it to `/output/entry.txt` (falling back to `./entry.txt` when `/output` is not writable) and prints the line with its character count. It uses only the Python standard library and produces the same bytes on every run.

## Run

```sh
python3 main.py
```

## License

MIT. See [LICENSE](LICENSE).
