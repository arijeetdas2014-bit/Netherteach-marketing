#!/bin/sh
# Builds the site and adds the finished files as a new commit on the `live` branch,
# which Hostinger pulls. History is kept, so the server can always fast-forward.
set -e
repo=$(pwd)
remote=$(git remote get-url origin)
node build.mjs
tmp=$(mktemp -d)
git clone -q --branch live --single-branch "$remote" "$tmp" 2>/dev/null || { git -C "$tmp" init -q -b live; }
find "$tmp" -mindepth 1 -maxdepth 1 ! -name .git -exec rm -rf {} +
cp -r ./*.html blog for vs help features numbers assets sitemap.xml robots.txt llms.txt b4d81709f92183f143295e65e376c6f1.txt .htaccess contact.php subscribe.php reviews.php "$tmp"/
[ -f favicon.ico ] && cp favicon.ico "$tmp"/
cd "$tmp"
git add -A
if git diff --cached --quiet; then echo "Nothing changed."; else
  git commit -qm "Publish site from $(git -C "$repo" rev-parse --short HEAD)"
  git push -q "$remote" live
  echo "Pushed to the live branch."
fi
rm -rf "$tmp"
