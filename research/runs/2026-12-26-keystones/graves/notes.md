# Graves: rules, results and gaps

December 26, 2026. `burials-new.json` has 46 people: 36 new to the Burials view and 10 better than ours. `graves-for-tim.md` is the click-through list. **No new photo of a stone was saved.** No open source we could reach had one of ours with a licence that allows it.

## Best finds

Most came from our own scans. The Michigan death certificates name the burial place, and nobody had copied it out. Crops are in this folder.

| Who | Where | Buried | Seen in |
|---|---|---|---|
| John G. Arnold (8) | Oak Ridge, Bay City | August 12, 1937 | death certificate |
| Maria Kolb Arnold (17) | Oak Ridge | 1951 | typed copy of her obituary |
| Emma Kleinert Grigg (23) | "Seamon", now Seaman's | April 17, 1908 | death certificate |
| Rosa Kleinert (47) | "Simon", very probably the same | May 15, 1903 | death certificate |
| Frederick Kleinert (46) | "Eykemeyer", now Green Ridge | May 13, 1914 | death certificate |
| Anna Barbara Arnold (33) | Fremont, Monitor Township | August 13, 1915 | death certificate and a cemetery list |
| John G. Arnold (32) and the Zills (66, 67) | Fremont | 1900, 1887, 1885 or 1888 | cemetery list |
| Carl Arndt (20) | Trinity, Reese | December 6, 1925 | death certificate |
| William and Martha Grigg (44, 45) | Pine Ridge | January 24 and October 16, 1929 | death certificates and a list of stones: now proven |
| Bob Lee (k6) | Fort Sam Houston, COL-3, W2, D134 | 2020 | the government's own list: now proven |
| Mary Lou Lee (k25) | Sulphur Springs, Alabama | January 1937 | death certificate: now proven |
| Norman and Janet Arnold (4, 5) | Columbarium, Eternal Shepherd Lutheran, Seneca | 2014, 2011 | obituaries |
| William and Jossy Undeutsch (6, 7) | Resurrection, Lewis Center | 2008, 2020 | obituaries |
| James M. Lindsey (h84) | Bellevue, Clay County, Texas | 1915 | list of stones |

Only a township or town is named for Thomas Kolb (34, Monitor), Margaretta Kolb (35, West Bay City), Caroline Draves (37, Beaver), Michael Zoellman (42, Blumfield) and William Werstler (h12, Champaign). Their entries say so.

## Clashes with what we have

- **Anna Barbara Zill (67):** the cemetery list says she died in November 1885. We have November 27, 1888. The stone would settle it.
- **Friedrich Zill (66):** the list gives his birth as 1808 in his own line and 1806 in his wife's.
- **John G. Arnold (32):** the list has him born on August 24, 1828. We have August 21.
- **Frederick and Rosa Kleinert** seem to be in two cemeteries across the road from each other. Odd, so worth a look.
- **Mary Lou Lee (k25):** the burial day on the certificate has been written over. It may be January 13, 1937, more than two weeks after she died, or a slip.

## How to use burials-new.json

It has the shape of `data/burials.json`, with some added fields: `source_title`, `source_url`, `position_from`, `why_sure`, `change` and sometimes `image`. Strip them if the app doesn't want them.

- An empty `source` means the source has no key yet: 32, 66, 67, 88, 89, 180, 181, h84, h37, h144, k6.
- **Seen only in a search result, not on the page:** 6, h18, h19, h35, h37, h144. Check these before they go on the site. The Eickemeyer to Green Ridge name change for 46 is the same.
- Entries with `town` precision need a better pin. The Resurrection pin is on the middle of Lewis Center.
- Better pins are given for 90, 716, h36, k48 and k49.

## Site rules, and what we did

| Site | Rule | Used? |
|---|---|---|
| Find a Grave, Ancestry, FamilySearch | Off limits | No. Left out of every web search |
| BillionGraves, Interment.net, texasgravestones.org, rotter.se | robots.txt bars ClaudeBot | No |
| canadianheadstones.ca | robots.txt sets out content signals but bars nothing | Not used. Untried |
| Tidd and Simon-Cornwell funeral homes, mlive.com | robots.txt bars ClaudeBot | No |
| roadsidethoughts.com | robots.txt bars everyone | No |
| Genealogy Trails | robots.txt bars a long list of agents, curl and "mozilla/5" among them | No |
| tributearchive.com, geograph.org.uk | Block or bot check | No |
| compgen Grabstein project | Bot check | Stopped |
| Georgia SAR graves registry | Turned us away (409) | Stopped |
| Overpass (OpenStreetMap) | Refused our user agent (406) | Stopped. Nominatim's robots.txt bars /search, so not used |
| usgwarchives.net | Timed out | Not reached |
| Bay County Historical Society sheet on Google | Asked for a sign-in | Stopped |
| bay., saginaw. and midland.migenweb.org, TXGenWeb Clay County | No robots.txt. Free for personal research; ask before copying to another website | Yes. Facts only |
| legacy.com, sandiferfuneralhome.com | Obituary pages allowed | Yes |
| gravelocator.cem.va.gov | No robots.txt, no bar on the page | Yes, one search |
| jamescobban.net | Person pages allowed | Yes |
| svenskagravar.se | No robots.txt. Free public search, no bar on the page | Yes, about 13 searches |
| gravestonephotos.com | No robots.txt | One list page |
| USGS place names (GNIS), 2021 archive | Public domain | Yes, for positions |
| Wikipedia API, US Census geocoder | Open | Yes |

Cornwall burials come from our own earlier notes. The Cornwall databases were not opened.

Web searches sent names and dates of people who have died, and no names of ours beyond that. One search named Barbara Lee, who died in 2012.

## Searched and not found

- **Sweden, svenskagravar.se:** Nils Olsson 1911, Nils Ragnvald Olsson, Rut Olsson 1910, Rut Asta Olsson, Erik Johansson 1898, Frida Johansson 1902, Byfelt. None is ours. The search works: Byfelt gave four others, at Säffle. "Nils Olsson 1911" had 41 hits and "Erik Johansson 1898" had 104, and I read only the first page of each. The site covers Mariestad but not Hedemora, Husby or Gullspång. gravar.se didn't answer.
- **Bay County lists:** Oak Ridge is only partly copied online, with no Arnold in the parts there. Seaman's list has a later Kleinert family but not Rosa or Emma. The Rose Anderson index has no Kolb of ours.
- **Homer Township, Midland:** only later Pomrankys. No August or Wilhelmine Pommerening (38, 39).
- **Gravestone Photographic Resource:** of our Cornish parishes, none is covered.
- **Obituaries with no burial place:** Stig Annestrand, Barbara Lee, Jimmye Hillman, Ernest Grigg, Mabel Arndt.
- **Web searches, nothing:** Herman and Matilda Draves, Ernest Grigg, Arthur Arndt, Wilhelm and Susanna Undeutsch, John Hill Luther, Anne Bagby, John Slater Willson, the Grays, the Stipes family, Maria Rasch Werstler, Palathial Ammons, George Snellings.

## Burial unknown, and the one record most likely to say

| Who | Record |
|---|---|
| Alma Arnold (9), Arthur and Mabel Arndt (10, 11), Ernest Grigg (22), John M. Arnold (16) | Michigan death certificates, or the Oak Ridge office ledgers. For Arthur and Mabel, Immanuel Lutheran, Bay City |
| Herman, Matilda and August Draves (18, 19, 36) | "Beaver Twp & Zion Lutheran Cemetery", a book at the Bay County Genealogical Society |
| Augusta Arndt (21), Susanna Zoellman (43) | Trinity Lutheran, Reese, burial book. A list of its stones is in Timbertown Log, volume 12, nos. 3 and 4, 1984 |
| Michael and Katherine Kolb (68, 69), Andreas and Anna Gerhäuser (70, 71) | St. Paul Lutheran, Frankenlust, burial book |
| August and Wilhelmine Pommerening (38, 39) | Midland death certificates, June 8, 1914, and September 16, 1918. They may be another family |
| Wilhelm and Susanna Undeutsch (12, 13) | Ohio death certificates, 1951 and 1992 |
| Friedrich and Hermine Fischer (14, 15), Ernestine Marx (31), Hermann and Elisabeth Krebs (62, 63) | Frankfurt cemetery office (Grünflächenamt), grave registers. German graves are usually given up after 20 to 40 years, so expect a record and not a stone |
| Jacob Marx (30) | German War Graves Commission (Volksbund), grave search |
| Adolph and Maria Fischer (56, 57), Franz Wilhelm and Barbara Fischer (112, 113) | Fulda cathedral parish death books |
| Louis and Friedrich Undeutsch (96, 48) | Teltow burials, 1841 to 1879, and Berlin parish books, on Archion |
| Dorothea Latsch (25) | Erfurt death record, 1932 |
| Stefan Böhm (26) | Németkeresztúr (Deutschkreutz) Catholic burial book, 1903 |
| The Neuendettelsau Arnolds (64, 65, 128, 129) | Neuendettelsau burial book on Archion. Conrad, November 1814, is the one to read first |
| The older Franconian lines (256 to 259, 512 to 519, 1032 to 1039) | Bürglein and Neuendettelsau burial books |
| The Pommerenings of Grünwald (76, 77, 152, 153, 306, 307) | Gramenz church book from 1794 |
| Peter and Euphrosine Zoellmann (168, 169, 84) | Gross Leistenau church book |
| The Pausa Undeutsches (384, 385, 768, 769, 1536, 1538) and earlier | Pausa church books, burials |
| Isaac Grigg (704), Edward and Grace Coad (708, 709), Joseph Osborne (1410), Edward and Mary Coad (1416, 1417), Grace Bullon (1419), Anthony and Catherine Coad (2818, 2819) | St Dennis and St Stephen-in-Brannel burial registers. The tree has a day for most of them. No entry has been read |
| Temperance Coad Grigg (1409) | St Dennis has two of that name, 1765 and 1775. Her age in the register would choose |
| Thomas Meager and Mary Hawken (178, 179) | St Columb Major burials after 1841 |
| Stig and Britta Annestrand (k4, k5) | Peter will know. Otherwise Britta's funeral home page, Simon-Cornwell, 2015 |
| Barbara Bischoff Lee (k7) | Sharon will know. Otherwise her Texas death certificate, 2012 |
| Nils and Rut Olsson (k10, k11), Erik and Frida Johansson (k8, k9) and the older Swedes | The cemetery office of each parish: Gullspång and Amnehärad for the Olssons, Husby and Hedemora for the Johanssons. "Sveriges dödbok" gives the last parish |
| Pete and Mary Powell (k52, k53), John and Laura Slaton (k54, k55), Benjamin Slaton (k108) | Dade County, Georgia, and DeKalb County, Alabama, cemetery books. Start with the rest of Miller Cemetery |
| John T. and Susan Posey (k98, k99), John and Margaret Countryman (k100, k101), the Yarbroughs (k102, k204, k205) and Crows | Bartow County, Georgia, cemetery survey. Henry Yarbrough's 1857 estate papers may pay for a coffin or a stone |
| Alice Bagby Smith (h11) | Oakwood Cemetery office, Waco |
| Clarence and Daisy Stipes (h26, h27), William Werstler (h12) | Roselawn and Mount Hope cemetery offices, Champaign |
| Anton and Amelia Werstler (h24, h25), Lorenz and Maria (h48, h49) | Cook County death certificates. For Maria, 1926 |
| James and Priscilla Green (h34, h35), Palathial Ammons (h65) | Greene County, Mississippi, cemetery lists: Neely first, then Hillman Cemetery and the three called Green |
| Solomon D. Smith (h40) | A Bandera or Uvalde County cemetery list, after June 1900 |
| James H. and Mary Bagby (h44, h45) | Oakwood, Waco. An online tree says he is there. Its burial records before 1917 burned, so look for a stone |
| John Hill Luther and Matilda (h46, h47) | Belton or Temple: a 1903 newspaper notice |
| Tabitha Lindsey (h85), Henrietta Lindsey (h169) | Elmo Cemetery and College Mound Cemetery lists, Kaufman County. A tree puts Tabitha at Bellevue, but it also says she died at Elmo |
| Jesse and Louisa Gray (h86, h87) | Louisa's death certificate, 1915 |
| John S. and Martha Willson (h90, h91) | First Baptist Church, Louisville, minutes for August 1835 |
| Benjamin and Sarah Jaudon (h94, h95) | Quincy, Illinois, newspapers for 1863; Palmyra, Missouri, for 1870 or 1873 |
| Zachariah Butler (h288), George Snellings (h146) | Georgia SAR graves registry. A search result says Zachariah is near Patrick at Fortsonia |
| James and Elizabeth Harder (h338, h339) | Itawamba County, Mississippi, cemetery books |
| Anthony Trabue (h724) | The King William Parish register. A search result quotes his burial on the 30th of January 1723, which is 1724 now. The place isn't named. Read it in Brock, *Documents*, on the Internet Archive |
| The other Virginia Huguenots (h362, h363, h725, h726, h1452 to h1454) | The same register, and the Dupuy and Trabue family books. Expect no stones |
| The Werschlers (h96, h192, h193, h384, h768) | Church books of Landestreu and Ugartsthal, Galicia, and Weisenheim am Berg |

Everyone else on the tree is earlier, or has no death date to search on. The church book of their parish is the only likely place.

## Not tried

- Photos of whole cemeteries. Commons has a Pine Ridge view by SimonP under CC BY-SA 3.0 (File:Pine_Ridge_Cemetery.JPG), seen in a search result. The photo helpers may want it.
- The Pope's Chapel inscriptions, 1998, at Valdosta State: https://hdl.handle.net/10428/4729. The file needs a real browser.
- The Bay County Genealogical Society's cemetery books. Its list names Fremont, Green Ridge, Oak Ridge, Beaver and Zion.
