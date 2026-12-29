# Putting this on the web, and backing it up

## The backup on GitHub

Since December 29, 2026 this folder is copied to a **private** repository, https://github.com/timarnold192842/family-tree. It names living people and holds pages we may not pass on, so never make it public, even for a minute: all of its history would show.

```
git push origin --all      # send new commits on every branch; agents do this after each commit
```

All the research scans are in git too, including ones we may read but not show; `research/NOT-TO-SHOW.md` lists those. Your original uploads (`private/originals` and `research/inbox`) are on the same repository's Releases page, as downloads:

```
sh scripts/backup_originals.sh   # sends any new ones
```

Backed up nowhere: any GEDCOM, and `inspiration/`. The untouched 1967 Chattanooga page, which prints Social Security numbers in a contest notice with no names, is on the Releases page by Tim's choice. Only the blacked-out copy may go on the site. `site/` can be rebuilt.

## The website, behind a passcode

`web/` holds it. It is a Cloudflare Worker on the free plan: `worker.js` shows a passcode page and serves nothing else, pictures included, until the passcode is right. A browser stays signed in for 60 days. Search engines are told to stay away.

It is at https://family-tree.tarnold.workers.dev. On December 29, 2026 Tim chose to put everything up as it is, living people and the Archion and Matricula scans included, and to share the passcode with family without doing the family check first. The list below is now for a copy without a passcode, or if Tim changes this.

A passcode keeps strangers out. It doesn't stop anyone who has it from passing it on or saving pages. Scans in `research/NOT-TO-SHOW.md` still never go up.

```
cd web && npm install
npx wrangler login                    # Tim, once, in the browser
npx wrangler secret put SESSION_KEY   # once: a long random string, from "openssl rand -hex 32"
npx wrangler secret put PASSCODE      # Tim types it. Four or more random words. Changing it signs everybody out
cd .. && sh web/publish.sh            # after every finished batch, by Tim's standing yes
```

`sh web/publish.sh copy` makes the copy without sending it. The copy leaves out the two spreadsheets. It does **not** take out living people. To try it here, put a PASSCODE and a SESSION_KEY in `web/.dev.vars` and run `npx wrangler dev` in `web/`.

## Before anything goes public

The site names living people. Decide each of these with the people concerned:

- [ ] **Simon Camber (`s1`), Ruth Camber (`r1`) and Elizabeth Camber, born Hillman (`h1`)**: remove their entries and birth dates from any public copy. They are in `CP`, `KD`, `HP`, `FD` and `E` in `data/family.json`, in source `ᙵ`, in the notes for `1`, `h2` and `h3`, in `FAMILY-HISTORY-FOR-LLM.md`, and written into `src/app.js` (`CORE`)
- [ ] Tim, Kelly, and everyone's living parents: names, dates, photos
- [ ] `k2`: Peter's dates and Thomas's birthday, and the two 1978 naturalization records
- [ ] `h6`, `h7`: birthdays of James and Dorothy Werstler, who may be living
- [ ] Bob Lee's second wife, who may be living: source Ф, the sentence in `k6`, the `rosa` footnote in the book
- [ ] `k3`, `k6`, `k7`, `k12`: a divorce, a birth and how someone died. Ask Kelly
- [ ] Houses in `data/land.json`: `palisades`, `bentmeadow`, `stoney`, `grasshollow` and their source `ᓺ`, because somebody living may still be there, and Peter (`k2`) in `tree`
- [ ] Sources `t`, `3`, `π`, `ρ`
- [ ] Portraits in `static/photos/` came from an online tree. Who owns them?
- [ ] Scans from FamilySearch, Ancestry and newspapers: check each site's terms for republishing
- [ ] Archion and Matricula pages: ask the archives, or show a card in the online copy instead of the page
- [ ] Records marked "may be living" or "before publishing" in `licence` in `records.json`
- [ ] `ancestry-records.csv` and `evidence-log.csv`: leave them out unless wanted

Make the public copy with a script that removes these on every build, not by hand. Search the finished folder for each removed name before uploading.

## The Claude artifact

The copy at claude.ai is public to anyone with the link and is not updated from this folder. Once the new site is live, delete or unshare the old one so there aren't two versions.
