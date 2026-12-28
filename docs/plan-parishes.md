# Plan: parishes on the map, and faith in the circle

Asked for by Tim, December 27, 2026: "add all parishes we know of and who went therein the places section, with images if available. Denomination (Catholic, Lutheran, etc.) also useful (and to color circle by!)"

## data/parishes.json
A list, one entry per church or parish:
```json
{"id":"fulda-dom","name":"Cathedral parish of St. Salvator, Fulda","short":"Fulda Cathedral","place":"Fulda, Hesse, Germany","lat":50.5541,"lon":9.6718,"precision":"church","faith":"catholic","note":"One or two plain sentences: what it is, what stands there now.","image":"id of a picture in capture/period, or empty","books":[{"name":"Baptisms 1784 to 1813","where":"Matricula","url":"https://...","read":"part"}],
 "people":[{"id":"226","what":"baptized","date":"1783-02-10","sure":"proven","source":"K"}]}
```
- `precision`: `church` when the pin is on the building, `town` when we only know the place. `faith`: one of the ids below. `what`: `baptized`, `confirmed`, `married`, `buried from`, `member`, `had a child baptized`, `family book`. `sure`: `proven`, `probable`, `possible`. `source`: a key in `Q`. Dates may be a year, or empty.
- `read` for a church book is `all`, `part`, `typed copy`, `index` or `no`.
- `note` on a person's line is a sentence about what the record does and doesn't say. An empty `faith` (`""`) on a person's line means it doesn't show what they believed, like a grave beside a church, so it gives no color. `possible` can mean we don't know which church, even when a record states the religion. It gives a color when no surer entry does.
- **Only what a record says.** Living in a village isn't membership. A marriage or baptism puts somebody in a parish; a birth in a country doesn't. A tree-only parish is `possible`.
- Living people are left out: nobody who isn't already on the tree with a death or a birth more than 110 years ago.

## Faith
| id | Shown as |
|---|---|
| catholic | Catholic |
| lutheran | Lutheran |
| united | Protestant (Prussian or other union) |
| evangelical | Protestant, kind not known (German "evangelisch") |
| reformed | Reformed (Calvinist, Huguenot) |
| anglican | Church of England or Episcopal |
| swedish | Church of Sweden (Lutheran) |
| methodist | Methodist |
| baptist | Baptist |
| other | Another church |

A person's faith comes from the parish records they're in, worked out when the site is built: baptism first, then marriage, then the rest. If two disagree, show the one closest to birth and say in the panel that there were two. No record, no color. Don't fill in a faith from parents, a country or a surname.

## The view
A new tab in Places beside Places, Journeys, Land and Burials: **Parishes**. It works like Burials: one marker for each parish with the number of our people, groups when they're close together, a panel with the picture, the faith, the note, who was there and why (with date, how sure, and the source), and which church books exist and whether we've read them. It follows the family switches and the years slider. On a person's page, a line for each parish that opens it on the map. Uncertain ones look different from sure ones.
In the circle: **Color by, Faith.**
