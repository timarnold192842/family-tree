#!/bin/sh
# Rebuild everything into site/.  PACK=1 sh scripts/build.sh makes the bundled version for a Claude artifact
cd "$(dirname "$0")/.." || exit 1
[ -x .venv/bin/python ] && PYTHON=.venv/bin/python
${PYTHON:-python3} scripts/build.py && ${PYTHON:-python3} scripts/source_cards.py && ${PYTHON:-python3} scripts/build_app.py && cp src/app.html site/index.html && cp src/app.css src/app.js src/tree.js src/basemap.js src/places.js src/atlas.css src/fonts.css site/ && rm -f site/atlas.js site/leaflet.js && ${PYTHON:-python3} scripts/export_llm.py
