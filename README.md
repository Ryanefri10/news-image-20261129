# Sunday 29 November 2026 — the world in one image

[![make.fun](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129) [![rank](https://make.fun/badge/news-image-20261129/Ryanefri10/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129) [![reward](https://make.fun/badge/news-image-20261129/Ryanefri10/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129)

An entry for [news-image-20261129](https://make.fun/bounty/news-image-20261129):
one picture that sums up the world's news of Sunday 29 November 2026.

## The front page

`entry.png` is a 1024×1024 PNG, 652,952 bytes, sha256
`27217f7fcdbe941074a133ffb8426e58c442de434219595ade0a872ddf8c0342`.

It is laid out as a newspaper front page. The masthead reads
**THE SUNDAY WORLD — SUNDAY, 29 NOVEMBER 2026**. The lead story sits
above four smaller stories in a 2×2 grid, with a strip of brief items
along the foot of the page.

## What the page covers

- **Lead — Taiwan votes nuclear back.** The opposition KMT wins 11 of
  the 22 mayoral and county races (DPP 10, one independent), and the
  nuclear referendum passes with 7,434,677 yes votes (62%) against
  4,557,768 no, ending the nuclear-free homeland policy. Figures from
  the Central Election Commission count, 29 Nov.
- **Spain votes today.** Snap general election: 38.7 million eligible
  voters, 350 Congress seats, conservatives favoured. Polls close
  20:00 CET.
- **Mines in the strait.** Two more tankers explode after striking
  mines near Khasab; Iran says it downed a drone over the Strait of
  Hormuz.
- **Wedding becomes a funeral.** Myanmar military jets kill 21 people,
  five of them children, at a wedding venue in Moe Bye; about 60 dead
  across three days of strikes on a wedding, a school and a market.
  (AFP/BBC, 28–29 Nov.)
- **Kunar toll rises.** The blast beside a school in Asadabad,
  Afghanistan, now kills 10 and wounds 110, most of them children.
- **Also today.** Two Italian technicians killed in a drone attack in
  Kuwait; funerals in Gaza City for the two MSF staff killed on
  Friday; Zelensky confirms the sea-drone sinking of the Russian
  corvette Merkury; a 5.0 quake shakes Los Angeles; Spain reach the
  Davis Cup final; the 100th Macy's Thanksgiving Day Parade steps off.

## Running it

`main.py` uses only the Python standard library. It reads the
pre-rendered `entry.png` from beside itself, checks the file against
its known sha256, walks the PNG chunks verifying every checksum
through IEND, confirms the header (1024×1024, 8-bit, palette or RGB)
and that the pixel data decompresses to a complete frame, then copies
the exact bytes to `$MAKEFUN_OUTPUT_DIR/entry.png`. Two runs produce
identical bytes.

MIT licensed — see `LICENSE`.
