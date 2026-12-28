# Parishes: notes, December 27, 2026

`parishes.json` has the churches in the planned format. `finds.json` has five new pictures (files in `pictures/`) and the ones we already held. To use the new ones, add them to `capture/period/`. The `image` ids already match their file names.

## Two fields the plan doesn't have
- `note` on a person's line: what the record says and what it doesn't.
- `faith` on a person's line, only when it is empty (`""`). It means **don't color this person from this line**. A grave beside a church, a wedding by a Presbyterian minister, or a town wedding with no church named doesn't show what somebody believed. It touches 20, k48 to k51, h26, h27, 126 and 127, and none of them has another line that gives a faith.

`what` stays with the plan's words, so read these with care: "buried from" is an entry in a church's death book or a grave at the church. "member" also covers banns, church offices, a faith given in a town record, and Swedish household books.

## How sure
- Proven: we've read the page or the notice and it is our person.
- Probable: a typed or printed copy, an index, an obituary, or a page that fits but doesn't settle who it is. Everything from the Cornwall database is probable at best.
- Possible: tree only, a rival exists, or the church is worked out.
- Swedish birthplaces come from the census index, not the birth books. They are "baptized, possible".

## Faith: where it is a judgment
- **Schkölen: Lutheran.** The record collection says Lutheran. The town was Prussian from 1815, so it could be called united after 1817.
- **Teltow, Erfurt: united.** Records only say "evangelisch". Prussia joined its churches from 1817. No church is named for 24, 25 or 48.
- **Berlin, Trinity: united.** Built for both kinds. The register doesn't name the church; the minister does, through the 1849 address book.
- **Bornheim, Schotten, Kruspis, Frankfurt: evangelical, kind not known.** Bornheim was probably Lutheran.
- **Weisenheim, Herxheim, Landestreu, Lanczyn, Stanislau: evangelical, kind not known.**
- **Heppenheim: Catholic** for Elisabeth Köhler (63) only, from her marriage record. The tree cites Lutheran church books for her father Philipp (126) and his parents. So her parents get no faith here.
- **Manakin: Reformed.** By law it was a Church of England parish, but the people were Huguenots.
- **Live Oak Church, Brown County: Baptist.** The draft card doesn't say the kind.
- **Gramenz: Lutheran** in 1805, before the union. From what the area was then, not from the record.

## People with two faiths
- **Robert Grigg (176) and Ann Coad (177):** Church of England for their own baptisms and wedding. A Robert and Ann had children baptized by the Bible Christians in 1822 and 1825 and by the Wesleyans in 1827, 1829 and 1831. The names fit; it could be another couple. Earlier children were baptized in church.
- **Louis Undeutsch (96):** baptized Lutheran at Schkölen, married in Trinity, a joined church. That is a change of label, not of heart.
- Couples of two faiths: Fischer (28, Catholic) and Daube (29, Protestant); Krebs (62, Protestant) and Köhler (63, Catholic). Their daughter Ernestine (31) was Protestant.

## Corrections for the site
- **`1922-husby-church-dal-river`:** the heritage board's own record dates that series 1922 to 1957, not 1922. The caption's "Frida was 20" can't stand. `1931-husby-church` has a firm year.
- **Schotten and Bornheim, 1875 (record `9`):** our transcription leaves out words. The page says the banns at Bornheim were "durch öffentlichen Anschlag vom 31. August bis 14. September 1875" (posted in public), and at Schotten "durch dreimalige Proclamation in der evangelischen Kirche". So the church is Schotten's, not Bornheim's.
- **Callie Powell (k27):** her obituary names Rising Fawn Methodist Church. Our note says only "a Methodist".
- **Mollie Lee (k13):** her obituary says she was a Baptist. Her note doesn't have it.
- **Online tree, Eva Kraft (257):** it has her baptized in a Catholic church at Bigge in Westphalia in 1729. That is far from Bürglein and very probably somebody else. Left out.

## Asked for, but no record puts anyone there
- **St. Paul's, Frankenlust.** Nothing we have read names it for an ancestor. Its books should have the Arnold, Zill, Kolb and Gerhäuser weddings and burials.
- **Kasimirshof** (and Seeger): only a place to look for Caroline Resech's baptism.
- **Florenberg:** parish of Bachrain, where Margaretha Händler came from. No entry seen.
- **Strassberg:** Rosina Eisenschmidt's first husband had the mill there. No church record.
- **Rohr, Bürglein, Flachslanden, Lich, Luckenwalde, Vandsburg, Gross Leistenau:** places to look.
- **Varnum (k41):** two parishes in Sweden have the name, and the index doesn't say which.
- **Kolomea:** no church record for William Werstler.
- **Rouen, 1633:** the wedding of h2900 and h2901. No church named.

## Leads
- The tree cites U.S. Presbyterian church records for **Ernest Grigg (22) and Emma Kleinert (23)**, accession 99-0803b 53D. No church is named. It could be their wedding in 1901. Worth opening on Ancestry.
- The tree cites Lutheran church records in America for **August and Wilhelmine Pommerening (38, 39)**.
- **Robert and Mary Ann Grigg (88, 89)** and their children are "Church of England" in the 1852 census of Canada (`../../2026-12-26-keystones/ontario/notes.md`). That would give William (44) a faith too, but the census has no source key yet, so he isn't in the file.
- Joseph Hill Luther's family (h92) were Baptists by a printed biography. No church named.
- Pinkney Hillman (h32) was a gospel preacher. The kind isn't said.
- Joseph C. Nate married h12 and h13 in 1920. The register doesn't give his church.

## Where the pins come from
Wikipedia pages (church or village), our own burials file, our own map places, the U.S. Census geocoder (Zion Bay City, Zion Beaver, Immanuel) and TopoQuest (Mount Carmel). "town" means the pin is not on the church. Two church names are our best match, not stated: Zion in Bay City and Mount Carmel near Head River.

## Site rules
| Site | What it says | What I did |
|---|---|---|
| Wikidata query service | robots.txt bars `/sparql` | Not used |
| Wikipedia (en, de, sv, nl, pt) | robots.txt leaves `/wiki/` open | About 70 pages, 4 seconds apart |
| edits.nationalmap.gov (U.S. names) | Bars Claude and other AI agents | Only robots.txt read |
| U.S. Census geocoder | No robots.txt | 3 addresses |
| Swedish National Heritage Board | No robots.txt on the service. Each picture has a license tag | 10 searches, 6 pictures |
| Internet Archive | As in the brief | Searches and seven books' text, 3 seconds or more apart |
| topoquest.com, bay.migenweb.org, usachurches.org | robots.txt **not read first**; one page each, through the web reader | My slip |
| Zion Bay City's site | Account suspended | Nothing |
| Wikimedia Commons | Refused us today | Only robots.txt read |

## Pictures not found
Looked in the Internet Archive for Hamilton (1905 county history), Bay City (1898 and 1883 books), Cornwall (Cox, *County Churches*, 1912: no plate of ours), Montauban, The Hague, Fulda and Brazil. No picture for these parishes yet. `1870-fulda-cathedral` is held under a non-commercial license. The Garpenberg and Hedemora pictures are only 800 pixels wide.
Commons names for later, seen in pages only: `Deutschkreutz - Pfarrkirche Zur Kreuzerhöhung (02).jpg`.
