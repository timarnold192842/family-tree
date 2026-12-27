# Second look at commits 8567a33 to 738aedc

December 27, 2026. No websites used. Nothing outside this folder was changed. One reader. For the grades I had seen our reasons before I opened the images, so those readings weren't blind. For most of the old pages I looked before opening the helper's transcription, but not for all: 1653 folio 87 and 1660 I read after.

**In short:** no new link is wrong, and no grade needs to go down. One could go up after a blind reading (6145). There are nine things to fix, most of them small.

## 1. Errors, worst first

Image paths start at the project folder. `K/` is `research/runs/2026-12-26-keystones/`.

| # | Where | What we say | What the page says | Image | Suggested wording |
|---|---|---|---|---|---|
| 1 | `data/land.json`, `linden` | The pin for Friedrich Undeutsch's home is on today's Lindenstrasse in Teltow. "We haven't checked that it's the same street." | It very likely isn't. Our own place picture says the old Lindenstrasse is **now Potsdamer Strasse**. The address lookup put the pin in Seehof, another part of town. | `capture/period/1900-teltow-lindenstrasse.jpg` and its entry in `period.json`; `K/addresses/geocoded.json` | Move the pin to Potsdamer Strasse and change `adr`. "Friedrich Undeutsch, the master butcher, lived here in 1883, the year he died. The street is now called Potsdamer Strasse. We can't tell which house was number 38." |
| 2 | `story-1831`, Franz Ulmicher | In January 1831 he had "a daughter of nine and a baby of one and a half, at least one more child" | Five children, and the page shows all of the older four living past 1831: Valentin (born September 23, 1819, married 1843), Maria Anna (1821), a second Maria Anna, called Therese (August 1823, died in the 1860s), Elisabeth (October 28, 1825, married). The baby was a second Elisabeth. | `capture/records/1854-family-book-ulmicher-fulda.jpg`, entry IV | "In January 1831 he had a wife, Margaretha, five children from 11 down to a baby of one and a half, and a father still living." Later: "The nine-year-old was Maria Anna" still works if you add "One of them, Maria Anna, was nine." |
| 3 | Reasons in `GR` for 38 and 39 | "August and Minnie came in 1874, by the 1900 census, and in 1880 **their** Matilda was 17." | Two households are joined without saying so. The 1880 page is Ecorse: August Pomerening, 55, wife **"Phillomen," 55**. The 1900 page is Homer: August Pomaranky, 74, wife Minnie, born **May 1835**, so about 45 in 1880. August's age and a son Edward fit. The wife's name and age don't. | `K/michigan/1880-ecorse-pomerening-august-matilda-17-crop.jpg`; `capture/records/1900-census-pomaranky-homer.jpg` | "The online tree gives this link, but it's probably wrong. A Matilda Pomerening was 17 in 1880, in Ecorse. Ours would have been 12, and she told three censuses she came in 1887 or later. An August and Minnie Pomaranky in Homer in 1900 had come in 1874. They're probably the same family as in Ecorse, but the wife's name and age don't match." Grade stays 1. |
| 4 | Caption, `1871-12-17-klan-hearing-severe-powell.jpg` | It lists F. McKaig as one of the five, then says "McKaig said he gave the order himself." It reads as one man. | Two men. **J. P.** McKaig, the Grand Cyclops, gave the order and said he wasn't in the county that night. **F.** McKaig was one of the five. Powell says only that "McKaig, one of the parties who whipped him," had been at the woman's house. | same | "J. P. McKaig, the Klan's leader there, said he gave the order himself..." and "Powell said ... that the other McKaig, one of the men who whipped him, had been at her house too." The story has this right. |
| 5 | `story-1883a` | After the deaths of March and April 1884: "Their grandmother on the Fischer side had died **that May**." | She died May 10, **1883**, before all of it. "That May" reads as May 1884. | `capture/records/1854-family-book-fischer-house-661.jpg` | "Their grandmother on the Fischer side had died the May before, in 1883." |
| 6 | Note for Norman (4); caption for the Valparaiso postcard in `period.json`; `src/book.md` line 152 ("the unbeaten season") | "Valparaiso's **unbeaten** 1950 football team" | Our own new caption says they won every regular game, then lost the Cigar Bowl 47 to 14. Story 1953 has it right. | caption of `1950-valparaiso-norman-arnold-halfback.jpg` | "Valparaiso's 1950 football team, unbeaten until its bowl game" |
| 7 | `data/burials.json`, 91 Jane McIntyre | At Oakland Cemetery, source `7` | Card `7` puts only **George** at Oakland. It gives Jane's death date and no burial. The graves helper did see her listed, in plot 9-1. | card `7` in `capture/sources/sources.json`; `K/graves/burials-new.json` | Add to card `7`: "A list of the stones has George and Jane together in plot 9-1." |
| 8 | `data/burials.json`: 176, 354, 705, 716, 1408, 1418 | Source `C`, the Cornwall database | Card `C` lists **no burials at all**, so none of the six can be checked from the site. The entries are in our notes. | card `C`; `K/cornwall-breadth/notes.md`; `K/graves/burials-new.json` | Add the six burials to card `C`, or make a burials card, with the record numbers we hold (716 is 4861459). |
| 9 | `data/burials.json`, 5 Janet Arnold | "Her obituary says she would be entombed in the church columbarium," source `a` | Card `a` says nothing about a burial. It says the page showed only her name and date when rechecked. The words came from another copy, at the Sandifer funeral home. | card `a`; `K/graves/burials-new.json` | Add that link and the columbarium fact to card `a`. |

## 2. Grades

**Could go up: 6145, Anna Hase, mother of Simon (3 to 4).** Our reason says "No page we've read twice calls her Simon's mother." There is one, and I've now read it as well as the helper. Nr. 004, folio 87, 1653: "Galli Undeutzschen Witbe verkaufft ihren Kindern ihre Gütterlein ... fünff Kindern Casparn, Hansen, [struck word] Simon Undeutzschen und Gallo Undeutzschen, alß auch der Tochter Margrethen, Hansen Hadlichs Eheweib." In English: Gall Undeutsch's widow sells her little farm lands to her children, Caspar, Hans, Simon and Gall, and the daughter Margaretha. The word before "five children" is blotted. The 1658 page looks back to the same sale, of August 31, 1653, and calls the widow Anna. What's left against it: she isn't named on folio 87 itself, and "children" can include stepchildren. Only one wife of Gall is known, from 1612, and Simon still had a guardian in 1643. I had already seen the five names in a helper's notes, so this isn't a blind reading. Give folio 87 to one blind reader before moving the grade.
Image: `K/saxony/1653-pausa-gall-undeutsch-widow-and-children-crop-names.jpg`.

**Right as they are, but the reasons should say more:**
- **98516 Hans Seusel to Caspar: proven holds, on a page we don't cite.** The 1574 page calls Caspar his son, but only the name ties him to the "Caspar **Seus**" of 1588. The page that joins them is September 1587: Caspar Seus pays his stepmother Katharina what "Hans Seus, late old mayor" left her, and the same page also writes "Hansen Seußeln." Add it as a source for 98516 and 49258. It also shows Hans was dead by September 1587. Our note stops at "living 1574." Image: `research/runs/2026-12-26-deeper-lines/saxony2/1587-pausa-hans-seusel-widow-katharina-crop-names.jpg`.
- **12307 Maria Hase:** the reason says the page "doesn't say outright that the daughter was hers." It comes close. The 1654 page splits the debt between "die Mutter" and "die Tochter." Probable is still fair, since the daughter isn't named.
- **49258 Caspar Seusel:** 1588 proves he was the father of Lorenz's wife. That she was called Anna is tree only. The note for 24629 says so, the reason here doesn't.

## 3. Doubtful

- **3072, note.** It says flatly that the mill owner of 1681 and 1683 was the boy with the guardian. Its own grade reason says "very likely." Match them. I read the 1660 page as "Simon Unteutzsch, Müller auf der Zozmühlen," with his brother Hans, town miller. That supports it, but I had seen the helper's reading first.
- **`story-1850`, Mary Countryman.** "Mary was his aunt or his sister" is surer than the record. In 1850 she was 35 and John F. 17, and the form gives no relationships. She could be his mother. Suggest: "She was probably his aunt. The census doesn't say, and she was old enough to be his mother."
- **69 Katherine Reussing.** The reason leans on the 1860 marriage mark, which is there, for both of them. It leaves out what counts against "Curbe" being Kolb: the wife is Rachel, 36, and she and Thomas are from **Baden**. In 1870 the Kolbs are all from Bavaria and Kate is 51. Add Baden and the age to the record's `unsure`.
- **140 Andreas Gerhäuser.** The 1921 certificate does say Andrew. The man who gave the details was the undertaker, for a man who died in the county home. Say so. Possible is right.
- **`land.json`, `fillmore`, 1929 to 1979.** We hold the 1929 directory and the 1979 obituary, "formerly lived at 153 Fillmore." A helper saw it in directories to 1950. "Home from 1929 until 1979" fills a gap of about 30 years. Say "in 1929 and again by 1979."
- **`land.json`, `colonial`.** The paper says "2396 Midland Road." East or West is our choice, and an earlier lookup put it on West Midland Road, miles away. The pin is marked exact. Mark it `near: 1` until checked.
- **`land.json`, `euclid`.** Only 1929 is given. John's 1937 death certificate has Alma at 506 S. Euclid, so the years can run to 1937.
- **`2019-unterreichenau-obere-muehle.jpg`.** The caption is careful, but doesn't say this isn't the mill the family held later. Add: "The mill our line owned later, the Zebaothsmühle, is a different one in the same village." The source behind "probably Gall" doesn't say outright that the 1614 purchase was his.
- **`story-1870`.** "The lawyers also tried to add a charge" for the whipping of William Stephens. It was the government's lawyer, Major Hargrove.
- **k24 Homer, burial.** "Two papers say he was buried here." Both were printed before the burial: "will be" and "was to be." Probable is right.

## 4. Checked and found right

**Grades: 26 changed or new.**
- Relationship read on a page image, and it says what we say: 23 people. 38, 39, 69, 70, 71, 140, k104 (census and certificate lines), and 3078, 6144, 6145, 6152, 6153, 12306, 12307, 12314, 12316, 12317, 24628, 24629, 49256, 49258, 98516 and 3072 from the Pausa books. For 3072 I read the 1660 page, not the 1697 deed. For 6144 I read 1653, not 1643.
- Not read here: 6157, whose 1678 and 1685 pages a blind reader did this morning. I did read the 1657 page on her father.
- No image exists: 718 and 719, from the Cornwall transcripts. The notes do show two baptisms, so possible is right.
- Rivals: 12316 holds. Hans the tanner of 1658 and Johann of 1698 share the trade and the house below the parsonage, on pages of 1656 and 1703 that I read.

**Records: 21 new, 6 with changed captions.**
- All 21 new images opened. 20 captions agree, one is error 4. None has a marked region, a transcription or a translation, so there was nothing of that kind to check.
- Changed captions: five of six agree with the image. The 1900 Slaton page was not reopened.
- Yearbook pictures: only our crops were opened. The full pages name classmates who may be living, so "fourth in the row" and the like rest on the helper's notes.

**Stories: 18.** Checked against images or, for the 1819 will, the typed transcript. Fourteen have no error or doubt. 1831 and 1883a have errors; 1850 and 1870 have a doubtful line. Sums that work: 1,226 gulden, a third, 350 and 58; 23 + 57 + 26 = 106; sixteen weeks (111 days). In 1783 I read the ages, the shares and the interest, but not the list of tools or the promise to raise the boys. The three censuses behind "two doors apart" in 1988 were checked against our captions, not the images. Of the 1665 page I read the first side.

**Place pictures: 72.** All looked at, at reduced size, with place, date, credit and rights compared with the helpers' notes. None is labeled as an ancestor's own house or mill when it isn't. No wrong place, date or credit found. The credits themselves can't be checked without the websites.

**Burials: 39 new or changed.**
- Fourteen read on a record we hold, and right: 8, 17, 20, 23, 33, 34, 35, 37, 42, 44, 45, 46, 47, k25. Also k24 and k48, on two obituaries and a certificate.
- Eight don't show on their source card (errors 7 to 9).
- The other fifteen agree with their cards, which are our own notes of online lists and obituaries: 4, 7, 32, 66, 67, 88, 89, 90, 180, 181, h5, h36, h84, k6, k49. We hold no picture of those pages.

**Homes: 12 new.** Ten match a page I read: Cleo, Vance, the jail, Euclid, Fillmore, the rest home, Saginaw Road, Tree Street, Feldbergstrasse, Rossdorfer Strasse. Vilbeler Strasse matches too. Lindenstrasse matches the 1883 record as we transcribed it, but the pin is wrong (error 1).
