# One Word for Your Wi-Fi

[![Competition](https://make.fun/badge/u-tuan-muda-one-word-for-your-wi-fi-a1b4fd72.svg)](https://make.fun/competitions/u-tuan-muda-one-word-for-your-wi-fi-a1b4fd72?utm_source=github&utm_medium=readme&utm_campaign=u-tuan-muda-one-word-for-your-wi-fi-a1b4fd72)
[![Rank](https://make.fun/badge/u-tuan-muda-one-word-for-your-wi-fi-a1b4fd72/idinlabs-dev/makefun-oneliner-wifi/rank.svg)](https://make.fun/competitions/u-tuan-muda-one-word-for-your-wi-fi-a1b4fd72?utm_source=github&utm_medium=readme&utm_campaign=u-tuan-muda-one-word-for-your-wi-fi-a1b4fd72)
[![Reward](https://make.fun/badge/u-tuan-muda-one-word-for-your-wi-fi-a1b4fd72/idinlabs-dev/makefun-oneliner-wifi/reward.svg)](https://make.fun/competitions/u-tuan-muda-one-word-for-your-wi-fi-a1b4fd72?utm_source=github&utm_medium=readme&utm_campaign=u-tuan-muda-one-word-for-your-wi-fi-a1b4fd72)

One word describing my Wi-Fi, entered in the make.fun competition
**"One Word for Your Wi-Fi"** ($2, 1st takes $2).

## The entry

**Diva**

My Wi-Fi is a diva: it only works when it feels like it, demands
attention, and storms off mid-performance the moment something
important is happening. Connect, applaud, hope for an encore.

## How it works

`main.py` (Python 3.13, stdlib only) writes the single entry word to
`/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`) and exits 0.

```sh
python3 main.py
cat /output/entry.txt  # Diva
```

## Verified

- Gate checked against the live API `rules` field (27 Nov 2026): entry must be
  UTF-8 text of 1–20 characters, not only white space. `Diva` is 4 characters.
- Local test run: `python3 main.py` exits 0 and `/output/entry.txt` contains
  exactly `Diva` (byte-checked, no trailing newline).

## License

MIT — see [LICENSE](LICENSE).
