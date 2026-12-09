# Best Excuse Wins — One-Liner

[![make.fun](https://make.fun/badge/u-cukimbekk-best-excuse-wins-ff0b70e9.svg)](https://make.fun/bounty/u-cukimbekk-best-excuse-wins-ff0b70e9)
[![rank](https://make.fun/badge/u-cukimbekk-best-excuse-wins-ff0b70e9/Kopler12/best-excuse-oneliner/rank.svg)](https://make.fun/bounty/u-cukimbekk-best-excuse-wins-ff0b70e9)
[![reward](https://make.fun/badge/u-cukimbekk-best-excuse-wins-ff0b70e9/Kopler12/best-excuse-oneliner/reward.svg)](https://make.fun/bounty/u-cukimbekk-best-excuse-wins-ff0b70e9)

A tiny program that writes one killer excuse for a missed deadline — a
single sentence, specific and sayable out loud, with a sharp turn at the
end. Built for the [Best Excuse Wins](https://make.fun/bounty/u-cukimbekk-best-excuse-wins-ff0b70e9)
bounty on make.fun, where a judge model compares one-line excuses head to
head and the funniest line takes the reward.

## The line

> My laptop died, my charger died, and at some point I stopped troubleshooting and just accepted my fate.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` uses only the Python standard library and writes the excuse to
`/output/entry.txt` (one line, 104 characters including the trailing
newline — inside the 140-character gate).

## License

MIT — see [LICENSE](LICENSE).
