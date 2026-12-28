# Putting this on the web, and backing it up

## Keep two repositories

1. **family-tree, private.** This folder: data, scans, research, scripts. It is your backup and your history.
2. **A second one, public,** holding only the finished `site/` folder after the checks below. Anyone can see a public repository, all of its history included. So never make this one public, even for a minute.

## Back it up

The folder already has a git history on this computer. To copy it to GitHub, make an empty **private** repository there, then:

```
git remote add origin <address GitHub shows you>
git push -u origin main
```

`private/`, `site/` and any GEDCOM are not in git. `site/` can be rebuilt. **Copy `private/` to another drive yourself.**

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
- [ ] `ancestry-records.csv` and `evidence-log.csv`: leave them out unless wanted

Make the public copy with a script that removes these on every build, not by hand. Search the finished folder for each removed name before uploading.

## GitHub Pages

A plain folder of files works, and `site/` is one. The published site can be up to 1 GB, and ours is about 200 MB. On a free account the repository must be public. A Pages site is public on the internet even when its repository is private. Add an empty file called `.nojekyll`.

## The Claude artifact

The copy at claude.ai is public to anyone with the link and is not updated from this folder. Once the new site is live, delete or unshare the old one so there aren't two versions.
