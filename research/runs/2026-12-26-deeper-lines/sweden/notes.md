# Sweden: notes, December 26, 2026

**Result: no new parents.** The archive's image server is down, so no church book page could be opened. `finds.json` is empty on purpose. What this does leave is an exact page list, with links, and two traps found before anyone fell into them.

## Site rules

| Site | What it says | Used? |
|---|---|---|
| sok.riksarkivet.se (search and viewer) | robots.txt itself returns a robot check page. | No. Stopped there |
| data.riksarkivet.se (search API) | Documented public API, meant for outside systems. API description says CC0. No robots.txt (404). | Yes, one request every 3 seconds |
| oai-pmh.riksarkivet.se (catalogue data) | Documented public service. Its robots.txt address returns an error, not rules. | Yes, same pace |
| lbiiif.riksarkivet.se (page images) | Documented public IIIF service. Scans are marked public domain. The archive itself publishes a tool (ra-mcp) so AI helpers can use it. | **Down.** Error 503 "Service Unavailable" on every request, including the archive's own example image, 18:33 to 18:53 Eastern. The plan says the same for December 25 |
| riksarkivet.se | robots.txt allows. | Yes. No outage notice seen |
| Archive's terms page for the API | Sits on sok.riksarkivet.se, so not opened. Only a search summary was seen: calls are logged. | - |
| archive.org | API, one request every 3 seconds. | Yes, for old land survey files |
| genealogy.com | 403. | No |
| wikitree.com | API answered 202 with nothing, which looks like a robot challenge. | No |
| pub.epsilon.slu.se | Connection refused. | No |

So an automated helper **can** use the archive by the documented route once the image server is back. The address to test is
`https://lbiiif.riksarkivet.se/arkis!F0007974_00065/full/max/0/default.jpg`

## Two traps

1. **k46 Nils Johan Svensson, born 1844 in Låstad.** Låstad's own archive lists no birth book before 1976, and no household book after 1837. The births are in the mother parish, **Odensåker**, whose books C/5 (1838-1875) and C/4 (1842-1859) "omfattar pastoratet", cover the whole pastorate.
2. **k41 Maria Lovisa Vennerström, born 1852 in Varnum.** There are two Varnums. The Värmland one has no birth book of its own before 1861. Its births are in the **Kristinehamn** book C I/8 (1837-1860), "omfattar även Varnum". The Västergötland one (near Borås) also lists nothing of its own between 1810 and 1861. Värmland is the better guess, because Södra Råda is close, but the census index doesn't say which. The household book in Södra Råda will.

## Pages for Tim, best first

Each link opens a volume in the archive's viewer, after its robot check. The viewer probably uses the same image server, so it may not work until that is back. Ancestry's Swedish church records should have the same volumes.
No exact birth date is known for any of the 14, only the year, so page numbers can't be given yet.

### A. Seven births that would prove the links we already have
These name both parents, so each one settles two weak links at once.

| Look for | Book | Link |
|---|---|---|
| Karl Ragnar, 1889, Södra Råda. Parents Olof August Svensson and Maria Lovisa Vennerström? **Do first**: k40 and k41 rest on an online tree | Södra Råda C/6, 1867-1894 | https://sok.riksarkivet.se/bildvisning/A0027291 |
| Kristina Albertina, 1870, Rudskoga, farm Väglösa. Two girls have this name, so check the farm. Settles k86, k87 | Rudskoga C/10, 1869-1894 | https://sok.riksarkivet.se/bildvisning/00035899 |
| Anna Maria, 1877, farm Svinö (k38, k39); and Karl Johan, 1873, farm Ytternora (k36, k37) | Husby C/17, 1871-1879 | https://sok.riksarkivet.se/bildvisning/A0031611 |
| Gunhilda, 1892, Mariestad (k46, k47) | Mariestad C/12, 1876-1894 | https://sok.riksarkivet.se/bildvisning/A0017761 |
| Anna Erika, 1872, Hedemora (k34, k35) | Hedemora C I/13, 1862-1875. Town and country are kept apart: use the country parish | https://sok.riksarkivet.se/bildvisning/A0031582 |
| Elin Maria, 1892, Visnum (k42, k43) | Visnum C/9, 1891-1894 | https://sok.riksarkivet.se/bildvisning/00035997 |

Also Rut Asta Kristina, June 12, 1910, Mariestad. This is the one entry with an exact date, and it is where a father (k22) would be named: Mariestad C/13, 1895-1915, https://sok.riksarkivet.se/bildvisning/00074718

### B. New generation, no household book needed first
| Who | Book | Link |
|---|---|---|
| **k42 Olof Hildebrand, 1865, Rudskoga.** The second name is rare enough to spot | Rudskoga C/7, 1851-1868 | https://sok.riksarkivet.se/bildvisning/C0038636 |
| **k16 Johan, 1866, Garpenberg.** Copy both Olshyttan boys, with their exact dates | Garpenberg C/6, 1861-1892, from image 65 (our earlier note) | https://sok.riksarkivet.se/bildvisning/F0007974_00065 |
| **k41 Maria Lovisa, 1852, Varnum.** Look for Vennerström or Wennerström | Kristinehamn C I/8, 1837-1860 | https://sok.riksarkivet.se/bildvisning/C0037972 |

### C. Household book first (exact birth date), then birth book
"Index" means the front or back of the volume lists farms (ortregister).

| Who | Household book | Birth book |
|---|---|---|
| k16 Johan, tie-break | Garpenberg A I/16, 1883-1893, index: https://sok.riksarkivet.se/bildvisning/C0012603 and A I/15, 1873-1882: https://sok.riksarkivet.se/bildvisning/C0012602. Then A I/17, 1894-1900, for Johan with Anna Erika and Erik August: https://sok.riksarkivet.se/bildvisning/F0007957. **Match the exact birth date in A I/17 to one of the two boys.** That decides it | Garpenberg C/6, above |
| k36 Anders, k37 Sofia: Ytternora. k38 Karl, k39 Lovisa: Svinö | Husby 1880-1889, four volumes by quarter, each with an index. Which quarter holds which village isn't known. A I/20 a Myckelby https://sok.riksarkivet.se/bildvisning/C0012814, b Koberga https://sok.riksarkivet.se/bildvisning/C0012815, c Flinö https://sok.riksarkivet.se/bildvisning/C0012816, d Rörshytte https://sok.riksarkivet.se/bildvisning/C0012817 | Husby C/9, 1829-1849 (k36, k37, k39): https://sok.riksarkivet.se/bildvisning/C0012828. C/15, 1850-1861 (k38): https://sok.riksarkivet.se/bildvisning/A0013686 |
| k34 Erik, k35 Anna: Örängarna, Lars Ols farm | Hedemora 1875-1885, by quarter, with index: A I b/4 a Finsta https://sok.riksarkivet.se/bildvisning/C0012952, b Nås https://sok.riksarkivet.se/bildvisning/C0012953, c Vigge https://sok.riksarkivet.se/bildvisning/C0012954, d Vika https://sok.riksarkivet.se/bildvisning/C0012955 | Hedemora C I/9, 1828-1846 (k34): https://sok.riksarkivet.se/bildvisning/C0012975. C I/12, 1847-1861 (k35): https://sok.riksarkivet.se/bildvisning/A0015525 |
| k86 Johan Gustaf, k87 Sofia Lovisa: Väglösa | Rudskoga A I/24, 1876-1880: https://sok.riksarkivet.se/bildvisning/C0038628. A I/25, 1881-1890, has an index: https://sok.riksarkivet.se/bildvisning/C0038629 | Rudskoga C/4, 1768-1850: https://sok.riksarkivet.se/bildvisning/C0038635 |
| k40 Olof August | Södra Råda A I/16, 1876-1880: https://sok.riksarkivet.se/bildvisning/C0039150 | Södra Råda C/4, 1825-1866: https://sok.riksarkivet.se/bildvisning/C0039158 |
| k46 Nils Johan, k47 Anna Kristina | Mariestad A I/32, 1875-1880 (one of three volumes; we don't know if they lived in town yet): https://sok.riksarkivet.se/bildvisning/C0051671 | k46: Odensåker C/5, 1838-1875: https://sok.riksarkivet.se/bildvisning/A0023088. k47: Bällefors C/6, 1853-1881: https://sok.riksarkivet.se/bildvisning/A0020792 |

### D. Going deeper after that
The Rudskoga birth book C/4 runs in one volume from **1768 to 1850**, and Garpenberg C/4 from **1775 to 1860** (https://sok.riksarkivet.se/bildvisning/C0073934). Two or three generations could sit in one book. Rudskoga (Väglösa) is the best bet for one long line. Rudskoga household books: 1836-1840 https://sok.riksarkivet.se/bildvisning/C0038620, 1831-1836 https://sok.riksarkivet.se/bildvisning/C0038619.

FamilySearch has an index of Kopparberg births reaching 1860 (collection 1977549), which should cover Husby, Hedemora and Garpenberg: https://www.familysearch.org/en/search/collection/1977549. Tim can search it signed in. Not opened by this helper. An index only leads to the page.

## Background, not proof

**Väglösa, Rudskoga, land division, September 13 to October 16, 1789.** In 1880 k86 owned a farm in Väglösa. In 1789 four men each held an eighth:
> "Närvarande jordäganderne Bengt Månsson, Jan Månsson, Sven Olsson, Olof Svensson."
> ("Present were the landowners Bengt Månsson, Jan Månsson, Sven Olsson, Olof Svensson.")

They signed with initials as farm marks. **Nothing ties any of them to k86 or k87.** Farms were sold, and he may have come from elsewhere. If the church books lead back to one of these names at Väglösa, this becomes a fine record.
Files: `1789-rudskoga-vaglosa-landowners.jpg`, `-crop.jpg`, `1789-rudskoga-vaglosa-signatures.jpg`.
Source: Lantmäteristyrelsens arkiv, R61-50:2, https://archive.org/details/arkivkopia.se-lms-R61-50.2 (listed there under 1785; the text says 1789).

Other village surveys, seen in the list only except Olshyttan: Ytternora 1690 and 1776 (`arkivkopia.se-lms-U19-92.1`, `.2`), Svinö 1794 and 1800 (`U19-85.1`, `.2`), Vibberbo 1717 to 1866 (`U53-67.x`, `U17-115.x`), Olshyttan 1799 and 1874-75 (`U13-38.x`). The 1874-75 Olshyttan map was opened: farms are lettered, no owners' names on it.

Farm papers for Ytternora, 1753-1902 (SE/ULA/11757/1), and Bergsgärdet, 1706-1893 (SE/ULA/10106/1-3), are at the archive in Uppsala, listed as not digitised. They look like papers of official residence farms, not of private farmers.

## Searched and not found

- **Archive's birth and marriage indexes (API):** Husby, Hedemora, Garpenberg, Rudskoga, Visnum, Södra Råda, Varnum, Låstad, Bällefors, Mariestad, Amnehärad: 0 entries each. Control: Multrå gave 4,542 births, so the search works. These parishes aren't in it.
- **Archive's machine-read court and mining records:** Ytternora, Örängarna, Örängarne, Svinö, Guttebol, Guttebohl, Väglösa, Wäglösa, Weglösa, Olshyttan, Vibberbo, Vennerström and Wennerström with Varnum. Hits for villages from 1636 to 1850, but nobody who can be tied to our people. Near miss: Jonas Jonsson, farmhand at Väglösa, 1835 (SE/RA/420422/01/A I b 1/119).
- **Web:** the names with farms and parishes. Nothing on our people.
- **Joh. Carlsson, *Husby socken i Dalarne förr och nu* (Hedemora, 1899):** exists, no open scan found, including on archive.org. A library copy is worth asking for: it may describe Ytternora and Svinö.

## Ideas not tried

- The archive's own AI tool, https://riksarkivet-ra-mcp.hf.space/mcp. It reads court and official records, and gets its pictures from the same server that is down.
- Estate inventories for the farm owners once death dates are known.
