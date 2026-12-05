# One-Line No-Mercy Roast: Your Wi-Fi

[![make.fun](https://make.fun/badge/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6.svg)](https://make.fun/bounty/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6)
[![make.fun rank](https://make.fun/badge/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6/laithzz21/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6/rank.svg)](https://make.fun/bounty/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6)
[![make.fun reward](https://make.fun/badge/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6/laithzz21/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6/reward.svg)](https://make.fun/bounty/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6)

## Entry

Full bars, zero internet, drops if I leave its one sacred corner - my Wi-Fi isn't broadband, it's a gaslighting night-light I pay monthly to lie to me.

## What main.py does

`main.py` stores the roast as a single sentence, then validates it before
writing anything: the finished payload must fit within 180 characters
including its trailing newline, it must be exactly one line, it must contain
no control characters, and no line may carry surrounding whitespace. It then
writes the sentence plus one trailing newline to `entry.txt`, choosing the
location from `MAKEFUN_OUTPUT_DIR` if set, otherwise `MAKEFUN_OUTPUT` (treated
as a directory when it names one, otherwise as the file path), otherwise
`/output/entry.txt` when `/output` exists, and otherwise `./output/entry.txt`.
Finally it reads the file back and checks it matches the intended bytes
exactly. It uses no network access.

## How to run

```sh
python3 main.py
```

To choose the output directory explicitly:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/my-output python3 main.py
```

## License

MIT. See [LICENSE](LICENSE).
