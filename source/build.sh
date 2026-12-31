#!/usr/bin/env bash
# Rebuilds the pages into source/out/. The pages in the top folder are not touched.
# Usage: bash build.sh <version number>     (first: npm install, pip install -r requirements.txt)
set -euo pipefail
version=${1:?Give the version number, for example: bash build.sh 60}
here=$(cd "$(dirname "$0")" && pwd); work="$here/.work"; out="$here/out"
[ -d "$here/node_modules/gridstack" ] || { echo "Run npm install in source/ first."; exit 1; }
rm -rf "$work"; mkdir -p "$work" "$out"
cp -r "$here"/{dashboard,launch,midnight,shared} "$work"
ln -s "$here/node_modules" "$work/dashboard/node_modules"
ln -s ../shared "$work/dashboard/brand_src"

cd "$work/dashboard"                       # each step reads the page the step before it wrote
python3 mkfinal.py; python3 build_panel.py; python3 build_layout.py
for step in side mapfinal ticker cycle fly qr chat phone brand live load flip fresh bar; do python3 mk$step.py; done
python3 mkmenu.py "$version"
for step in logo lp last sheet chatsheet filter ping traffic demo ding avg chime parts pick mobile wide return front region; do python3 mk$step.py; done
python3 mktsheet.py region.html tsheet.html totals.csv; python3 mkaxis.py; python3 mkfirst.py; python3 mkinsight.py first.html insight.html; python3 mkvideo.py insight.html video.html; python3 mkplace.py video.html place.html; python3 mksites.py place.html sites.html; cp sites.html "$out/index.html"

cp "$work/shared/font.woff2" "$work/launch/"
cd "$work/launch"; python3 mklaunch.py ../shared "$out/launch.html"; python3 mklaunch.py ../shared "$out/launch-loop.html" loop

cd "$work/midnight"; cp ../launch/{three.iife.js,holo.json,font.woff2} .
python3 mkholo.py ../launch/holo.js holo.js; python3 mkshow.py ../shared "$out/celebrate.html"
rm -rf "$work"; echo "Done. New pages are in $out"
