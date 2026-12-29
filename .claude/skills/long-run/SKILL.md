---
name: long-run
description: Work through the family-history research queue unattended for hours, verifying every find twice, and leave Tim a report. Use when Tim says "long run", "overnight run", "work the queue" or gives a task to do while he is away.
---

# Long run

Tim is away. Don't stop to ask. Finish a job, check it, save it, take the next. `AGENTS.md` still applies in full.

Starting this skill is Tim's yes to: a local branch, commits on it, pushing that branch to the private backup (`origin`), and one helper agent per find for the second reading. It is **not** a yes to push anywhere else, publish, email, sign up, pay, accept terms or solve a human check.

## Start

1. Note the time and the time limit Tim gave (3 hours if none).
2. If the working tree has changes that aren't yours, leave them alone and never commit them.
3. Make the branch `run/YYYY-MM-DD-topic`, and the folder `research/runs/YYYY-MM-DD-topic/` with `log.md`, `findings.jsonl`, `needs-tim.md`.
4. If the folder is already there, read `log.md` and carry on from the last line.
5. Read `research/queue.md` and anything new in `research/inbox/`. The inbox comes first.

## Where you may go alone

| Go ahead, slowly | How |
|---|---|
| Scans already in this project | No limit. The best use of a long run |
| Library of Congress, Chronicling America | Their API. Under 20 requests a minute |
| Internet Archive | Their API, with a plain user agent that names the tool, never Tim |
| Other open sites | Read the site's terms first. Write what they say in `log.md` |

**Not alone:** Matricula (its terms ban AI agents by name), Archion (bans automated reading), FamilySearch (bans scraping and bulk downloads), Ancestry and Find a Grave (they refuse automated visits). Put these in `needs-tim.md` with the exact link, book, page or image number, and the words to look for. Then take the next job.

A block, a CAPTCHA or "too many requests" ends that site for the run. Don't try another way in.

## One job

1. **Write the question** in `log.md`, and what record would answer it.
2. **Check it isn't done.** Search `FAMILY-HISTORY-FOR-LLM.md` and the "Ruled out" part of the plan.
3. **Search.** At least three spellings, and the place's older names. Before writing "not found", run the same search for something you know is there. If that fails too, the search is broken, not the record missing.
4. **First reading.** Save the image. Read it at full size, zoomed in, line by line. Write the words, then the fields.
5. **Second reading, blind.** Give a fresh helper agent only the image path and "Copy out what this says, line by line, and fill in these fields. Mark what you can't read." Don't tell it the name you hope for, your reading or the family.
6. **Compare.** If a name, date, age or relationship differs, look again. If it still differs, both readings go in the note and the grade drops to possible or lower.
7. **Argue against it.** Who else could this be? Name the best rival, and what rules them out.
8. **Add a line to `findings.jsonl`** and run `.venv/bin/python scripts/check_run.py research/runs/<folder>`. What fails doesn't go on the tree. Never bend a field to make it pass.
9. **Apply what passed** with `scripts/records.py` (see `docs/example-update.py`). Update notes, story, book, questions and plan, and `data/parishes.json` for any church or religion the record gives (it sets the Faith color). Then give every new or changed sentence about a person to a fresh helper with `.claude/agents/claim-checker.md` as its instructions, and fix what it finds before you commit.
10. **Build, test, look, commit** that one job. `sh scripts/build.sh`, then `scripts/test.py`. If it breaks and you can't mend it, undo your own change and log it.
11. One line in `log.md`: done, blocked or not found, and what comes next. Tick it in `research/queue.md`.

Two failed tries at a job is enough. But before giving up, try one new angle: a sibling, a neighbor, a witness, a will, a newspaper.

New leads go to the bottom of the queue, not into this job.

## A line in findings.jsonl

```json
{"id":"short-name","person":"24","claim":"One plain sentence.","link":["12","24"],"kind":"record","image":"research/runs/.../page.jpg","source":"Full citation","url":"https://...","read1":"The words","read2":"The blind helper's words","fields1":{"name":"","date":"","father":""},"fields2":{"name":"","date":"","father":""},"relation_words":"the exact words that state the relationship","matches":["spouse","place"],"rival":"Who else it could be, and why not","grade":4,"second_source":""}
```

`link` is child, then parent. `kind` is `record`, `index`, `print` or `tree`. A search with no result is `{"id":"","not_found":"what","where":"","spellings":[],"control":"the known record the same search did find"}`.

A matching pair of readings by two agents is not proof. They can make the same mistake. Hard handwriting goes in `needs-tim.md` for a person to check. Only Tim sets `CK`.

## Finish

Stop at the time limit, or when every job left needs Tim. Write `report.md` in the run folder:

1. **What changed on the tree:** person, old grade, new grade, and the record, with a link to the image.
2. **What turned out wrong.** This matters as much.
3. **Looked for and not found.**
4. **Needs Tim:** at most ten, best first, each with a link and what to look for.
5. **Not sure about.**

Then tell Tim the same in a few plain lines, with the branch name. Don't merge it.
