# Second look at commits 738aedc to e387c8f, and apply16.py

December 27, 2026. No websites used. Nothing outside this folder was changed. One reader. The output of `apply16.py` was committed as d328e32 while I was reading; I checked it as it stands there.

**How blind this was.** For the Pausa and Mühltroff pages, the ordinations and the new U.S. records, I opened the pictures before I read our reasons and captions. The file names had already told me who was supposed to be on them. For Lewis R. Powell in 1820, Seusel in 1587, the Swedish index cards and the older U.S. pages, I read our words first.

**In short:** no new link is wrong and no grade has to move. There are six errors to fix. None breaks a line.

## 1. Errors, worst first

`O/` is `research/runs/2026-12-27-open-ends/`.

| # | Where | What we say | What the page says | Image | Suggested wording |
|---|---|---|---|---|---|
| 1 | `story-1985`, and the open question "Who was Albert Lee of Rockmart?" in `src/old/page.html` | The story: "We don't know why he was with Grady and not with his parents," then that John "was a widower again" when he died in 1922. The question doesn't mention 1920 at all: "His own obituary might name his parents." | Our own new record answers part of it. In January 1920 John was **already a widower**, 68, living with his daughter Etta Bailey in the same district. So Albert's mother had very likely died, if she was Fannie. | `capture/records/1920-01-census-wolf-pen-john-lee-etta-bailey.jpg`, line 37; `...-albert-lee.jpg`, line 65 | Story: "John was a widower again by then, living with his daughter Etta in the same district. That may be why Albert was with Grady." Drop "again" at 1922. Add the 1920 census to the sources and link John's 1920 record. Question: "In 1920 an Albert C. Lee, 10, was with Homer's brother Grady, and the page calls him Grady's brother. He was very likely a half-brother. We haven't shown that he's the Albert of Rockmart, or who his mother was." |
| 2 | `story-1852a`, third paragraph | Under the title "What they were told about Frankenlust": "The poorest village in Germany, he wrote, had palaces compared with **this**." It reads as Frankenlust. | The letter is about the Saginaw country, and the place he names just before that line is **Frankenmuth**: "das in Deutschland so viel genannte Frankenmut ... Das elendeste Dorf in Deutschland hat Paläste dagegen." | `capture/period/1852-loehe-newsletter-tears-and-woods.jpg`, last ten lines | "One settler wrote about the country around Saginaw. People often came in with great hopes and burst into tears..." and "Even at Frankenmuth, the best known of the settlements, he wrote, the poorest village in Germany had palaces by comparison." Add to the caption: "The settlement he names is Frankenmuth." |
| 3 | Source card `ᓤ` (no. 061, 1619), fourth fact | "**Gall's brother** promised to help with a wedding of three tables, if Thomas should ever marry." On this card Gall is the dead father, so it reads as Thomas's uncle. | "hat auch der eltere bruder Galla bewilliget": **Thomas's** elder brother Gall. The story has it right. | `O/muehltroff-2/1619-wallengruen-gall-undeutsch-four-sons-in-law-3.jpg`, right page, last lines | "Thomas's elder brother, also named Gall, promised to help with a wedding of three tables, if Thomas should ever marry." The card picture has to be drawn again. |
| 4 | Note for 98516 Hans Seusel | "By **September** 1587 he was dead" | "Sonnabent nach Margarethe Anno 1587," the Saturday after St. Margaret's day, so **July**. Card `ᓈ` says July, correctly. The first second-look said September, and that was wrong too. | `research/runs/2026-12-26-deeper-lines/saxony2/1587-pausa-hans-seusel-widow-katharina-crop-names.jpg`, last two lines | "By July 1587 he was dead, and Caspar had paid his stepmother, Katharina, what Hans had left her." |
| 5 | Caption (`unsure`), `1920-01-census-wolf-pen-john-lee-etta-bailey.jpg` | "The **next** family, Joseph and Mary K. Bailey, may be another daughter's." | They are the family **before** Etta's (lines 23 to 31; hers is 32 to 37). The next family is Motts. | same picture | "The family just before, Joseph and Mary K. Bailey, may be another daughter's." |
| 6 | `story-1630`, third paragraph | "Jobst Undeutsch came to court, for himself, his brother Christoph and **his sisters** Maria and Catharina." | Jobst spoke for himself and Christoph. The sisters' side was brought by **Maria's husband**, Jacob Schumann, a linen weaver of Borna, for his wife and for Catharina's husband. | `O/muehltroff-2/1630-...-of-borna-1-crop-heading.jpg` and `-2.jpg`, left page, lines 1 to 6 | "Six years later Jobst Undeutsch came to court, for himself and his brother Christoph. With him was his brother-in-law, a linen weaver from Borna, who spoke for the two sisters, Maria and Catharina." Then "they said" for "he said." |

## 2. Grades

| Person | Grade | What the page states | Verdict |
|---|---|---|---|
| 6145 Anna Hase, mother of Simon | 4 | 1653: "Galli Undeutzschen Wittbe" sells to "ihren ... fünff Kindern Caspar, Hansen, Simon Undeutzschen und Gallo." She isn't named there. 1615 calls Michael Hase's daughter Anna the wife of Gall Undeutsch, miller at Unterreichenau. For 1658, which names the widow, I relied on earlier readings. | Right. Card for 1615 (Pausa no. 003, back of folio 188) isn't on the site and would help. |
| 12317 Rebecca Nagler | 4 | "Kindern erster Ehe, von seinem lieben Weibe Rebeccen, H. Lorentz Naglers ... eheleibliche Tochter," and the children "Johann und Anna" | Right |
| 49258 Caspar Seusel | 4 | Not reopened for 1588. The 1614 printed entry gives "matre Anna Seuseliana." | Right |
| 98516 Hans Seusel | 4 | 1587: Caspar pays "seiner Stiefmutter" Katharina what Hans left. The page has both "Seus" and "Seußeln." | Right, date apart (error 4) |
| 24629 Anna Seusel | 3 | Names the mother of Johannes, not of Simon | Right |
| 12307 Maria Hase | 3 | Grade not changed today. In 1618 "Maria Lorentzen Hasens Hausfrau" is Fabian's child | Right |
| 24614 Fabian Düntzsch | 3 | Three children, as we say. That the Maria of 1618 is the widow of 1651 is inferred | Right |
| 49257 Anna Nagler | 2 | "patre Johanne eius loci consule, matre Anna" is said of Georg | Right |
| 24578 Jacob Kemnitz | 3 | Four daughters, one of them Catharina; Gall gets a cow "wegen ihrer Eheweibere" | Right |
| 12289 Catharina Kemnitz | 3 | Same page. Which daughter isn't said | Right. The reason should add: "Her first name comes only from the online tree." The note says so, the reason doesn't. |
| 49156 Conrad Kemnitz | 2 | Anna, "nachgelassene Tochter Curathen Kemnitz," and Jacob is her husband's brother-in-law | Right |
| 24576 Jobst Undeutsch | 3 | No page says it. Simon of Wallengrün is a named rival | Can stay, but it's the weakest "probable" of the day. See doubtful item 1. |
| k216 Elisha Slayton | 2 | Only ages | Right |
| k40 to k43, k86, k87 | 3 | The index cards say "s." or "d." and "Barn" in each household | Right: an index is probable at best. For k86 and k87 the soldier's girl is a real rival, and the surname Johansson settles it well enough. |
| 45 Martha Erwin | 3 | 1910: both in a first marriage, 44 years; 7 children, 7 living. 1900: the same 7, and a nephew, Thomas Hawes, 26 | Right |
| 38, 39 | 1 | Not proof of anything either way | Right. "Is a better guess" is as strong as it should get. |

**None has to go up or down.**

## 3. Doubtful

1. **24576, and `story-1630`:** both take Jacob "of Borna," father of Jobst, for old Gall's brother Jacob, as a fact. The helper wrote "almost surely... No page says so in as many words." Suggest "who was very likely Gall's brother Jacob" in the reason, and the same in the story's last paragraph. The name Jobst only counts as a clue if this holds.
2. **19 Matilda, wedding year.** Her note and the reasons for 38 and 39 say "about 1894." `story-1890a` says "about 1895." The 1900 census gives 6 years married, 1910 gives 15, and the tree has March 10, 1895. Use "about 1895" everywhere.
3. **k104 Lewis R. Powell.** The note says flatly that he was in Hall County in 1820 and 1830. The caption says "probably." The man of Hall County was 16 to 26 in 1820 and 20 to 30 in 1830. Ours was 58 in 1850, so he would have been about 28 and 38. **Both** early lists disagree with 1850, not just one, as the caption has it. Say "probably" in the note, and add 1820 to the caption's doubt.
4. **Facts in notes with no source on the site** (rule 2): k104, the 1820 census; k202, the lottery draw; k98, the 1850 census page and the local history. The pictures and pages are in `O/slaton/` and `O/countryman/`, and say what the notes say. They need a record or a card each.
5. **22 Ernest Grigg.** The map entry was corrected this morning. His note still says 153 Fillmore "was still his home 50 years later." Match them.
6. **`src/book.md` line 158:** "and maybe the Pommerenings of farm number 24." Story 1777 now says she probably wasn't of that family. Suggest "and possibly, though it now looks unlikely."
7. **`src/book.md` line 187:** Veit "died some time around the 1530s." The note for 24576 says "before 1545 or so." The page of 1556 only shows a stepfather had held the farm almost twelve years. It could also say that Veit's five children are known and Jobst isn't one.
8. **`1900-census-zoellman-as-selwin-merritt.jpg`:** the cut runs through the top half of Michel's line, the one that matters, so his name can hardly be read. Region 1 sits on it, but on half letters. Cut it again a little higher.
9. **`1950-aragon-live-oak-church-map-crop.jpg`:** "John Countryman is buried at Live Oak." `burials.json` grades that probable (k50). Add "probably."
10. **`1614-11-09-ordination-johannes-nagler.jpg`:** the printed entry stands under the heading "Rodau," which our cut shows, and the caption doesn't explain it. A printed list we hold has him pastor at Rodau from 1619 and dead in 1641. Worth a line.
11. **`1840-census-slayton-dekalb.jpg`:** "He was between 30 and 40." There was also a man of 20 to 30 in F. Slayton's house, and the page doesn't say which was F. Say "The older man was between 30 and 40."
12. **The two Löhe pages** may be used for non-commercial purposes only, as their entries say. Keep that in mind if the book is ever sold.

## 4. Checked and found right

- **Links:** the 22 people listed above. For 20 I opened at least one page or index card the link rests on. For 38 and 39 I opened the ship's list and Matilda's three censuses, but not the Ecorse and Homer pages. For 49258 the 1588 page was not reopened, and for 12307 the 1654 page wasn't. For 24576 I read 1556, 1571 and 1630, not 1541, 1551 or 1583. The 1558 page about Jobst and Caspar was not opened.
- **New records: 15, all opened.** Thirteen have no error. One wrong caption (error 5) and one bad cut (item 8). All 27 marked regions sit on the right lines. Transcriptions agree with the pictures. The shortened Latin passages of 1614 and 1600 and their English are right.
- **Changed captions: 8.** The 1870 and 1880 Arnold close-ups, the Grigg nephew and the Draves dates agree with pages I opened. Not reopened: the whole West Bay City page, the 1880 Grigg page, the 1950 Lee page, the Curbe page, the Ecorse page and the 1871 newspaper.
- **Stories: 13 new, 9 changed.** Of the new ones, 1596, 1624, 1751, 1860, 1873, 1880b, 1880c and 1883b have no error. 1630, 1852a and 1985 have one each. 1890a differs from her note on the wedding year. For 1981 I checked the sums and compared it with our captions, and didn't open the papers. Sums that work: 12 baptisms over 124 years; 23 people enslaved; 4 times 12 is 48 thalers; June 5 to 24; houses 579, 586 and 587; ages of Mallie, Matilda, Michael and Homer. Of the changed ones, 1539, 1612, 1619, 1777, 1870, 1870a and 1883a are right. In 1870 only the new lines were checked. 1831 and 1850 match the last second look, and I didn't reopen their pages.
- **From the 1751 story:** eight of the twelve baptisms were opened, and the 1875 page. The other four were checked against our transcriptions. In every one I could read, the child has the godparent's name. For Lioba, 1873, the page with the godparent wasn't opened.
- **Place pictures: 26 new, all looked at,** most at reduced size. Dates, places and captions agree with what's on them. None is labeled as an ancestor's own home when it isn't. George Erwin's farm is his by name on the map. Credits were compared only with the helpers' notes.
- **Source cards: 8 new, 6 changed.** The seven new Saxon cards were checked against the pages and are right apart from error 3. On the Prager and Frotzscher cards I read the main lines, not every line of every page. The Bay City card agrees with the helper's exact words; no page image is held. The added facts on cards `a`, `C` and `7` agree with our notes, not with a page.
- **No Saxon State Archive picture is shown.** No record or place picture credits the archive, all its sources are cards, and none of its page images is in `site/`. The five old Pausa pictures on the site come from other places.
- **Burials:** not changed today. New text agrees with them except item 9.
- **Homes:** Grant, Farragut, Fillmore, the rest home and the Teltow pin now say only what we can show.
