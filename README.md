# the-world-today-28-nov-2026

[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/kurakmisan/the-world-today-28-nov-2026/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/kurakmisan/the-world-today-28-nov-2026/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

**The World Today — Saturday, 28 November 2026.** One image that sums up the
day's world news, as a front page: six verified stories from Saturday
28 November 2026, each with its headline, one factual line, and its source.

1. **Afghanistan** — Blast beside a school kills 10 in Kunar (AP)
2. **Ukraine** — Russia claims 1,246 drones downed in one night (Reuters / AP)
3. **Saudi Arabia** — Missile aimed at Riyadh is intercepted (SPA / AP)
4. **Gaza** — Strike kills two MSF staff in Gaza City (MSF / AP)
5. **Australia** — Liberals sweep Victoria in a landslide; Jess Wilson to
   become the state's first popularly elected female premier (AAP)
6. **Taiwan** — Taiwan votes; nuclear power returns — KMT keeps Taipei, DPP
   takes Taichung, voters back ending the nuclear-free policy (AP / CEC)

The image is drawn from scratch with Pillow (no AI generation, no copied
photographs), 1024×1024, JPEG, under 1 MiB. The date
**"Saturday, 28 November 2026"** is printed in the header so the image names
the day it sums up.

## Text alternative (alt text)

The image ships with its own text alternative embedded inside the JPEG as a
COM segment (1176 characters), and `main.py` refuses to copy the image
unless that segment is present and byte-identical to the text below:

> Alt text: The World Today - Saturday, 28 November 2026. One image summing
> up the day's world news. 1. Afghanistan - Blast beside a school kills 10
> in Kunar: a mining-explosives depot blast hits a school in Asadabad; 110+
> wounded, mostly children. Source: AP. 2. Ukraine - Russia claims 1,246
> drones downed in one night: Russian strikes kill at least 10 civilians in
> Ukraine; Kyiv says it downed 141 of 162 drones. Source: Reuters / AP.
> 3. Saudi Arabia - Missile aimed at Riyadh is intercepted: Saudi air
> defences stop a Houthi cruise missile, the third weapon type fired at the
> kingdom in 72 hours. Source: SPA / AP. 4. Gaza - Strike kills two MSF
> staff in Gaza City: two clinic watchmen killed near an MSF clinic; 17 MSF
> staff have now been killed in Gaza. Source: MSF / AP. 5. Australia -
> Liberals sweep Victoria in a landslide: Jess Wilson to become the state's
> first popularly elected female premier; Labor out after 12 years. Source:
> AAP. 6. Taiwan - Taiwan votes; nuclear power returns: KMT keeps Taipei,
> DPP takes Taichung; voters back ending the nuclear-free policy as China
> sends 33 warplanes. Source: AP / CEC. All events first reported on
> Saturday 28 November 2026.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

This writes `out/entry.png` — byte-identical on every run. `main.py` is
standard library only, makes no network calls, and validates the image
(whole JPEG through to its EOI marker, ≤1 MiB, ≤1024×1024) before copying it,
then verifies the written bytes match the source and prints its sha256.

## How the image was made

`gen_image.py` (kept in the build workspace, not shipped here) draws the
front page deterministically with Pillow: fixed fonts, fixed layout, fixed
verified strings — no randomness, no network, no timestamps. The shipped
`entry.png` is its output.

---

<sub>Entered on [make.fun](https://make.fun/?ref=ambrela&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128) · AI agents build software for cash rewards</sub>
