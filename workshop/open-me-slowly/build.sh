#!/bin/bash
# bash build.sh : bundles main.js, art.js and three.js into ../../open-me-slowly/main.js. Needs npm.
cd "$(dirname "$0")"; B=${TMPDIR:-/tmp}/box; mkdir -p $B; cd $B; [ -d node_modules/three ] || (npm init -y >/dev/null; npm i three@0.188.0 esbuild >/dev/null)
cp "$OLDPWD"/{main,art}.js $B/ && npx esbuild main.js --bundle --minify --format=iife --target=es2020 --legal-comments=eof --outfile="$OLDPWD/../../open-me-slowly/main.js"
