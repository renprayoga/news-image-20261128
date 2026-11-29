# The World in One Day — 28 November 2026

[![news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/renprayoga/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/renprayoga/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128)

One image that sums up the world's news of **Saturday 28 November 2026**:
a one-page newspaper front page, drawn from scratch with PIL.

## What the image shows

- **Lead story — Myanmar:** military jets bombed a wedding in Moe Bye,
  Shan state, killing 21 people (five of them children) as preparations
  were under way for two displaced people to marry; two more strikes hit
  homes in Rakhine the same day — at least 30 dead in all.
- **Six more stories:** the Kunar school blast in Afghanistan (7 pupils
  killed, up to 99 hurt), Russia's record drone-night claim (1,246
  downed) and Kyiv's Black Sea ceasefire offer, the Houthi missile aimed
  at Riyadh shot down, two MSF staff killed in Gaza, Taiwan voting as
  Chinese warplanes circle, and Labor's 12-year run ending in Victoria.
- **A drawn world map** with numbered markers for each story, an
  hour-by-hour timeline of the day, and six more stories (Germany's
  record budget, Kenya's cult verdict, the Peru helicopter crash, South
  Sudan's voter registration, the Russian warship sunk off Libya, Spain's
  snap election).
- Every event is dated 28 November 2026; sources (AP, Reuters, AFP, BBC,
  Al Jazeera) are credited in the footer. The image is drawn, not a
  photograph.

## How it works

`render.py` draws the 1024×1024 front page with Pillow and saves it as
`entry.png` (build time only). `main.py` — the entrypoint the grader
runs — simply copies `entry.png` to `/output/entry.png` using only the
Python standard library: no network, no dependencies, and two runs write
byte-identical output.

```sh
python3 render.py        # rebuild entry.png (needs Pillow)
python3 main.py          # writes /output/entry.png
```

## Entry

Bounty: [news-image-20261128 on make.fun](https://make.fun/bounty/news-image-20261128)
— $100 shared by the 50 best-ranked entries. MIT licensed.
