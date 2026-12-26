# Log: checking the proven links

Started 2026-12-26 15:07. Limit 3 hours. Branch run/2026-12-26-proven-links.

- 15:07 Q1 started. 99 links graded proven; 14 already checked by Tim (CK), left alone. 85 to check.
- 133 scans copied under neutral names. The 82 that carry the links go to five helpers who don't know what we expect. Our first reading is the transcription already in the project; I settle every difference on the scan.
- Q3, Q4 and Q5 started alongside, on open sites only (Tim asked for this at the start of the run).
- English, wills and Hungarian readings are in (55 scans). Rule used for all: a certificate plus an independent record made in the person's lifetime can be proven. A certificate alone, a typed copy, or a household that states no relationship is probable.
- Lower to probable: 152 (typed 1777 list, two men of one name), 352 and 1408 (typed copies of the wills), h87 (one death certificate), k101 (no record names her as John's mother), h27 (1910 census gives relationship to the head only).
- Stays proven, but the reason is wrong or weak: 68 (the 1905 book gives no first name for Michael; the 1915 certificate does), k26 (the obituary index does not list Mallie; the 1920 census calls her daughter), h42 (the 1870 page reads "Jno W", not George), 32 and 33 (book, page 680, says so outright).
- Waiting: German A, German B with Swedish, Huguenots, newspapers, Luthers.
- 15:15 Q1 done. 85 links checked: 72 stay proven, 13 lowered to probable, 12 of the 72 got a corrected reason. Details in audit.csv, blind readings in blind-readings/. Build and tests pass.
- The worst error: seven Swedish links said a marriage extract "names" the parents. Those pages have no parents on them at all.
- Next: Q2, comparing our transcriptions with the blind readings.
- Q2, first part done. 76 transcriptions compared with a blind reading, 53 corrections or additions made (text-fixes-1 and -2, with my changes in overrides). The other 161 records have not been checked yet.
- Checking 45 links that may be graded too low: some reasons say "no record says" when we hold the marriage record.
- 13 links raised to proven (12 on the person's own birth or marriage record, 1 on a draft card plus census). All 13 pass check_run.py with a blind second reading. 18 other reasons corrected without changing the grade. Two raises I turned down: k50 and k51, because the certificate calls the father "Dock".
- Totals now: 99 proven, 162 probable, 91 possible, 56 unresolved.
- 15:35 Q3 done. New: the 1775 wills of John James Trabue and John James Dupuy, in print. h362 died in late 1775, not 1803, and was not the ensign. The researcher suggested proven for five links. I kept probable: we have printed copies, not the pages.
- Q6 done: the other 135 family records checked, 49 more fixes. In all, 225 records looked at and 102 fixes.
- 15:45 Q5 done. h46 to h23 now rests on two printed sources that say so. New record: the 1895 Jaudon biography. Added h190 Thomas Polhill (probable) and h191 Thirza Lawton (possible). No record found for Joseph Hill Luther's parents. The Samuel Luther claim was in print by 1872 but nobody gives the steps, so it stays off the tree.
- Library of Congress answered 503 to the Luther search. Newspapers there were not searched for them.
- 15:45 Started: Undeutsch before 1583, in the free Plauen journal.
- 15:55 Q4, partly. No obituary found. New: Bud Hillman's first wife, Carrie Harvison; his college and first school; a sheriff's notice of 1852. The Library of Congress server failed all afternoon, so Chronicling America counts as not searched. The Portal to Texas History bars this kind of program by name, so it was left alone.
- 16:15 Undeutsch before 1583: nothing earlier than 1539. Jena has a bot check, and SLUB Dresden bars this kind of program by name. Two best books still unread.
- Q7 and Q9 done: two pictures cropped again.
- Library of Congress search still failing at 16:10, but single items load. Sent one helper to the Greene County Herald by date.
- 16:55 Greene County Herald read by date, 1916 to 1922. Birth notice and death notice of February 1920 added. h16 stays probable: the paper prints C. H., not C. M.
- 17:00 Stopped before the limit. What is left in the queue is small (Q8, Q10, Q11, three newspaper pages) or needs Tim.
