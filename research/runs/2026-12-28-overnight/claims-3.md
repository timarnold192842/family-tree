# Claim check 3: apply9 to apply12, and the book

December 28, 2026. About 120 sentences checked, 14 points flagged. No project data was edited, and no websites were used.

**Checked against the pictures and right**
- **Yarbrough, 1840.** I matched left and right pages by the totals for the first 12 lines, and each one adds up. H. Yarbrough: 1 male of 10 to 14, 2 of 15 to 19, 1 of 50 to 59; 1 female of 15 to 19, 1 of 50 to 59. Enslaved: 3, 1, 1 and 4, 0, 2, so eleven, seven under ten. 6 + 11 = 17. The "[?]" after the female of 15 to 20 can go. J. M.: 1 male of 20 to 29, 2 girls under 5, 1 female of 20 to 29.
- **Yarbrough, 1830.** All nine white people, the three enslaved, the total of 12, and James Powell on the line above.
- **1806, Fulda.** The German and the English are both sound.
- **1775, Fulda.** The Latin and the English are sound. The groom's village stays unread.
- **1806, Marbach.** I read "â Kothen" too.
- **Pausa 1593 and 1610, Borna 1585.** All the names on the cards. The 1593 seller looks more like Nebel.
- **1843 register.** The line is right.
- **Dupuy will.** Pages 161 and 162 name no enslaved people.
- **The fixes from claims-2.md** read correctly, apart from point 1, which is new.

**Not opened as pictures:** the back of folio 397 in Pausa 001 (the receipt's date) and the Borna 097 page. I used the notes. The Bay County fixes were checked against claims-2.md and our transcriptions, not the scans again.

## Fix first

### 1. Wrong: the book's Countryman footnote now cites Monitor Township
- **Where:** `src/book.md`, line 855, the new `[^hab]: Censuses of Monitor Township, 1910, 1930 and 1940; ...`
- **Problem:** `[^hab]` was already in use at line 575, for the 1830 census of Habersham County and the Crow marriage. `scripts/build_app.py` keeps one note per name for the whole book, and the last one wins. So the sentence about Andrew Countryman, Anderson Massey and Peter Crow now shows the Haberland sources.
- **Replace with:** rename the new one `[^haberl]`, both in the text ("The street that runs through the old farm today is Haberland Drive.[^haberl]") and in the note.

### 2. Too sure: the open question about Jobst
- **Now:** "We've now looked through most of the Mühltroff and Pausa court books of those years that are online, and no page we've seen names the brothers' father."
- **Source:** For Pausa 001 and 002 the helper read the registers whole, then only chosen pages. Most of Mühltroff 059 (1601 to 1608) is unread. The notes also call 1579 to 1595 "the lost years" for Mühltroff. (`saxony/notes.md`, sections 2, 3 and 6)
- **Replace with:** "We've now searched the Mühltroff and Pausa court books that are online. We read some whole, and in others only the index and the pages it led to. No page we've seen names the brothers' father."

### 3. Too sure: 12288, Christoph at Borna
- **Now:** "He probably had another brother, Christoph, who was at Borna by 1567 or 1568, became town judge there and left Jacob 700 gulden."
- **Source:** Only a crossed-out heading in a Borna book, with nothing under it. It shows he had business there, not that he lived there. By February 1574 he owned a house in Borna. (`2026-12-27-near-links/saxony2/notes.md`, section 2; `2026-12-27-near-links/saxony/notes.md`, line 25)
- **Replace with:** "He probably had another brother, Christoph. His name is in a Borna town book by 1567 or 1568, and by 1574 he had a house there. He became town judge and left Jacob 700 gulden."
- The house of 1574 isn't on the new card. Add: "By February 1574 he owned a house in the Pegau street."

### 4. Too sure, and the best evidence is missing: the Borna card
- **Now:** "That same spring the two men bought land that had been the late Wolf Schrey's, whom the page calls their dear father. They had very probably married his daughters."
- **Source:** There were three buyers: the two men and Miss Agnes Schrey. Jeremias Schrey was one of the sellers. "Ihr lieber vater" can mean the buyers', the sellers' or everyone's father. The better proof is from December 1580, when Christoph's wife, Anna, had a share in the estate of Wolf Schrey the elder. (`saxony/1585-borna-christoph-undeutsch-schrey-land-1.jpg`; `2026-12-27-near-links/saxony/blind-reading.md`, lines 40 to 42)
- **Replace with:** "That same spring the two men and Miss Agnes Schrey bought land that had been the late Wolf Schrey's. The page says "their dear father," but not whose. In 1580 Christoph's wife, Anna, had a share in Wolf Schrey's estate, so she was very probably his daughter. Nickel Rühling had probably married another."

## The Yarbroughs

### 5. Too sure: 1840 record, "One small thing doesn't fit"
- **Now:** "One small thing doesn't fit: we thought the Elizabeth of 18 at Henry's in 1850 might be J. M.'s daughter, and she'd have been 8 here."
- **Source:** More than one thing is loose. The boy of 10 to 14 matches nobody we know. If John and Henry are the two of 15 to 19, he should be under 5 in 1830, but our 1830 record gives that place to Henry. George, about 24, isn't there. The young woman isn't identified. (`south/notes.md`, find 1)
- **Replace with:** "Some things don't fit neatly. George, who'd have been about 24, isn't here. We can't name the boy of 10 to 14 or the young woman. And we thought the Elizabeth of 18 at Henry's in 1850 might be J. M.'s daughter, but his girls were under 5 here, and she'd have been about 8."

### 6. Too sure: 1840 record, sons and a wife
- **Now:** "Two sons were 15 to 19, which fits John and Henry." and "Two sheets before is J. M. Yarbrough, in his twenties, with a wife and two small girls."
- **Source:** The 1840 census gives counts by age. It never says son or wife.
- **Replace with:** "Two young men were 15 to 19, which fits his sons John and Henry." and "Two sheets before is J. M. Yarbrough, in his twenties, with a woman the same age and two girls under 5."

### 7. Too sure: k204, "close by"
- **Now:** "a James Powell on the next line in 1830, and a J. M. Yarbrough close by in 1840."
- **Source:** J. M. is the last line of sheet 32 and Henry is the 12th line of sheet 34, with a whole sheet between. We don't have his first names either.
- **Replace with:** "a James Powell on the line above in 1830, and a J. M. Yarbrough two sheets away in 1840."

## Guinn and Posey

### 8. Wrong: 1843 record, `unsure`
- **Now:** "The first sum is his pay and the second is what the post office brought in."
- **Source:** The column is headed "Net proceeds," so it's what was left, not everything that came in. (`south/1843-official-register-p333-guinn-postmaster.jpg`)
- **Replace with:** "The first sum is headed "Compensation" and the second "Net proceeds.""

### 9. Too sure: 1843 record, `text`
- **Now:** "His pay was $5.56."
- **Source:** The page doesn't say for how long. Other lines on it run from September 1841 to the second quarter of 1843, so it may cover up to two years.
- **Replace with:** "His pay is given as $5.56. The page doesn't say for how long, but it may cover up to two years."

### 10. Source missing: k98, the 1820 census
- **Now:** "In 1820 that Benjamin had two boys of 10 to 15, and John was about nine to eleven."
- **Source:** The two boys are right. But no source on John's page has the 1820 census: `ᓧ` covers only 1850 and the 1947 book. (`south/1820-buncombe-nc-census-benjamin-posey-elijah-williamson.jpg`, Buncombe County, `populationsc18200080unit`, PDF page 70)
- **Fix:** add the 1820 page to card `ᓧ`, or make it a record.
- John's age: 1850, 1864, 1870 and 1880 make him 10 or 11 in 1820. The 1860 census, at 45, would make him 5. **Replace with:** "In 1820 that Benjamin had two boys of 10 to 15. John was about ten or eleven then, by most of his records."
- **For Tim, not in the notes:** the facing page counts enslaved people on Benjamin Posey's line. It looks like about 15, but the first figures are written over or struck. Elijah Williamson's line, next, has 11. Benjamin is only a guess as an ancestor, so nothing needs to go in the story. If he's ever added, this has to come with him.

## Fulda

### 11. Too sure: the book, Franz Wilhelm in 1806
- **Now:** "A doctor had described that street in 1806, when Franz Wilhelm was a young man there."
- **Source:** He was born to a mason of Eichsfeld street in 1784, and he married a woman of that street in 1810. Nothing says where he was living in 1806. The story words it better.
- **Replace with:** "He'd been born on that street, and a doctor described it in 1806, when Franz Wilhelm was 21 or 22."

### 12. Small: 224, "most of the people poor"
- **Now:** "A doctor wrote in 1806 that the houses there were small and bad, and most of the people poor."
- **Source:** True of the street. On Anton's page it sounds like his own house, and the record adds a caution that the note doesn't.
- **Replace with:** "A doctor wrote in 1806 that the houses on that street were small and bad, and most of the people poor. He doesn't mention the Fischers."

## Pausa

### 13. Small: 24614, 24628 and the 1593 card, the year of the house
- **Now, 24614:** "By 1593 he had bought a house in Pausa". **24628:** "In 1593 Fabian Düntzsch had the house next door." **Card:** "Fabian Düntzsch bought a house in Pausa for 79 gulden and paid it off by September 1593."
- **Source:** The page dates the sale: the Monday after Reminiscere, "des abgeloffenen 92 Jhars," so early in 1592. The receipt is from 1593.
- **Replace with, 24614:** "In 1592 he bought a house in Pausa". **24628:** "In 1592 Fabian Düntzsch bought the house next door." **Card:** "Fabian Düntzsch bought a house in Pausa early in 1592 for 79 gulden, and had paid it off by September 1593."

### 14. Small: the 1610 card
- **Now:** "The page doesn't say which of them were the stepbrothers, or that Georg and Fabian were brothers."
- **Source:** Right. But 24614 says Georg was "probably his brother" and gives no reason. The reason is the same surname, the same share, and Fabian's half farm at Ebersgrün, where Georg lived.
- **Add to the card:** "They were probably brothers: same surname, same share, and Fabian had half a farm at Ebersgrün, where Georg lived."
