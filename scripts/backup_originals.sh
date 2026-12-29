#!/bin/sh
# Send Tim's original uploads (private/originals and research/inbox) to the private GitHub repository,
# as downloads on the release "originals". Files already there with the same size are skipped.
# Left out: a 1967 newspaper page that prints strangers' Social Security numbers, and any GEDCOM.
set -e
cd "$(dirname "$0")/.."
R=timarnold192842/family-tree
[ "$(gh repo view $R --json visibility -q .visibility)" = PRIVATE ] || { echo "The repository is not private. Stopping."; exit 1; }
gh release view originals -R $R >/dev/null 2>&1 || gh release create originals -R $R --target main --title "Original uploads" --notes "Everything Tim uploaded, as it came. A copy of private/originals and research/inbox."
gh release view originals -R $R --json assets -q '.assets[]|"\(.name) \(.size)"' > "${TMPDIR:-/tmp}/there.txt"
for f in private/originals/* research/inbox/*; do
  [ -f "$f" ] || continue
  case "$f" in *Chattanooga_News-Free_Press_1967-12-31_1.pdf|*.ged|*.gedcom|*/README.md) continue;; esac
  n=$(basename "$f" | sed 's/[^A-Za-z0-9._-]/./g; s/\.\.*/./g'); s=$(wc -c < "$f" | tr -d ' ')
  grep -qxF "$n $s" "${TMPDIR:-/tmp}/there.txt" && continue
  mkdir -p "${TMPDIR:-/tmp}/up"; cp "$f" "${TMPDIR:-/tmp}/up/$n"
  gh release upload originals "${TMPDIR:-/tmp}/up/$n" -R $R --clobber && echo "sent $n"; rm "${TMPDIR:-/tmp}/up/$n"
done
