# Claim check 1: text changed since commit 4e0fae8

December 27, 2026. About 52 sentences checked, 48 right. Two wrong, two too sure, plus one leftover label. No project data was edited.

## Fix these

### 1. Wrong: `bischoff/plan.md`, part 0
- **Now:** "Three others are spelled Clara: a dressmaker (or tailor) at Freisinger Strasse 3 and a teacher at Bamberger Strasse 16, both also W 30, and a Clara Bischof, one f, with a dairy shop at Rigaer Strasse 102, O 34."
- **Source says:** Only the dairy Clara is a Bischof. The book prints a surname once, then dashes. The teacher (`berlin-1940/00000249.txt`, line 317) comes under "V. Bismarck Arnim" and just after "Brigilla Gräfin": she is Clara von Bismarck. The Clara at Freisinger Strasse (line 257) comes under "SiSfn}) Adalbert" (line 249), between Biskamp and Biskupek. That surname is probably Biskup. The Bischoffs had ended by line 221.
- **Replace with:** "No Bischoff is spelled Clara. There is one Clara Bischof, one f, with a dairy shop at Rigaer Strasse 102, O 34."

### 2. Wrong: `capture/records/records.json`, `1840-census-peter-crow-rabun-county.jpg`, `text`
- **Now:** "The page of 1850 ends with Margaret, so we can't say yet whether the second boy was still with them."
- **Source says:** We do hold the next page: `research/runs/2026-12-26-deeper-lines/south/1850-cass-ga-census-page-after-nancy-crow.jpg`. I looked at it. Before house 223 come three more people: Margaret H. Carpenter, 19, Alfred, 12, and Eliza, 8, all born in South Carolina. No second Crow boy.
- **Replace with:** "The second boy isn't with them there. Three Carpenters, 19, 12 and 8, finish the household on the next page."
- The `unsure` or transcription note on `1850-08-21-census-cass-crow.jpg` ("The household may go on at the top of the next one") can be settled the same way.

### 3. Too sure: `src/old/page.html`, story 1860
- **Now:** "Henry had left them all to his daughter Melinda, in trust, so that her husband couldn't lose them to his debts."
- **Source says:** Item 3 of the will gives Agnes the whole estate for her life. Item 5 gives Hannah, Caroline, Harriett and Amanda in trust for Melinda, "not Subject to debts of her husband Charles Smith or any future husband." It names no grandchildren, so "them all" says too much, and the wait for Agnes's death is missing. (`capture/records/1852-05-10-will-henry-yarborough.jpg`)
- **Replace with:** "Henry had left Hannah and her three children in trust for his daughter Melinda, to go to her after Agnes died. The trust kept them out of reach of her husband's debts."

### 4. Too sure: `bischoff/plan.md`, part 0
- **Now:** "That could mean she wasn't married, and that Bischoff was the name she was born with. It's only a guess."
- **Why:** A divorced or separated woman could also be listed on her own, under her husband's name. And the two bullets leave out a third case: an unmarried Klara living with her parents or as a lodger might not be listed at all.
- **Replace with:** "That could mean she wasn't married, and that Bischoff was the name she was born with. But she could also have been divorced or living apart from her husband. It's only a guess." Then add a bullet: "If our Klara was living with her parents or as a lodger, she might not be in it either."

### 5. Leftover: page 63, now corrected to 62 in the record only
- `data/family.json`, `Q` key `ე`, and `capture/sources/sources.json`, key `ე`, `name`.
- **Now:** "1860 U.S. census, 17th District, Cass County, Georgia, page 63. National Archives"
- **Source says:** "Page No. 62," read on the picture.
- **Replace with:** the same line with "page 62".

## Checked and right
- **Story 1860:** the quote about Hannah; "very likely pricing one family," which is properly hedged; Mary dead and James Madison Yarborough shut out; "may have been a relative."
- **k204:** both new sentences. "Ten Years and More" is clear on the page, and the will is in his source keys.
- **Lankwitz house and the Undeutsch card:** all three listings are there (`00003212.txt` line 340, `00003945.txt` lines 326 and 327, `00006089.txt` line 606). Only the residents' list gives the first name; the other two have at most an initial. Hans at 49 is in the residents' list and again under the street as "H." (`00006088.txt`). Born December 6, 1879, so 60 is right for nearly all of 1940.
- **Klara:** the listing at Neue Winterfeldtstrasse 17 is right. The street page has "Dischoff,K, Verlaufen." The house number there is garbled ("1?E") and I couldn't read a street heading, so it agrees but is weaker than the plan sounds. No Ingrid, and the two Barbaras are as described.
- **Margaretta Zill:** Neumeyer is the better reading. The Bay County helper's notes back it up: an 1892 county history has John Neumeyer marrying "Barbara Maggie Zill" on December 7, 1858. The certificate says she married at 23, which fits. I didn't open the 1892 page.
- **1810 Lancaster:** Andrew's row ends in a "none" mark. The 3 is John Carnahan's.
- **1860 Countryman (J. and M.):** ages and birthplaces as said; the children are a girl of 8 and a boy of 4.
- **1910 and 1920 Aragon:** Howard is a son in 1900 and 1910. Coley's death certificate of 1923 names J. S. Countryman and Mary Yarbrough.
- **1954 Louisa Smith:** neither copy says how Mrs. J. M. Lindsey was related.

## Seen in passing, not part of this check
- `1857-11-06-inventory-henry-yarborough.jpg`, region note: "Hannah was Caroline and Harriet's mother" is flat, while the story says "very likely." The match rests on the names in the will. Suggest: "By the will, Hannah was very likely Caroline and Harriet's mother."
- `sources.json`, key `ь`, `note`: "The facts leave it out" is no longer true. The facts do give the cause of death.
- `research/michigan-deaths.json` and `FAMILY-HISTORY-FOR-LLM.md` still have "Margaretta B. Newinger" in a research line.
