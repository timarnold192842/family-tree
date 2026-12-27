# Pictures for the stories

Tim wants a picture with every story. Most will be history: the place, the trade, the object, the event, the way people did it then. Read `AGENTS.md`, `../BRIEF.md` and `../../2026-12-26-keystones/PHOTO-BRIEF.md` first. No software, no models: only pictures and their pages.

**First look at what we hold.** `capture/period/period.json` and `capture/records/records.json` have hundreds of pictures. One that fits costs nothing. The stories are in `src/old/page.html`, and `data/app.json` says which pictures each one has now.

**What makes a good one**
- It shows something the story is about: a cow being led, a notary at a table, a shoemaker's bench, a ship's deck, a courthouse. Close in time and place beats beautiful. Within about 50 years and the same country or region if you can. If it's further off, say so in the caption.
- One picture with one clear subject, sharp enough to fill half a screen. No blurry thumbnails under about 900 pixels wide unless nothing else exists.
- A map or town view of the time is good when no scene fits. Don't use the same picture for more than two stories.
- **It must not claim more than it shows.** Never let a stranger's face, house, mill or farm look like the family's. The caption says what it is, when and where it was made, and why it's here: "A shoemaker at work in Nuremberg, 1568. Hans Zisch did the same trade in Pausa a century later."
- Hard stories (slavery, the Klan, suicide, disease) get something plain and respectful: a courthouse, a landscape, a page of the time. No picture of a victim, no shackles for effect, no Klan costume, no lynching. Say in your report if you think a story is better with only its record.

**Free to copy only.** Public domain, CC0, CC BY or CC BY-SA. Write the license, the maker, the collection and the exact page link for each. If the rights aren't clear, leave it.

**Where:** Internet Archive (books, prints), Metropolitan Museum and Art Institute of Chicago open access (both have public APIs), Rijksmuseum, Wellcome Collection, Cleveland Museum of Art, National Gallery of Art, Smithsonian open access, U.S. National Archives storage, U.S. Geological Survey, Swedish National Heritage Board, Deutsche Fotothek only if its page states a free license. Wikimedia Commons: file pages and media only, never /w/ or its API, one request every 5 seconds, and stop for good at the first 429. Library of Congress was refusing us: one try. Read each site's robots.txt by itself first and write down what it says. A block ends that site.
Never: Matricula, Archion, Ancestry, FamilySearch, Find a Grave, SLUB, Jena, Saxon State Archive images, or anything on the closed list in `../BRIEF.md`.

**Leave** the picture files in your folder, and `finds.json`: a list of `{"story":"id","file":"","or_held":"id of a picture we already have","date":"","title":"","kind":"Photograph|Print|Painting|Drawing|Map|Postcard|Book page","text":"caption in plain short words, 2 or 3 sentences","people":[ids from the story],"place":"","maker":"","source":"","url":"","licence":"","why":"","second_choice":""}`. Look at every picture yourself at full size before you list it. `notes.md`: site rules, what you tried, stories you couldn't fill. Save as you go: a session can end without warning. Make sure no process of yours is still running at the end. Final message under 250 words.
