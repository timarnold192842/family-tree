# Transcribing every record

Started December 27, 2026, because Tim asked for the whole text of every document. `todo.json` is the list of the 243 that had only a summary.

- One file per record in `texts/`, named for the document id. First the full text as written. Then, if it isn't in English, a line with only `=== ENGLISH` and the translation. Then, if anything is doubtful, a line with only `=== UNSURE` and a sentence or two.
- `[?]` after a doubtful word, `[...]` where something can't be read. Clerk's spelling is kept. Say in square brackets what the form asks when only the answer is written.
- **Never leave a mark or word out without saying so.** On December 27 a "defl." beside three women's names was dropped because it couldn't be read. It meant a child born outside marriage.
- Census pages: the headings, then only our household and any neighbors who matter to us, line by line.
- Read from the image, not from old notes. Old notes in `research/` are the second reading: compare, and settle any difference on the image.
- Black out no text except a Social Security number, which is never written down.
- Newspaper pieces from 1931 on may be in copyright. Keep our own summary, and don't copy them out. The rule is in AGENTS.md.
- `python merge.py` puts the texts into records.json and sources.json. It can be run again and again.
- `insights.md` collects what each page tells us about the family that we didn't have.
