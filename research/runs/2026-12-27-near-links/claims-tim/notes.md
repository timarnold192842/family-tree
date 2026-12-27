# Claim check, Tim's side: notes, December 27, 2026

**Checked:** 233 bios (every row in `P` with text, except the living core 1, 2, 3), about 869 sentences by a rough count. Also the work and cause-of-death words in `TR` for the same people.
**Flagged:** 92 claims in 79 bios: 6 wrong, 3 unsupported, 58 too sure, 25 source missing. The other sentences, roughly 780, matched what we hold.

In `claims.json`, `now` is an exact piece of the bio and `replace_with` takes its place. Text in brackets is an instruction, not wording for the site. Two entries can touch one bio.

## What was opened

- Every bio was read against its source cards, captions, transcriptions and doubts.
- Pictures opened: the death records behind every cause of death in `TR`, and the Fischer baby's of 1884; the 1972 and 1979 obituaries; Maria Arnold's typed obituary; page 681 of the county history; both Grigg wills; the 1827 Arnold card; the 1892 Fischer wedding, page 2; the 1653 Pausa page; the innkeeper line in the Fulda family book.
- Not opened: most baptisms, marriages, census pages and maps, where I relied on our transcriptions. Saxon court books other than 1653 were checked against the cards and notes. Obituaries we hold only as cards (Norman, Janet, William, Josepha, Dorothy) can't be checked past the card.

## No others like Gall

No other bio on this side gives a cause of death the record doesn't. Every cause in a bio or in `TR` is in the record. These are close to the line but right:
- Georg Marx (30): the casualty list itself says "died of illness." No illness is named, and `TR` rightly has no cause.
- Friedrich Undeutsch (48): died at the Charité. The bio doesn't guess why.
- Kunigunda Blümlein (65): "when her lungs failed" is a fair reading of Lungenlähmung.
- Anna Zill (33): the certificate puts heart weakness first and old age second. `TR` has "Old age." "Heart and circulation" would be closer.

`research/runs/2026-12-26-keystones/stories/stories.json` still has the old line that Gall "died in the Thirty Years' War." It is a draft, not on the site.

## The commonest problem

Twenty bios start "Father of X. The tree gives his birthplace as Y." That credits the tree with the birthplace, but the parent link is the tree's too. One wording fixes them all. Ten or so nearer people have the same trouble in other words: 30, 31, 36, 42, 43, 48, 76, 77.

## Dates that disagree with a record (in `FD`, not in a bio)

- 33 Anna Zill: `FD` has August 11, 1915. The certificate looks like August 10.
- 46 Frederick Kleinert: `FD` has November 5, 1837. The certificate says November 15.

## Looked at and left alone

- 90 George Erwin Jr.: Martha's certificate has her father born in England. Matilda's and the compiled page say Ireland, so Ireland stands.
- 32 John G. Arnold, counted twice in 1880: our conclusion, but all six children match.
- 226 Valentin Kircher, innkeeper: "Wirth in u. aus Dammersbach" was read blind as well.
- 6145 Anna Hase, "the work had got too hard for her": it sounds invented, but the page says it.
- 230 and 115: the first child of Franz Ulmicher, and of Simon Reiz and Maria Anna Ulmicher, was born before the wedding. The records say so and the bios don't. Not an error, but Tim may want it in.
