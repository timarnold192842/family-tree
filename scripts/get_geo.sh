#!/bin/sh
# Border, river and coastline shapes (Natural Earth, public domain). Only needed to redraw the relief maps.
cd "$(dirname "$0")/../geo" || exit 1
for f in ne_10m_admin_0_boundary_lines_land ne_10m_admin_1_states_provinces_lines ne_10m_lakes ne_10m_land ne_10m_populated_places ne_10m_rivers_europe ne_10m_rivers_lake_centerlines ne_50m_land; do
  [ -f $f.json ] || curl -fsSL -o $f.json "https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/$f.geojson"
done
