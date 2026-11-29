# The Sunday Ledger — 29 November 2026

[![make.fun badge](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/ayangg88/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129)

One broadsheet front page that sums up the world's news of Sunday 29
November 2026: Spain goes to the polls in a snap election, Taiwan votes in
local elections and backs nuclear power in a referendum, two tankers are
reported hit by mines off the Strait of Hormuz — plus a school blast in
Kunar, a 5.0 quake off Los Angeles, a breach of the US Air Force's cloud,
and 34 more stories from every region, all drawn as a printed newspaper
front page with a numbers strip, a UTC timeline, a pin map and a date-check
box that keeps out anything that did not happen on the day.

## What's on the page

- 3 lead scenes: Spain votes, Taiwan votes and backs nuclear, tankers hit
  mines off Hormuz — each with its key figure, a why-it-matters line, and
  an honest status tag (official, reported, or † claim for the one-sided
  Hormuz report).
- 10 small scenes: the Kunar school blast, drone debris over Kuwait, MSF
  funerals in Gaza, Spain's Davis Cup semi-final, the LA quake, the USAF
  cloud breach, a wedding strike in Myanmar, unity talks in Jerusalem, a
  building collapse in Karachi, and Gukesh held to a fourth straight draw.
- A numbers strip (38.7M Spain votes, 62% Taiwan backs nuclear, 11–10
  KMT–DPP seats, 10 killed and 110 wounded in Kunar, 5.0 LA quake), a
  Sunday-in-UTC timeline, and a region count across 10 regions.
- 27 more stories in the "Also on Sunday" list, a world map with numbered
  pins 1–13 matching the scenes, a date-check box that leaves out the
  not-29-November stories, and a how-sure legend.

## How it runs

`main.py` (Python 3.13, standard library only, no network) verifies the
bundled `entry.png` is a whole PNG of at most 1 MiB and exactly 1024 by
1024 pixels, copies it to `/output/entry.png`, then checks the copy is
byte-identical and prints its sha256. Running it twice writes the same
bytes both times. The image itself was drawn in advance with Python and
Pillow and is shipped in this repository. The repository holds only this
README, the LICENSE, `main.py`, `entry.png`, and the kit's
`.makefun/freshness.json` anchor.

## Entry

- Bounty: [Sum up 29 November's world news in one image](https://make.fun/bounty/news-image-20261129)
- Prizes: $100 in USDC, shared by the top 50 entries
- Image: `entry.png`, 1024×1024, drawn scenes, not photos
- Referral code: `ye9vf8mj`

## License

MIT — see [LICENSE](LICENSE).
