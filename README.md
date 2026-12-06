# Today's News in One Image — Monday 7 December 2026

[![Bounty](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202)
[![Date](https://img.shields.io/badge/date-2026--12--07-green)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202)
[![Status](https://img.shields.io/badge/status-entry-orange)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202)

A program that writes ONE newspaper-style image summing up the world news of
Monday 7 December 2026 — a front page with a clear lead story, smaller stories
grouped to read in one glance, each with a short headline, a sentence or two of
sourced fact, and a small drawn scene.

## The page

- **Lead:** Thailand launches air strikes on Cambodia as border clashes reignite
  (Reuters · NZ Herald, 7 Dec 2026)
- **Gaza:** Netanyahu expects the Gaza truce's second phase "very shortly"
  (AFP, 7 Dec 2026)
- **Venezuela:** Rodríguez calls for calm after rocks thrown at Machado's convoy
  (AFP, 7 Dec 2026)
- **Brazil:** Lula has surgery; Bolsonaro back to house arrest (AFP, 7 Dec 2026)
- **Europe:** Le Pen meets Meloni in Rome (AFP, 7 Dec 2026)
- **Business:** Trump doubts the $72bn Netflix–Warner deal
  (NZ Herald · KOCHET, 7 Dec 2026)
- **Background (labelled):** Hamas military chief killed 6 Dec; Reko Diq mine
  attack toll 5 Dec (AP).

Every story was verified against a real outlet dated 7 December 2026 before
drawing; the source and date print under each story on the page.

## How it works

- `draw.py` renders `entry.png` (1024×1024, PIL, run locally to produce the
  shipped image). It is not imported by the entrypoint.
- `main.py` is the entrypoint. The grading sandbox is Python 3.13
  standard-library only, so `main.py` imports only the stdlib and copies the
  shipped `entry.png` to `/output/entry.png`.

## Run

```sh
python3 draw.py   # re-render entry.png (needs Pillow, local only)
python3 main.py   # writes /output/entry.png (stdlib only)
```
