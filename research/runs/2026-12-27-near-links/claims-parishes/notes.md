# Claims check: parishes, December 27, 2026

`findings.json` has 72 entries. 64 are single lines about people, with the line as it is now and only the fields to change. Six are about a parish entry. One changes the wording of 32 Swedish lines. One suggests a line to add. `action` says change, remove or add.

`data/parishes.json` already holds this file (only the date on the two Petersberg lines differs), so every fix is needed there too.

## Count
- **322 lines checked.** 258 can stand (32 of them need the wording fix). 64 need something, and four of those are right but the page says more.
- **73 proven lines.** I opened the picture behind every one (37 sources). 59 stand. One is wrong: Britta at Amnehärad. The page shows she was *not* counted in that parish.
- **The other 249 lines** rest on 68 sources. I opened 42 pictures. For 21 there is no picture, so I read the card and our notes. For five I read only our card or transcript: the 1910 Hedemora census page, the three Find a Grave entries and the tree screenshot.
- **86 lines rest on the Cornwall database.** I checked them against our research notes, not the database. Most of the dates are not on its source card (`C`). They are only in `research/`, so the card should carry them.
- **72 parishes.** Every faith fits the place and time, apart from "united" for Erfurt (Teltow: the line, not the church). No website was used.

## What keeps going wrong
1. **A birth given as a baptism.** Husby, Nysund, Neuendettelsau, Deutschkreutz 1904, Weisenheim, Herxheim, Montauban. The 23 Swedish census birthplaces do it too, but their notes say so and they are "possible", so I left them.
2. **Faith from a line that shows none.** The file's own rule was applied to some graves and town weddings and not to others. It should also cover Bornheim, Hamilton, Delaware, Norman Arnold, and the two family-book indexes from Galicia. After the fixes 124, 125, h24, h48, h49, h96, h97, h193 and h385 have no faith.
3. **Notes that use a fact from another source** than the key given: Trabue, Levilain, Dupuy, Willson, John Lee.

## Judgment calls for you
- **Swedish extracts (Husby 1924, Nysund 1934, Husby 1933).** They are the parish office's own handwritten yearly copies, not the books. I left them proven. By the strictest reading of "copy" they would be probable.
- **Schkölen, Abtlöbnitz, Pausa, Thierbach and Gramenz as Lutheran, Manakin as Reformed:** fair, and the reasons are given. For Manakin there is better support than the file uses: the pastors' certificate of 1687 for Anthony Trabue (`capture/records/1908-dupuy-book-trabue.jpg`).
- **Mount Carmel and Zion, Bay City:** the obituaries name the church but not the place. The entries say so.

## Not checked
Building dates and church histories in the parish notes (when a church was built, burned or restored) are not in anything we hold, apart from Christ Church, Delaware, and the Lutheran founding of Landestreu. The run's notes say the pins came from Wikipedia. Pins were not checked. Each such note should have a source, or go.

## The five captions in `finds.json`
All five are right by what we hold, and each picture shows the church named. "Garpenberg" and "Visnum" are written on those two pictures. The years, the directions and "before the church was restored" come from the heritage board's pages, which I could not open.

## Seen on the way
- **Florenberg:** the 1820 marriage entry names that parish for Margaretha Händler's banns. Our transcription skips it.
- **Fischer and Jahn, 1776:** the second witness is a Johann Adam Kraemer of Dietershan, the bride's village. Franz Wilhelm's mother is Jahn at his baptism and Krämer at both his weddings, so this may help explain it. It proves nothing yet.
- **Two burials we don't list:** Thomas Hawken (358), May 21, 1860, and Ann Morrish (359), July 1, 1822, both at St Columb Major, from `research/runs/2026-12-26-keystones/cornwall-breadth/notes.md`.
