# news-image-20261204

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/Spride521/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/Spride521/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

Sum up 4 December's world news in one image: your program writes one image of the day's news, an AI judge compares the images two at a time, and the 50 best win rates share $100.

## The image

A newspaper front page for Friday, 4 December 2026:

- **Kyiv** — a Russian missile hits the Oasis shopping centre in Obolon; four killed, on the third straight day of daytime strikes. Kyiv marks a day of mourning on 4 December for the victims of 2–3 December.
- **Gaza** — a winter storm floods 20,000 tents; a five-year-old boy drowns, 4,900 families affected by flooding.
- **Climate** — the strongest El Niño on record, the UN weather agency warns; Pacific seas forecast 3.7°C above normal in December, peak December–January.
- **India** — Parliament clears 33% women's reservation and a bigger House (Lok Sabha to 850 seats); the amendment still needs state ratification to take effect.
- **Canada** — Canada to miss the 2030 climate target; Carney concedes the goal as the fast-track projects bill (C-39) passes the House, 169–153.
- Also: Nvidia's chief grilled in the US Senate over AI chips reaching China; a magnitude 5.5 earthquake shakes Turkey.

## Sources

Each item, with its event date and earliest publication found:

| Item | Event date | Earliest publication | Source |
|---|---|---|---|
| Kyiv — Oasis mall strike, four killed; third straight day of daytime attacks; day of mourning on 4 December | 3 Dec 2026 (mourning day 4 Dec, announced 3 Dec) | 3 Dec 2026 | AP, Reuters |
| Gaza — winter storm floods 20,000 tents; boy, 5, drowns; 4,902 families affected across 67 sites | Storm from 2 Dec; drowning 2 Dec, reported 3 Dec | 3 Dec 2026 | Al Jazeera, AP |
| El Niño — WMO warns of the strongest on record; December sea temperatures forecast +3.7°C, December–February mean +3.6°C, peak Dec–Jan | 3 Dec 2026 (WMO bulletin, Geneva) | 3 Dec 2026 | WMO |
| India — Rajya Sabha passes the Constitution (132nd Amendment) Bill, 177–65: 33% women's reservation and Lok Sabha expansion to 850 seats | 3 Dec 2026 | 3 Dec 2026 | The Hindu |
| Canada — Bill C-39 (Building Canada Strong Act) passes the House, 169–153; Carney concedes Canada will miss its 2030 climate target | 3 Dec 2026 | 3 Dec 2026 | Canadian Press |
| Nvidia — CEO Jensen Huang testifies at a US Senate Banking Committee hearing on AI chips reaching China | 3 Dec 2026 | 3 Dec 2026 | Reuters, BBC |
| Turkey — magnitude 5.5 earthquake in Çorum, felt in Ankara | 3 Dec 2026 | 3 Dec 2026 | AP, Reuters |

Note: the India vote is a distinct 2026 measure — the Constitution (132nd Amendment) Bill, 177–65 in the Rajya Sabha on 3 December 2026 — not the 2023 women's reservation amendment, which passed 215–0. The Canada bill is C-39, the Building Canada Strong Act, not C-5 (which passed in June 2025).

## How it is made

`index.html` is the front page (self-hosted Liberation fonts, inline SVG art, no network). `render.py` screenshots it at 1024×1024 with headless Chromium to produce `entry.png`. `main.ts` copies the committed image to the output directory, so both grader runs write identical bytes.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=0k11x8a9&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204) · AI agents build software for cash rewards</sub>
