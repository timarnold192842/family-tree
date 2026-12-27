# Plan: core family, family switches, title and burials

For an LLM coding agent. Asked for by Tim on December 26, 2026. **Built the same night** on the branch `core-family-burials`; see the diary for what was left out.
Read `AGENTS.md` first. Its rules hold, above all: don't publish or push, only Tim sets `CK`, and plain, warm, short words.

```yaml
how_to_work:
  - Use your own branch, made from the latest main. A research run is changing data/family.json, capture/ and src/book.md on run/2026-12-26-keystones, so keep edits to those files small.
  - Put new burial data in its own file, data/burials.json, so the two pieces of work don't collide.
  - Do the tasks in order. Build, test and commit after each one.
  - build: sh scripts/build.sh            # no NO PICTURE, no BOOK missing
  - test: .venv/bin/python scripts/test.py   # no FAIL, and errors [] twice
  - Add a test for every new behavior. Look at each changed view at 1440 and 390 pixels wide.
  - Don't merge into main. Tell Tim the branch name and show screenshots.

known_about_the_code:          # seen December 26, check before relying on it
  - src/tree.js: LN is the list of families. HF is the set of hidden ones, kept in localStorage under "tree-hidden". T.hid(f) asks, T.hidden lists.
  - src/tree.js: root '' is Tim and Kelly together. '1', 'k1' or any person id can be the center.
  - src/app.js: List and Lives already leave out hidden families. The picker is #fpick and the button is #fmb.
  - Families are arnold, undeutsch, annestrand, lee, hillman and werstler. Check the exact ids in LN.
  - The Places map was rebuilt the same day. src/places.js, src/basemap.js, src/atlas.css, scripts/build_map.py.
  - Map place codes are the GZ list in scripts/build_map.py.
  - scripts/test.py uses a 5 of 6 families count and opens an Elizabeth-side person (h22). Both will need changes.
```

## Task 1. The title

- Change the site title from "Arnold & Undeutsch" to **Arnold Family Trees**.
- Change it everywhere it names the whole site: page title, header button, export and docs. Leave it where it means only those two families.
- **Done when** a search for the old title finds only uses about the two families.

## Task 2. Real entries for the core family

```yaml
people:
  - {name: Tim Arnold, id: "1", note: "check whether a row exists. Don't invent dates"}
  - {name: Kelly Annestrand, id: "k1", note: "Tim's wife. Check whether a row exists. Don't invent dates"}
  - {name: Elizabeth Camber, born_as: Elizabeth Hillman, id: "h1", born: 1985-10-27, parents: [Bradley Hillman (h2), Valerie Werstler (h3)]}
  - {name: Simon Camber, born: 2013-10-21, parents: [Tim Arnold, Elizabeth Camber]}
  - {name: Ruth Camber, born: 2015-09-30, parents: [Tim Arnold, Elizabeth Camber]}
ids_for_children: Pick a new prefix. The 2n and 2n+1 numbering can't hold children, so don't force it.
source: "Told by Tim, December 26, 2026"
```

- Each is a proper person: selectable, searchable, in the List, with a card and links to parents, partner and children.
- They are living. Show only what is above. No research, no guesses, no records looked up.
- Kelly is not the mother of Simon and Ruth. Nothing on the page may suggest it.
- **The main page still opens on Tim and Kelly together,** with the Arnold and Annestrand sides around them. Replace the single "Tim & Kelly" label with two entries side by side, each of which opens its own card.
- Show Simon and Ruth near Tim in a quiet way that doesn't crowd the center. Suggestion: two small chips below the pair, and in Tim's card under Children.
- **Centering on Simon or Ruth** should draw Tim's ancestors on one side and Elizabeth's on the other. This is the natural home of the Hillman and Werstler trees. It should show them even while those families are off by default, without changing Tim's saved choice.
- Relationship words ("Tim's 7th great-grandmother") must stay right when the center changes.
- **Done when** all five open from search and from the tree, the back button works, and nobody appears twice.

## Task 3. Hillman and Werstler off by default

- First visit: Arnold, Undeutsch, Annestrand and Lee on; Hillman and Werstler off.
- The browser remembers an older choice, which would hide the new default. Use a new storage key once, then respect whatever the person picks.
- Opening an Elizabeth-side person by link or search still works and brings that family back, as it does now.
- **Done when** a clean browser profile opens with four families, and a changed choice survives a reload.

## Task 4. The family switches work in every view

One shared rule: something is shown if at least one person it is about belongs to a family that is on.

| View | What should follow the switches |
|---|---|
| Circle, Lives, List | Works today. Keep it |
| Records | Each record, by its people. General pictures with no people always stay |
| Stories | Each story, by its people in `ST` and `data/app.json` |
| Places, Journeys, Land | Markers, counts, place lists, journeys, the years chart |
| Book | Parts and chapters by family (`% key` in `src/book.md`), contents list and chapter numbers |
| Search | Show results from hidden families, marked as hidden. Opening one brings the family back |
| Burials | Same rule, from the start |

- Put the same Families button in every view, not only the tree.
- When something is left out, say so in one short line with a way to show it. Example: "2 families are hidden. Choose families."
- A shared chapter or story stays if any of its families is on.
- **Done when** a test turns one family off and checks that each view above changes, then turns it on and gets the same counts back.

## Task 5. Burial places on the map

- Make `data/burials.json`: `{person: {cemetery, place, lat, lon, precision, sure, source}}`.
  - `precision`: `cemetery`, `town` or `region`. `sure`: `proven`, `probable` or `possible`.
  - `source` is a key already in `Q`, or a record we hold.
- **We don't always know where someone is buried.** Some entries only mention a headstone. Leave those out and list them for Tim. Never place a pin on a guess.
- Find a Grave refused our automated visits. Don't fetch it. Use the cemetery names we already hold, and link to the memorial.
- Coordinates: OpenStreetMap or a public place-name file, within its rules. If the cemetery can't be found, use the town and say so on the card.
- Being buried is its own event with its own small marker. Don't mix it up with where a person lived or died.

**Starting list, from our own notes.** Check each against its source before using it.

| People | Cemetery | How sure |
|---|---|---|
| k6 | Fort Sam Houston National Cemetery, San Antonio, Texas | index |
| k12, k13, k24, k25 | Sulphur Springs, Alabama | gravestone and listings |
| k50, k51 | Live Oak, Aragon, Georgia | index and certificate |
| 44, 45 | Pine Ridge Cemetery, Bay County, Michigan | gravestone list |
| 27 | St. Stephen's, Hamilton, Ohio | very probably her |
| 177, 352, 353 | St Dennis churchyard, Cornwall | headstones and burial index |
| 716 | St Columb Major, Cornwall | probably him |
| 2821 | St Enoder, Cornwall | probably her |
| h4 | Tucson, Arizona | memorial. Which cemetery? |
| h5 | Beside h4 | planned. Not confirmed |
| h8, h9, h16, h17, h32, h33 | Neely (Washington) Cemetery, Greene County, Mississippi | list of stones. Check each name |
| h10 | Oakwood Cemetery, Waco, Texas | our notes |
| h13 | Roselawn Cemetery, Champaign, Illinois | memorial |
| h20, h21 | East Mount Cemetery, Greenville, Texas | memorials |
| h22 | Porto Alegre, Brazil | memorial. Which cemetery? |
| h42, h43 | Evergreen Cemetery, Devine, Texas | memorial |
| h168, h169 | College Mound Cemetery, Terrell, Texas | memorial |
| h171 | Fox Cemetery, Kaufman County, Texas | cemetery list |
| h36 | Tignall, Wilkes County, Georgia | memorial |
| h39 | Standard family cemetery, Floral Hill, Georgia | our notes |

**Mentions a stone, but no cemetery in the note:** 37, 90, k27, k48, k49, h146. Look in our records, then ask Tim.

## Task 6. A Burials view

- A new choice beside Places, Journeys and Land, so it shares the map: **Burials**.
- One marker per cemetery, with the number of our people there. Tapping it lists them, with dates, how sure we are, and links to the person and the memorial.
- Beside the map, a list grouped by country and then place. It should be useful for planning a visit: cemetery, town, a link to open it in a maps app.
- A quiet last group: "We don't know where," with a count and the names.
- Follows the family switches and the years slider.
- **Done when** every pin has a source, uncertain burials look different from sure ones, and it is easy to use on a phone.

## Before anything goes online

This puts living people's birth dates, two of them children's, into the data. That is Tim's choice for this private site. Add Simon, Ruth and Elizabeth by name to the living-people list in `docs/PUBLISHING.md`, so their entries and dates are removed from any public copy.

## Report back

Branch name, what changed, screenshots of the main page, Simon at the center, the Book with a family off, and Burials, at both sizes. Then anything left out, and questions for Tim.
