# Two Frankfurt birth entries that would settle 56 people

```yaml
goal: Get the birth entries of Tim's great-grandparents. Each should name both parents.
why:
  Hermine Marx: 18 people rest on her parents, a link that is only "possible"
  Friedrich Fischer: 38 people rest on his father, a link that is "probable"

target_1:
  child: Hermine Elisabeth Marx
  born: 1901-10-24            # from an online tree
  place: Frankfurt am Main    # likely, not confirmed. Her parents married there four months earlier
  expected_father: Georg Jacob Marx, merchant (Kaufmann), born 1876-08-09
  expected_mother: Ernestine Krebs, born 1882-12-23
  parents_married: 1901-06-29, Frankfurt I, no. 1283
target_2:
  child: Friedrich Adolf Karl Fischer
  born: 1902-03-09
  place: Frankfurt am Main    # likely, not confirmed
  expected_father: Alexander Wilhelm Fischer (signed Wilhelm), railway brakeman, born Fulda 1868-09-02
  expected_mother: Barbara Elisabeth Daube, born Oberstoppel 1867-07-30
  parents_married: 1892-08-05, Frankfurt I, no. 1085

step_1_look_online_free:
  who: Tim, by hand. The image site bars automated visits
  site: https://arcinsys.hessen.de/arcinsys/start
  path: Navigator > Staatsarchive > Hessisches Staatsarchiv Marburg > H Personenstandsarchiv Hessen > HStAM 903 Frankfurt > 2 Standesbücher und Personenstandshauptregister
  expect: Online births stop at 1898 (city archive) or 1900 (state archive). Births to 1910 are being added, to be done about 2027, so 1901 and 1902 may appear
  if_there:
    - Open the name index (Namensverzeichnis) for 1901, then 1902. Start with Standesamt Mitte or Standesamt I, then II, III, IV and Bornheim
    - Look under M for Marx, Hermine and F for Fischer, Friedrich. Note the office and the entry number
    - Open the birth register (Geburtenbuch) for that office and number. Use "In DFG-Viewer öffnen" for a sharper picture
    - Also check late 1901 to early 1902 for births entered late

step_2_order_by_email:
  who: Tim
  office: Institut für Stadtgeschichte Frankfurt, Münzgasse 9, 60311 Frankfurt am Main
  email: info.amt47@stadt-frankfurt.de
  holds: birth entries 1851 to 1915, by its own guide of February 2026
  cost: 10 euros per 10 minutes or part of it, 3 euros to certify, plus copies and postage. Owed even if nothing is found. They send an invoice first
  needs: your name, postal address, phone, email, purpose, a promise to pay, the entry wanted

don't_bother:
  - The 1925 marriage of Friedrich and Hermine. Prussian marriage entries stopped naming parents in 1920

when_it_comes:
  save_to: research/inbox/
  read: child's name, date, office, entry number; father's name, trade, religion, address; mother's name and maiden name; who reported the birth; every note in the margin
  proves_it_if: both parents' names match, plus one more detail such as trade or address
  watch_for: a mother with no father named, or a later margin note about him
```

## The letter, for Tim to check and send

Betreff: Geburtseinträge 1901 und 1902 – Familienforschung

Sehr geehrte Damen und Herren,

für meine private Familienforschung bitte ich um Kopien (gern als Scan per E-Mail) von zwei Geburtseinträgen. Es handelt sich um meine Urgroßeltern:

1. Hermine Elisabeth Marx, geboren am 24. Oktober 1901, vermutlich in Frankfurt am Main. Eltern vermutlich: Georg Jacob Marx, Kaufmann, und Ernestine geb. Krebs (Heirat Standesamt Frankfurt I, 29. Juni 1901, Nr. 1283).
2. Friedrich Adolf Karl Fischer, geboren am 9. März 1902, vermutlich in Frankfurt am Main. Eltern vermutlich: Alexander Wilhelm Fischer und Barbara Elisabeth geb. Daube (Heirat Standesamt Frankfurt I, 5. August 1892, Nr. 1085).

Das Standesamt und die Registernummern sind mir nicht bekannt. Bitte kopieren Sie den vollständigen Eintrag mit allen Randvermerken. Eine Beglaubigung ist nicht nötig.

Die anfallenden Gebühren übernehme ich. Sollte die Suche mehr als [50] Euro kosten, bitte ich vorher um eine kurze Nachricht.

Mit freundlichen Grüßen
[Name]
[Postanschrift]
[Telefon]
[E-Mail]

**In English:** For my private family research I'd like copies, by email if possible, of two birth entries, my great-grandparents'. It gives their dates, their parents as we have them, and the parents' marriage entries. I don't know the registry office or entry numbers. Please copy the whole entry with all margin notes. No certification needed. I will pay the fees. If it would cost more than [50] euros, please tell me first.

Sources: the archive's guides "Civil Status Records at the ISG" (February 2026) and "Online Search in the Frankfurt Civil Status Records" (October 2026); Hessisches Landesarchiv, "Personenstandsarchiv" (January 2026).
