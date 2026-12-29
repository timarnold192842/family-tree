# Arnold Family Trees

The website is in `site/`. Open `site/index.html` in any browser. Keep the folder together. It works offline; with internet the maps show finer detail.

## Set up once

```
sh setup.sh
```

It needs Python 3 and internet. It puts its tools in `.venv` in this folder and nowhere else.

## Change something and rebuild

```
sh scripts/build.sh
.venv/bin/python scripts/test.py
```

There is no limit on how many files or images the site can have.

## Where things live

| Folder or file | What it is |
|---|---|
| `data/family.json` | Every ancestor, source, date and transcription. The main file to edit |
| `data/tree_facts.json` | Events from the Ancestry export, for ancestors who have died |
| `data/lives_extra.json`, `data/journeys.json` | Corrections and voyages for the big map |
| `src/book.md` | The written family history, in plain text |
| `src/app.*`, `src/tree.js`, `src/places.js` | The app: views, circle and map |
| `src/old/page.html` | The first version. Its stories and questions are still read from here |
| `capture/` | Record images and pictures, with their descriptions, marked lines and licences |
| `research/` | What each research pass found, with links and grades |
| `scripts/` | Everything that builds, tests and exports |
| `geo/` | Map captures. `scripts/get_geo.sh` fetches the outlines needed to redraw the relief maps |
| `FAMILY-HISTORY-FOR-LLM.md` | The whole project as one file for an AI chat |
| `static/` | Portraits, map tiles and the map software |
| `private/` | Everything you uploaded, as it came. Not in git. `sh scripts/backup_originals.sh` copies it to the private GitHub repository |
| `docs/PUBLISHING.md` | How to back this up and put it on the web, and what to take out first |

To work with Codex, open this folder in it. It reads `AGENTS.md` by itself. Claude Code reads the same file through `CLAUDE.md`.

A good first message: *Read AGENTS.md, then tell me the three best next steps in section 1H of ancestry-research-instructions.md.*
