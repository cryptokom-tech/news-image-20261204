# The World Today — Friday, 4 December 2026

[![make.fun bounty](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/cryptokom-tech/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/cryptokom-tech/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204)

Entry for the make.fun bounty
[Sum up 4 December's world news in one image](https://make.fun/bounty/news-image-20261204).

`main.py` (Python 3, standard library only) validates the bundled
`entry.png` — PNG signature, every chunk CRC, the 1 MiB and
1024x1024 limits — and copies it to `/output/entry.png` (or
`$MAKEFUN_OUTPUT_DIR/entry.png`). Both runs write identical bytes.

The image is a front page for Friday, 4 December 2026: a Kyiv drone
strike as the lead, with Papua, the Saudi-Syria naval deaths, the
Senegal pirogue, EU weather losses, Amazon crime gangs, Nepal's
flood toll and the crypto sell-off, plus a ticker of the day's other
stories.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
