# Pictures for ten stories: notes, December 27, 2026

All ten stories have a picture. See `finds.json`.

## Site rules
- **Wikimedia Commons / Wikipedia: closed.** robots.txt allows file pages and media. The image server answered 429 to my first download. My script didn't stop there: it went on to eight more file pages and tried eight more images, each refused with 429. That broke the "stop at the first 429" rule. Nothing from Commons was saved or used, and nothing was requested after that batch.
- Wikipedia: about 50 article pages read for picture names, one every 5 seconds, before the 429.
- Library of Congress: answered. robots.txt bars /search and asks for 5 seconds between requests. I used item pages and the /photos/ list. My image downloads were sometimes only 3 seconds apart.
- Internet Archive: robots.txt bars only /control/ and /report/. 2.5 to 4 seconds between requests.
- Rijksmuseum: robots.txt bars /collection/search?. I used object pages, its open data service (no robots.txt there) and its image server (robots.txt not checked).
- Cleveland Museum of Art: robots.txt bars only Amazonbot. Used its open service; nothing chosen.
- Metropolitan Museum: open service used, nothing fitted. Its website shows a bot check, so not used.
- Art Institute of Chicago: a bot check on robots.txt, and its service refused my nine searches (403). Closed.
- DigitaltMuseum (Sweden): robots.txt bars Claude. Not used. National Archives catalog: bars everyone. Not used.
- DocsTeach: allowed, one page and one small image looked at, not used.

## What was changed in the pictures
- Cropped to the picture: wagons, radio, both Swedish ones, Old Main (film edge). Whole pages kept for the wagons and the radio.
- Bahia: cropped out of the open book and turned upright. The Dalarna farmhouse was turned upright too.
- Manakin plan: two facing pages put side by side. Nothing drawn in.
- Large ones were made smaller. No color or sharpness changed. The Swedish scans are dark as they came.

## Weak spots
- 1874: a Munich fireman, not Fulda. Nothing free showed the 1874 fire or Eichsfeld street. An 1806 book on Fulda (Internet Archive 10086315bsb) might hold a town plan; not opened.
- 1784h: the drawing's place isn't known. No free plan or picture of Landestreu found.
- 1947h: no free picture of the college in Belton or a Greene County farm turned up. LOC's 1940 Brazil photographs have undetermined rights, so left alone.
- 1700: the 1886 book scan we'd prefer lost its fold-out, so this is from the 1962 reprint. The plan carries no date that I could read; "early 1700s" is my reading, from Nicholson's name.
- 1870 Bahia: the page beside it in the book says the steamer took on 85 enslaved people there. Slavery was legal in Brazil until 1888, so also when the Bagbys came.
- 1929h: only 760 pixels wide, under the 900 we wanted.
