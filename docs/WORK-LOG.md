# Work log: how the tree got here

Older notes, batch by batch, up to December 24, 2026. The current rules are in `AGENTS.md`. Where the two differ, `AGENTS.md` wins.

Start with `FAMILY-HISTORY-FOR-LLM.md` for what is known, what is open and where to look next. It is generated, so never edit it by hand.

## Rules
- **Don't censor or hide anything (Tim, December 23, 2026).** Show the whole record and say what it says: causes of death, suicides, jail, divorces, debts, children born outside marriage. Don't crop, soften or save a partial copy. If something hard turns up, put it in and tell Tim about it plainly. The one thing that still stays out is a Social Security number. If a record can't be shown for another reason, say so in the app.
- This is Tim's private copy. On December 22, 2026 he said to leave all information in, including records of living people. Before a copy goes to anyone else, take out: Peter's dates and Thomas's birthday (`k2` in `data/family.json`) and the two 1978 records. Never add Social Security numbers.
- Never commit an Ancestry GEDCOM export. It holds living people's birth dates and Social Security numbers. `build.py` stops if it sees a number shaped like one.
- Every claim needs a source and a level: 3 documented, 2 partly documented, 1 tree only. Same name is not same person: match two more details.
- Look at the image of a record before calling it documented. Link to obituaries, don't copy them.
- The page is a gift for relatives. Write plainly and warmly, and say what isn't proven.
- Don't publish or email anything without Tim's yes.

## How the app is built
`sh scripts/build.sh` rebuilds everything into `site/`. The app is `src/app.html`, `app.css`, `app.js` (views, person panel, record viewer, search), `tree.js` (the zoomable circle, canvas), `places.js` (the map, Leaflet).

## Data
`data/family.json`: `P` = [number, short name, full name, dates, note, side] and `KP` = Kelly's side (numbers start with k). Father is 2n, mother 2n+1.
`E` = {number: [level, source letters]}, `Q` = {source letter: [title, link]}, `FD` = exact dates, `REC` = records cited on Ancestry, `ST` = stories per person, `WK` = work [year, who, job], `CL` = Ancestry branches we don't accept.
Stories, open questions and the source list are still HTML in `src/old/page.html` (used as data, not shown).
`data/app.json` links each story to its pictures and map tour, and holds overrides and skips for documents.

## Add a record image
Save the image in `capture/records/` and add an entry to `records.json`: file, date, title, kind, text, people, source, url, licence, regions (label, note, x, y, w, h as fractions of the image), original, english, unsure. Crop each region and look at it before trusting it. Pictures of places go in `capture/period/`.

## The book
`src/book.md`. A chapter is `# Title | Chapter n · years`. `[[32|John]]` links a person, `[^x]` is a footnote, `!document-id|Region label|Caption` shows a record or just that part of it, `!map name|Caption` shows a drawing from `scripts/draw_maps.py`. The build prints anything it can't find. Every fact needs a footnote or a record beside it, and guesses must sound like guesses.

## Add a person
Add a row to `P`, a level to `E`, exact dates to `FD`, and events to `data/tree_facts.json` or `data/lives_extra.json` for the big map. New places go in `scripts/build_map.py`. Then rebuild and test.

## Add map detail
Add a line to `scripts/sheets.py`, open the address from `sheets.url(name)` in a 1520x784 browser window, save it as `geo/raw/<name>.jpg`, and run `python3 scripts/style.py <name>`.

## Checks
`python3 scripts/test.py` should show no errors, no broken images, no dead links and overflow 0 at both sizes. Look at the screenshots too.
`scripts/one-time/` is history. Don't run it.

## Tim's standing requests (December 22, 2026)
- Every source gets a name and an image saved in our own archive. A link may be kept, but never as the only way to see a source.
- Give the history around each ancestor: what was happening in that place at that time, and how it may have touched them (like Pastor Löhe for the Arnolds, or Berlin in 1848). Keep what we know about the person apart from what was going on around them.

## Source archive and history (built December 22, 2026)

- `capture/sources/sources.json`: one entry per source (`key` = Q key, or book:/footer:/stories:), with either `doc` (a document we hold), `file` (image in `capture/sources/`) or `card: true`. Cards are drawn by `scripts/source_cards.py` from our own `facts`. Never copy a modern copyrighted page.
- A new Q source, footnote or story source MUST get an entry here. `covers` ties an entry to footnotes and footer lines that have no link.
- `research/context-*.json`: history of the places and years. `text` is what happened, `touch` is our hedged guess about our people. Shown in the Life tab, under Stories > History, and in the export.
- Before sharing with anyone: also remove sources t (fan chart with living people), 3, π and ρ.

## Lee side (December 22, 2026)

- From Tim's Ancestry search (`research/kelly-lee-side-findings-2026-12-22.md`) and four scans we read ourselves. Added k12, k13, k24, k25, k51. 263 people.
- Corrections to his notes after reading the scans: Robert Sr. was born in November 1917, not 1918 (2 2/12 in January 1920); the 1950 page says New Salem, and the office code is for a private employer, not self-employed.
- Not on the tree because unproven: the September 25, 1958 Dade County Times court notice (site has a human check that failed), a tree's 2026 death date for Tommy, and rumours about Bob Jr. Street addresses of the family are only in the research file.
- Before sharing: k12's note mentions how he died, and k3/k6/k7 mention the divorce and Tommy's birth. Ask Tim first.
- Bob's second wife Rosa (Rosario) may be living: strip the 2000 court case (source Ф), the k6 sentence and the book's rosa footnote before sharing.
- Barbara's middle name Renate is confirmed by case 91-0612-CV (source Х). Divorce was in Guadalupe County, not Gonzales as the index says.

## Families (December 22, 2026)

- Tim asked for the book and stories separated by family: Arnold, Undeutsch, Annestrand, Lee, Hillman, Werstler. In `src/book.md` a line `% key | Title | subtitle` starts a part and `% end` closes it; chapter numbers are made by the build. Stories and History filter by family from the people linked to them (`famOf` in app.js).
- Map tours are the `T` list in `src/places.js`; stories point at them by index, so add new ones at the end and set the button order beside it. New sheets: r-georgia, r-texas, r-sweden, dade, polk, dalarna, gullspang.

## Batch 2 (December 22, 2026)

- Added k48 John Lee, k49 Celia, k50 John S. Countryman (266 people). k12's grave confirmed by the stone; k13 is Mallie, 1916-1997. b, k and o now have full copies.
- Yarbrough (k51) and Posey (k49) were later confirmed, see December 23. Lead: Robert C. Lee, October 1936, DeKalb County, Alabama marriage index (`research/leads/`), middle initial doesn't match.
- Tim filed a Social Security SS-5 request for Barbara (no. 57451) on December 22, 2026. It should name her birthplace and parents.
- Ancestry blocks automated browsers ("automated traffic is prohibited"). Don't try to get around it: give Tim a search list and he sends scans.

## Priority A batch (December 23, 2026)

- k51 is Mary Yarbrough (1879 license, proven). k49 is Celia Posey (1877 license, fits on date, county and first child; no ages on the page).
- Leads, not on the tree: Mallie (k13) = Mollie Lucille Powell, daughter of Edward G. Powell and Callie Slaton, from Ancestry member tree 22277190; Margaret Countryman, b. about 1837, as John's mother; George Yarbrough, b. about 1814 in South Carolina, as Mary's father.
- Ruled out: Enoch A. and Celia Lee, 1880 Cherokee County (married within the census year). Mary isn't with Henry and Jane Yarbrough in 1870, so Enoch probably isn't her brother.

## Priority B batch (December 23, 2026)

- Added k100 John F. Countryman and k101 Margaret Crow (268 people), from the 1870 census (household 59: Margaret, Lara, James M., John S., Robert L.) and James Madison Countryman's 1932 death certificate.
- Tim's notes for this batch misread the 1870 page, the 1880 page, the 1860 ages, John Lee's cause of death, Coley's cemetery and Mary Lou's burial date and cause. Always read the scan.
- "P.K." on Etta Hagler's certificate is "D.K.", don't know. The Mary Lee in John Walker's home in 1910 is his sister, so probably not Homer's.
- Leads, not on the tree: John T. and Susan Caroline Posey as Celia's parents (Find a Grave links only); the 1860 J. and M. Countryman household.

## Priority C batch (December 23, 2026)

- Added 386 Johann Adolph Förster (269 people). The 1810 Abtlöbnitz marriage names the groom's father as Karl Heinrich Undeutsch of Pausa, owner of the mill at Oberreichenau. That was missing from Tim's notes. Remaining gap: a record naming the Gottlob at Schkölen as the 1810 groom.
- 64 and 65 confirmed as a couple by the 1828 Neuendettelsau card. The Loesel and Arnold card (1812) is another Kunigunda and is the source of the tree's confusion.
- Hermann Undeutsch (1906) was a painter (Maler), not a locksmith.
- Grigg: no William Grigg registered in St Columb in the last quarter of 1841; Portsea and St Catharines are other men.
- Thumbnails now travel in packs (`site/cards/tN.js`); `data/thumb_packs.json` keeps each picture in the same pack. This frees about 160 of the 512 files.

## Next gets batch (December 23, 2026)

- Added k98 John T. Posey and k99 Susan Caroline Posey as probable parents of Celia (271 people). Her birth is now 1855.
- k100 + k101 marriage proven (1853). Andrew and Polly Countryman and Nancy Crow are leads, not on the tree. George Yarbrough is still a lead for k51.

## Consolidated batch (December 23, 2026)

- Added k26 Edward G. Powell, k27 Callie Guinn Slaton, k102 George Yarbrough, k103 Polly Jones, all probable (275 people). 192 is now proven by the 1819 baptism.
- Robert Lee Sr.'s full death certificate is in the app, both pages.
- Schkölen was Prussian from 1815, not part of Saxe-Weimar as the notes say.

## Uncensored pass (December 23, 2026)

- Causes of death added for everyone whose record gives one. Earlier research agents had left them out under a 'health rule', which no longer applies. William Kleinert's 1925 certificate is in full.
- Added relatives' certificates that had only been in `research/img`: August Kleinert, John Gerhauser, Mary Thompson, Bertha Kussro, Anna Leinberger.
- Circle and map colours: Annestrand (k) is blue, Lee (l) is teal.

- St Dennis, Cornwall, was in the St Austell registration district, not St Columb. William Grigg's likely birth entry: St Austell, June quarter 1841, vol. 9, p. 2 (index only, reported by Tim).

- Map: `journeys.json` entries can carry `l`, a label such as 'By 1852', for moves whose year isn't known. Places whose note says 'only the state' or 'only the county' open zoomed out. Tours 13 (Carolinas to Georgia) and 14 (Berlin to Texas) are Lee tours.

- Mallie (k13) was a Powell: proven by the Dade County Times, June 18, 1942. k26 and k27 are level 3. Slaton as Callie's maiden name is still probable. Full newspaper pages are in `research/newspapers/`.

- **Strong maybes (Tim, December 23, 2026):** put them in the tree like anyone else, with a full entry, and add their id to `MB` in `data/family.json`. They get a dashed border and a 'Probable' note. When a record proves the link, take the id out. Weak guesses still stay off.

- **Moves in the circle:** `MV` in `data/family.json` maps a person to [place they came from, words on the line]. The ring parts under that person, because they or their household made the move. Neighbours with the same words share one line. Keep it to big moves.
- A third value of 1 in `MV` hides the place name at the outer edge, for slices too narrow to hold it.

- George Leonhard (64) and Kunigunda (65) married July 1, 1827, not 1828. She was probably a widow Maurer, born Blümlein. John G.'s sisters in Frankenlust were probably her Maurer daughters.
- Louis Undeutsch was born at eleven at night ("eilf"). Don't change it to eight.

- Callie's parents (k54, k55) proven by the 1900 census. George Yarbrough's parents are k204 Henry and k205 Agnes (1850). 130 Matthias Blümlein is probable. The 1827 word after 'verwittibten' is 'Standes'.

- Swedish census index search, Dec 23: k36-k39, k42, k43, k86, k87 added. k16's parents are open: two Johans, both b. 1866 at Olshyttan. Do not pick one without a birth or household book.

- Circle (`src/tree.js`): `build()` lays out rings from `root` ('' = Tim and Kelly, '1', 'k1', or any person). Everyone in a ring gets the same width. A missing partner is a dashed "?" box, never a wider neighbour. Four lineage colours only.
- `family.json` `TR` holds what the circle can colour by: b birthplace (today's borders), w work, n children, o [place, of], c cause of death. Add these for new people. `STEP` holds stepparents, drawn in a thin band by the center. A new colour option is one line in `MODES`.


## Families

- Families: Arnold, Undeutsch, Annestrand, Lee, Hillman, Werstler. Show or hide: `Tree.hide(family, true)`, saved in the browser. It covers the circle, the list and the map.
- Elizabeth Hillman, the mother of Tim's children, is `h1`, and her ancestors count up from her in `data/family.json`'s `HP` list exactly as Kelly's do in `KP`: father `h2`, mother `h3`, and so on. Ids are `[a-z]?\d+` everywhere now, so never match only `k?\d+`.
- Kelly's stepparents, Linda Swanson Jones and Irdle Ray Inman, were added on December 23, 2026 and taken out again the same day at Tim's request. Don't add them back unless he asks.

## Grading every link (added December 23, 2026)

Tim asked for the tree to be judged by the Genealogical Proof Standard. The rules, in his words and ours:

1. Every find starts unproven.
2. Every link gets a grade: proven, probable, possible, unresolved or disproven. **The grade is for the link from a person to their child**, not for the person.
3. No fact without a source you can open and check.
4. Nothing is **proven** until Tim has read the proof and agreed.

- `GR` in `data/family.json` holds `{id: [grade, why, what would settle it]}`, grade 4 proven, 3 probable, 2 possible, 1 unresolved. `CK` holds the ids whose proof Tim has agreed to; the app also keeps his later ticks in `localStorage` under `tree-checked`.
- Grading rules: a record we've read that names both people and states the relationship, or two independent later records, is proven. A death certificate or obituary alone is probable, because the parents' names came from an informant years later. One household in a census is probable; one weak source alone is possible; nothing is unresolved. A transcript or index (the Cornwall OPC database, for instance) caps a link at probable until we see the register page.
- `scripts/../tmp/grade2.py` was the one-off that generated it. New links are graded by hand from now on: add the GR entry in the same write as the person.
- The circle shows the grade as the edge of each box: solid for proven, then dashes that get finer. "Color by: How well proved" shows it on its own. The person's panel opens with the grade and the reason.
- Don't call something proven in the app, the book or a reply to Tim unless `GR` says 4.
