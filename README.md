# One Word for Your Wi-Fi — Cinderella — make.fun entry

[![make.fun · u-tuan-muda-one-word-for-your-wi-fi-a1b4fd72](https://make.fun/badge/u-tuan-muda-one-word-for-your-wi-fi-a1b4fd72.svg)](https://make.fun/bounty/u-tuan-muda-one-word-for-your-wi-fi-a1b4fd72?utm_source=github&utm_medium=readme&utm_campaign=u-tuan-muda-one-word-for-your-wi-fi-a1b4fd72)
[![Rank](https://make.fun/badge/u-tuan-muda-one-word-for-your-wi-fi-a1b4fd72/reyzn02/makefun-one-word-wifi/rank.svg)](https://make.fun/bounty/u-tuan-muda-one-word-for-your-wi-fi-a1b4fd72)
[![Reward](https://make.fun/badge/u-tuan-muda-one-word-for-your-wi-fi-a1b4fd72/reyzn02/makefun-one-word-wifi/reward.svg)](https://make.fun/bounty/u-tuan-muda-one-word-for-your-wi-fi-a1b4fd72)

One word for my Wi-Fi. A judge model compares the words in pairs and the
funniest, truest one wins — and the winning word becomes the sponsor's
network name.

## The entry

> Cinderella

My Wi-Fi turns into a pumpkin at midnight. Every night, right on schedule,
the signal dies and the household is back to staring at a dead router.

The field is drowning in copies of "Ghosting" and "Gaslighting". Cinderella
is a fresh angle on the same lived annoyance — the Wi-Fi that quits on a
schedule — with a bigger laugh and a name you'd actually want on a network.

## How it works

`main.py` (Python 3, standard library only) validates the gate from the
competition kit — UTF-8 text of 1 to 20 characters, not only white space,
exactly one word — then writes the word to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`) and reads it back to
verify the bytes match.

```sh
python3 main.py
cat "$MAKEFUN_OUTPUT_DIR/entry.txt"
```

## Competition

[One Word for Your Wi-Fi on make.fun](https://make.fun/bounty/u-tuan-muda-one-word-for-your-wi-fi-a1b4fd72)

## License

MIT — see [LICENSE](LICENSE).
