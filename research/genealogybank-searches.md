# GenealogyBank search list

```yaml
purpose: Find obituaries and notices that name relatives and so prove links in a family tree.
site: https://www.genealogybank.com
made: 2026-12-26

rules_for_the_llm:
  - Tim runs the searches and saves the pages. The site's robots.txt closes /search/ to automated tools and it refused an automated visit. You plan searches and read what Tim saves.
  - Read the page image, not the site's typed text. Copy the notice word for word, with doubtful letters marked [?].
  - Same name is not same person. Match two more details (spouse, place, age, address, children).
  - Dates marked "tree" come from an online tree and may be wrong. Widen the search if nothing turns up.
  - An obituary is a family's memory. Alone it makes a parent "probable", not "proven".
  - Report what it says about parents, maiden names, siblings, children, birthplace, church and burial.
  - Never copy out a Social Security number. Don't research living people named as survivors.
  - Not found counts only if that paper and date are in the collection. Check the coverage first.
  - Coverage is confirmed only for some Chattanooga papers. Every other paper below is a guess.

how_to_search:
  - Last name plus one rare word (spouse, town, cemetery) and a date range. Leave the first name out on the second try.
  - Married women are often "Mrs. <husband's name>".
  - Start on the death date and go 10 days on. Try "card of thanks" for 3 weeks after.
  - If the typed text is bad, open the paper by date and read the death notices.

save_as: research/newspapers/YYYY-MM-DD-paper-pN-surname.pdf   # whole page, not only the clipping

tier_1:   # each could settle an open question
  - id: 1
    who: Mrs. Homer Lee (Mary Lou Countryman Lee)
    died: 1936-12-27, Rising Fawn, Dade County, Georgia
    papers: [Chattanooga Times, Chattanooga News, Chattanooga Free Press]
    dates: 1936-12-27 to 1937-01-05
    search: ["Mrs. Homer Lee", "Lee + Rising Fawn", "Countryman"]
    question: Is Robert, 19, listed as her son? His own death certificate says his mother was Mary Farr.
    why_first: It decides whether the Countryman, Crow and Yarbrough lines are Kelly's at all.
  - id: 2
    who: Edward G. Powell
    died: 1941-04, Rising Fawn, Georgia, aged 58
    papers: [Chattanooga Daily Times]
    dates: 1941-04-22 page 7 (from a library index), then 1941-04-20 to 04-25 in other papers
    search: ["Powell + Rising Fawn", "E. G. Powell", "Ed Powell"]
    question: Who were his parents? Pete S. Powell, and Mary or May? Are Cricket, Charles, Hattie, Effie, Thomas or Bertha named?
  - id: 3
    who: Mallie Lee (Mollie Lucille Lee, Mrs. Robert O. Lee Sr., born Powell)
    died: 1997-12-23, Hamilton County, Tennessee
    papers: [Chattanooga Free Press, Chattanooga Times]
    dates: 1997-12-24 to 1997-12-28
    search: ["Lee + Mollie", "Lee + Mallie", "Lee + Powell + Sulphur Springs"]
    question: Are her parents, Edward and Callie Powell, named?
  - id: 4
    who: Homer Eugene Lee
    died: 1985-01-19, last known at Head River, Georgia
    papers: [Chattanooga Times, Chattanooga News-Free Press]
    dates: 1985-01-19 to 1985-01-25
    search: ["Homer Lee", "Homer E. Lee", "Lee + Head River"]
    question: Are his parents, John Lee and Celia Posey, named? Is there a second wife, perhaps born Farr?
  - id: 5
    who: Callie Powell (born Slaton), widow of Edward
    died: 1988-11-26, aged about 100
    papers: [Chattanooga Times, Chattanooga News-Free Press]
    dates: 1988-11-26 to 1988-12-02. Also a 100th birthday item, November 1988
    search: ["Callie Powell", "Powell + Slaton"]
    question: Her parents (John C. and Laura Slaton), her mother's maiden name (Guinn?), and Mallie as a daughter.
  - id: 6
    who: Laura L. Slaton (maiden name perhaps Guinn), mother of Callie
    died: after 1950. Born January 1861, so she may have reached 90 or more
    papers: [Chattanooga Times, Chattanooga News-Free Press]
    dates: 1950 to 1962
    search: ["Mrs. Laura Slaton", "Slaton + Rising Fawn", "Slaton + oldest"]
    question: Her maiden name.
  - id: 7
    who: Ernest Erwin Grigg
    died: 1979-08-03 (tree), Bay City area, Michigan, aged 102 or 103
    papers: [Bay City Times, Saginaw News]
    dates: 1979-08-03 to 08-10. Also 100th birthday items, 1976 and 1977
    search: ["Ernest Grigg", "Grigg + 100"]
    question: Are his parents, William Grigg and Martha Erwin, and his daughter Mabel Arndt named?
  - id: 8
    who: Mabel Arndt (born Grigg)
    died: 1972-05-08 (tree), Bay City
    papers: [Bay City Times, Saginaw News]
    dates: 1972-05-08 to 05-14
    search: ["Mrs. Arthur Arndt", "Mabel Arndt", "Arndt + Grigg"]
    question: Her father, Ernest Grigg, was still living. Is he named?
  - id: 9
    who: Arthur W. Arndt
    died: 1979-12-28 (tree), Bay City
    papers: [Bay City Times, Saginaw News]
    dates: 1979-12-28 to 1980-01-04
    search: ["Arthur Arndt", "Arthur W. Arndt"]
    question: His parents, Carl Arndt and Florentine Zoellman.

tier_2:   # strong support for links that are only possible or probable
  - {id: 10, who: "Alma Arnold (born Draves)", died: "1981-12-11 (tree)", papers: [Bay City Times], search: ["Alma Arnold", "Arnold + Draves"], question: "Her parents, Herman Draves and Matilda Pomerening."}
  - {id: 11, who: "Herman F. Draves", died: "1955-02-24 (tree)", papers: [Bay City Times], search: ["Herman Draves"], question: "Is Alma Arnold a daughter? Is Henry Draves a brother? The tree once mixed the two men up."}
  - {id: 12, who: "Matilda Draves (born Pomerening)", died: "1963-03-26 (tree), aged 95", papers: [Bay City Times, Midland Daily News], search: ["Mrs. Herman Draves", "Matilda Draves"], question: "Her parents, August Pomerening and Wilhelmine Mueller."}
  - {id: 13, who: "John George Arnold, carpenter", died: "1937-08-09", papers: [Bay City Times], search: ["John G. Arnold", "Arnold + Monitor"], question: "His parents, John Michael Arnold and Maria Kolb. His son Norman, 5."}
  - {id: 14, who: "Wilhelm (William) Undeutsch", died: "1951-05-19 (tree), Hamilton, Ohio", papers: [Hamilton Journal-News, Cincinnati Enquirer], search: ["Undeutsch"], question: "Birthplace, parents, brothers and sisters. The name is rare, so search it alone, all years."}
  - {id: 15, who: "Theresa Boehm", died: "1962, Hamilton, Ohio", papers: [Hamilton Journal-News, Cincinnati Enquirer], search: ["Theresa Boehm", "Boehm + St. Stephen"], question: "Is Susanna (Undeutsch, later Swartz) a daughter? Is Marie Artner another?"}
  - {id: 16, who: "Theresa Fuchs 1961, Stephen Artner 1966, Marie Artner 1980, Susanna Swartz 1992-11-22", died: "Hamilton, Ohio", papers: [Hamilton Journal-News], search: ["Artner", "Fuchs + Boehm", "Swartz + Boehm"], question: "Who are named as sisters?"}
  - {id: 17, who: "Maude Stalvey (born Powell), Mallie's sister", died: "1942-06, aged 32", papers: [Chattanooga Times, Chattanooga News-Free Press], dates: "1942-06-10 to 06-20", search: ["Stalvey"], question: "Another list of the Powell family. We already have the Dade County Times version."}
  - {id: 18, who: "Robert Owen Lee Sr.", died: "1967-12-30, Chattanooga", papers: [Chattanooga Times], dates: "1967-12-31 to 1968-01-03", search: ["Robert Owen Lee", "Robert O. Lee", "county jail"], question: "A second account of his arrest and death. We already have both News-Free Press pieces."}
  - {id: 19, who: "Benjamin F. Butler and Mary Standard Butler", died: "1936-11-23, and 1936", papers: [Augusta Chronicle, Atlanta Constitution], search: ["Butler + Lincolnton", "B. F. Butler"], question: "Is Agnes, Mrs. J. L. Hillman of Mississippi, a daughter?"}
  - {id: 20, who: "Charles M. Hillman, and Virginia Green Hillman", died: "1935-07-25, and 1932-10-16, Neely, Mississippi", papers: [Mobile Register, Hattiesburg American, Jackson Clarion-Ledger], search: ["Hillman + Neely", "Hillman + Leakesville"], question: "Is Bud or Joseph a son?"}

surname_sweeps:   # no date limit
  - Undeutsch, all states
  - Annestrand, all states before 2018
  - Zoellman or Zoellmann, Michigan
  - Pomerening or Pommerening, Michigan
  - Kleinert, Michigan, before 1930. Birthplace of Frederick or Rosa?
  - Gerhaeuser, Gerhauser or Gerhaenser, Michigan
  - Plesdonath, Michigan. Relatives of Emma Kleinert Grigg, died 1908
  - Countryman, Georgia, before 1870
  - Yarbrough or Yarborough, Georgia and South Carolina, 1780 to 1870. Estates and land sales
  - Jaudon and Polhill, South Carolina and Georgia, before 1870

already_have:   # don't spend searches on these
  - Chattanooga News-Free Press 1967-12-31 p1 and 1968-01-02 p8 (Robert Lee)
  - Dade County Times, April to May 1941 and June 1942 (Powell, Stalvey)
  - Notice of Maria Arnold's death, 1951-09-29
  - J. M. Smith's obituary, Quinlan, Texas, 1951-03-11
  - Greene County Herald, 1920 (Hillman)

report_format:
  {id: , found: yes|no, paper: , date: , page: , file: , words: "", names_and_relationships: [], matches: [], conflicts: [], who_else_it_could_be: "", papers_and_dates_checked: []}
```
