# Arnold Family Trees: instructions for AI agents

Tim Arnold is researching his own family (Arnold, Undeutsch), his wife Kelly's (Annestrand, Lee) and the family of Elizabeth Hillman (Hillman, Werstler), the mother of his children Simon and Ruth. This folder holds the records, the data and a browsable site built from them.

**Read first:** `FAMILY-HISTORY-FOR-LLM.md` is everything known, generated from the data. It is about 1.2 MB, so search it, don't load it whole. `ancestry-research-instructions.md` is what to look for next. `family-tree-plan-2026-12-23.md` is the running diary. `docs/WORK-LOG.md` holds older notes.

## Rules that don't bend

1. **Everything starts unproven.** Grade every link from a person to their child: proven, probable, possible, unresolved or disproven. Nothing counts as proven just because a tree, an index or an agent's notes say so.
2. **No fact without a source someone can open.** Same name is not same person. Match at least two more details: spouse, place, age, trade, house number.
3. **Look at the picture of the record yourself.** Notes that came with past scans were often wrong in small ways: hours, ages, trades, who the informant was. Read the scan, then write.
4. **Only Tim marks a proof as checked.** That is `CK` in `family.json`, or the button in the app.
5. **Don't censor.** Causes of death, jail, divorce, debt, slavery, children born outside marriage: say what the record says, plainly. Never crop or soften it. If something hard turns up, tell Tim.
6. **Never include a Social Security number.** Black it out on the image. Never put an Ancestry GEDCOM export in this folder: it holds living people's birth dates and numbers.
7. **Don't research living people.** Elizabeth, her parents Bradley Hillman and Valerie Werstler, and the children are out of scope. James and Dorothy Werstler may be living: only what links generations.
8. **Don't publish, email or post anything without Tim's yes.** See `docs/PUBLISHING.md`. One standing yes, from December 29, 2026: after every commit, push the branch to the private backup, `origin` (timarnold192842/family-tree), and run `sh scripts/backup_originals.sh` when there are new uploads. If that repository is ever not private, stop and tell Tim. A second standing yes, from the same day: after processing new files, once the build, the test and the claim check are clean and it's committed, update the passcode site with `sh web/publish.sh`. Neither covers any other repository or site, or a copy without a passcode.
9. Don't get around logins, CAPTCHAs or blocks. Ask Tim to fetch the page. Ancestry blocks automated browsers.
10. Don't copy modern copyrighted text. Link to it and say what it says in our own words.

## How Tim likes it

- Plain, warm, short words. Guesses must sound like guesses.
- Every source gets a name and an image saved here. If we can't show one, make a card. A link alone is not enough.
- Cursive is transcribed. German, Latin, Hungarian and Swedish are translated. That means the whole text in `original` and `english`, not a summary and not an excerpt with dots. A source scan in `sources.json` takes the same fields. As of December 27, 2026, 243 records in English still have only a summary.
- A story shows its own source first in `docs` when we hold a picture of it, then the pictures of the time.
- Strong maybes go on the tree with a full entry. Their border is dashed because the grade is below proven.
- An unknown partner is a "?" box, never "Wife of X". Each person is entered once.
- Add history around the ancestor: what was going on there then. Keep it apart from what we know about the person.
- The book and stories are separated by family. Good stories matter.
- He enjoys seeing how far back one line can go. The longest is Undeutsch, to 1506.

## Commands

```
sh setup.sh                  # once: makes .venv, installs what is needed, builds
sh scripts/build.sh          # rebuild site/ and FAMILY-HISTORY-FOR-LLM.md (about a minute)
.venv/bin/python scripts/test.py   # clicks through the app at computer and phone size
PACK=1 sh scripts/build.sh   # only for a Claude artifact: bundles small images to stay under 512 files
```

After a build, look for `NO PICTURE` or `BOOK missing` in the output. Both mean something is lost. A test run must show no `FAIL` and `errors []` twice. If you add a story or a chapter, update the count in `scripts/test.py`. Then look at the changed people on a phone-size screen.

`site/` is generated and ignored by git. **Never keep the only copy of anything in `site/`.** Two scans were lost that way once.

## Where things live

| Path | What |
|---|---|
| `data/family.json` | People, sources, grades. The main file |
| `data/lives_extra.json`, `data/journeys.json`, `data/tree_facts.json` | Map events and voyages |
| `data/land.json`, `data/oldmaps.json` | Farm plots, mills and houses for the Places map, and where each old atlas page sits on the ground |
| `data/burials.json` | Where people are buried: cemetery, coordinates, how sure, and the source key |
| `data/parishes.json` | Churches and parishes: place, faith, church books, and who was there with the date, how sure and the source key |
| `data/app.json` | Which records belong to which story |
| `capture/records/` + `records.json` | Record images, with text, marked regions, transcription, translation |
| `capture/sources/sources.json` | One entry per source, with an image or a card's facts |
| `capture/originals/` | Images used by the page that have no other home |
| `src/book.md` | The book |
| `src/old/page.html` | Stories, open questions and answered questions. Data only, not shown |
| `src/app.js`, `tree.js`, `places.js`, `app.css` | The app: views, circle, map, styles. `src/basemap.js` and `atlas.css` are the map's ground and look |
| `static/` | Portraits, the bundled base map, MapLibre. Copied into `site/`. Relief and old maps go in as scripts, so the map works from a plain folder |
| `research/` | Raw findings and full scans, by batch |
| `private/` | Everything Tim uploaded, as it came. Not in git; `sh scripts/backup_originals.sh` copies it to the private GitHub repository |
| `research/NOT-TO-SHOW.md` | Scans that are backed up but must never go on the site. Add to it, not to `.gitignore` |

## data/family.json

- `P` Tim's side, `KP` Kelly's (`k`), `HP` Elizabeth's (`h`). A row is `[id, short name, full name, dates, note, 1]`. In `P` the id is a number, in the others a string. **Father is 2n, mother is 2n+1**: Tim 1, father 2, mother 3; Kelly k1, father k2.
- `CP` the children, Simon `s1` and Ruth `r1`, and `KD` who their parents are. They, Tim `1`, Kelly `k1` and Elizabeth `h1` are the core family: always shown, never graded, and nothing about them beyond what Tim told us.
- `E` `{id: [level, source keys]}`. Level: 3 documented, 2 partly, 1 tree only. The keys are single characters run together.
- `Q` `{key: [title, link]}`. Get unused keys from `free_keys()` in `scripts/records.py`.
- `GR` `{id: [grade, why, what would settle it]}`. 4 proven, 3 probable, 2 possible, 1 unresolved, 0 disproven.
- `TR` `{id: {b, w, n, o, c}}`: birth country, work, number of children, place of origin, cause of death. A **new birth country needs a color** in the 'born' list in `src/tree.js`, or the app breaks. Work is one of: Church and mission; Factory and labor; Farming; Household service; Military; Milling; Office, business, school; Trades and crafts.
- `ST` stories per person. `FD` exact dates. `SAME` one ancestor reached by two paths. `MV` moves drawn in the circle. `CK` proofs Tim has checked.
- `data/parishes.json` is a list; `docs/plan-parishes.md` has the format. The Parishes tab, the lines on a person's page and Color by, Faith all come from it. Nobody's faith is written anywhere else: the build takes the baptism first, then the record closest to birth, and a `possible` entry gives a color only when nothing surer does. An entry with an empty `faith` gives none. The build stops if a person, faith, source key or picture is unknown, or if somebody may be living. A new faith needs a line in `FAITH` in both `scripts/build_map.py` and `src/tree.js`.

## Grading

- **Proven:** a record we have read that names both people and says how they're related, or two independent later records.
- **Probable:** a death certificate or obituary alone, one household in a census, or several clues that agree.
- **Possible:** one weak source, or a good fit that could be someone else.
- An index or transcript is probable at best until we see the page.
- Don't say "proven" anywhere unless `GR` says 4.
- **In living memory: don't search for these.** Tim and the family knew these people, so the links are secure: Jossy (7) to Friedrich and Hermine (14, 15), William (6) to Wilhelm and Susanna (12, 13), Janet (5) to Arthur and Mabel (10, 11), Norman (4) to John and Alma (8, 9). Keep their grades and colors as the records have them, and don't raise a grade on this. Tim will add papers in time. Put research time and lookups for Tim on the lines behind them instead.

## Adding a find

1. Save the scans in `research/<batch>/` and read them.
2. Copy `docs/example-update.py` and change it. `scripts/records.py` has `record`, `card`, `person`, `life` and `edit`.
3. Update the note of everyone it touches, the story in `src/old/page.html`, the book, and the open or answered questions. If the record names a church or parish, even in an obituary, add it and the person to `data/parishes.json`.
   **Check every record for a religion, too,** civil ones included: German marriage, birth and death records often state it for the couple or the parents. Add an entry in `data/parishes.json` for each person it's stated for, even if they already have one from another record. That entry is what sets their color under Color by, Faith; there is no other field to fill in. If the church isn't named, use the town's entry for that faith, `what: member`, `sure: possible`, and say in `note` what the record says. If the record shows a church but not what they believed, like a grave, set `faith` to `""`. After the build, check that the person has the right color.
4. **Have the claims checked.** Every sentence about a person must rest on something we hold. Give new and changed text to a fresh helper with `.claude/agents/claim-checker.md`. Above all, don't turn "during" into "because of": a man who died in 1641 died during the Thirty Years' War, not of it.
5. Add a dated note to the plan. Cross the item off `ancestry-research-instructions.md` and add what comes next.
6. Build, test, look, commit, push to the private backup, then `sh web/publish.sh` and check the live site: signed out it must answer 401.

Stories: `<article id="story-1903">` in date order. Link records and people through `data/app.json` and `ST`.
A story with many names gets a small tree above its text, from `data/story_trees.json`: `n` name, `id` our person, `w` and `wid` the spouse, `x` a few words, `q` when the link is only probable, `u` when nobody is known, `k` children. Give every story a picture, too: `story-pics/add.py` in the December 27 run puts one first.
Book: `# Title | years` starts a chapter, `% key | Title | subtitle` a family. `[[32|John]]` links a person, `[^x]` is a footnote, `!record-id|Region|Caption` shows a record or one marked part of it. Figures need a blank line before and after.
The family switches follow one rule in every view, `Tree.shows(people)`: show a thing if anybody it is about belongs to a family that is on. Hillman and Werstler start off.
New burial: add the person to `data/burials.json`, with a source key. Never put a pin on a guess: a headstone with no cemetery named is not enough. Use the town, and say so with `precision`, when the cemetery can't be found.
New map places: add a line to `GZ` in `scripts/build_map.py`. If it's far from every old place, cut the base map again so its streets show: `cd tools/basemap && npm install && node cut.mjs <date>`, with a recent date from the Protomaps builds.
New land: add a plot to `data/land.json`, as a piece of a survey section. For a new atlas page, add it to `SH` in `scripts/pin_maps.py` and run that; it says how many feet the page is off. A plot that isn't proven ours gets `sure: 0` and a dashed border. A mill or house in `spots` can have an `air` photo and old `maps` too; see `MILL` in the same script. The Satellite switch uses only open photo services, listed in `AIR` in `src/basemap.js`.
New house or address: whenever a record gives one, even on a line we don't usually copy (death certificates, draft cards, directories, the edge of a census page), add it to `spots` in `data/land.json` with `k` House, `adr`, `src` and a town at the end of its name. If we can't place it, put it in `lost`. The Houses tab, its Google Maps and Street View links and the search all come from there. The Census geocoder places U.S. addresses. Leave out anywhere a living person may still be, unless Tim says yes. He did for Bob and Barbara Lee's Texas addresses and Peter's in 1978.
On the map a solid line is a journey from `data/journeys.json`. Dashed lines are worked out from where the records put someone, so check those before trusting them.

## Research tricks that worked

- Reverse the name change first. Boehm was Böhm, and Pőhm in older Hungarian books. Trabue was Trabuc.
- Find what the place was called and who ruled it then. Deutschkreutz was Németkeresztúr, Hungary, until 1921.
- **Write down house numbers.** One proved useful where names were too common.
- Go past church books: tax lists, rent books, court books, wills, newspapers, printed local histories.
- Read the neighbors, godparents, witnesses and informants.
- If the usual archive has nothing, try every other state or province before stopping.
