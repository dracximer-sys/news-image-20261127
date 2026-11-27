# The World Today — 27 November 2026

[![make.fun](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/dracximer-sys/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/dracximer-sys/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127)

**Entry for the make.fun bounty "Sum up 27 November's world news in one image"**
(slug: `news-image-20261127` — $100 total, 50 places, closes 29 Nov 2026 07:00 WIB).

One 1024×1024 newspaper front page, built by **@drac-ximer**:

- **42 stories** that happened on, or were first reported on, **Friday 27 November 2026** — the EU budget deadlock in Brussels, Russia's 113-drone attack on Kyiv, Israeli strikes on Gaza despite the ceasefire, New Zealand's hung parliament, and 38 more from every region.
- **THE DAY IN NUMBERS** — six figures from the day (113 Russian drones; 65/130 seats for New Zealand's ruling coalition; Brent crude near $96; 31 killed in the Cairo tanker fire; Eagles 39–38 over the Cowboys; the €1.58tn EU budget).
- **A world map with 11 numbered pins** and a pin key, from Brussels to Wellington. Cairo is not pinned — its pin would sit ~9 px from Gaza's; Dhaka takes that slot instead.
- **A DATE CHECK box** naming look-alike stories that were deliberately left out (the Bills vs Chiefs final score, still in progress and conflicting online; the "Mount Merapi erupts again" claim, only on a mirror site with text recycled from 2010; "300+ Russian soldiers killed in Mali" and "16 Gaza schoolchildren killed", both unverified) — and noting the stories dated as they happened, not as 27 Nov (Rams–Packers 25 Nov, Andy Taylor died 23 Nov, RSF Blue Nile strike 25 Nov).
- **Three real photos** from Wikimedia Commons in the top-story cards (see Photo sources below). No wire photos, no AI images.

## How it runs

```sh
python3 main.py
```

`main.py` is **Python 3, standard library only** — no network, no dependencies.
It writes the image to `$MAKEFUN_OUTPUT_DIR/entry.png` (falling back to
`/output/entry.png`, then to the script's own directory for local runs).
The front page is embedded as base64 in one line, so two runs produce
byte-identical output. A pure-stdlib fallback draws a minimal title page if
the embedded data ever failed to decode, so the program still exits 0.

## Build

The page was composed locally with Pillow (`render_27nov.py`, build-time only —
the graded program is stdlib-only) from research in `research/berita-27nov.md`,
verified against Reuters, AP, BBC, USA Today, Fox News, Mildgrim News, PiQ
Markets, The Munich Eye, APEX World News, AGI Hunt, KIMKJ, the Council on
Foreign Relations, Dabanga, VolcanoDiscovery, BMKG and Asahi.

## Photo sources (Wikimedia Commons)

All three top-story photos are real photographs from Wikimedia Commons,
downloaded at build time into `photos/` and centre-cropped into the cards.
They are location/context photographs, not wire photos of the day's events.

| Card | File | Licence |
|---|---|---|
| 1 — Brussels | [Brussels European Council (1983).jpg](https://commons.wikimedia.org/wiki/File:Brussels_European_Council_(1983).jpg) | CC BY 4.0 (Christian Lambiotte / EC Audiovisual Service) |
| 2 — Kyiv | [St. Volodymyr's Cathedral in Kiev.jpg](https://commons.wikimedia.org/wiki/File:St._Volodymyr%27s_Cathedral_in_Kiev.jpg) | CC BY-SA 4.0 (Petar Milošević) |
| 3 — Gaza City | [Damage in Gaza Strip during the October 2023 - 29.jpg](https://commons.wikimedia.org/wiki/File:Damage_in_Gaza_Strip_during_the_October_2023_-_29.jpg) | CC BY-SA 3.0 (see file page) |

## License

MIT — see [LICENSE](LICENSE).
