#!/bin/sh
# Builds the site and pushes only the finished files to the `live` branch, which Hostinger deploys.
set -e
node build.mjs
tmp=$(mktemp -d)
cp -r index.html pricing.html contact.html 404.html blog assets sitemap.xml robots.txt llms.txt .htaccess contact.php "$tmp"/
[ -f favicon.ico ] && cp favicon.ico "$tmp"/
cd "$tmp"
git init -q -b live
git add -A
git commit -qm "Publish site from $(cd - >/dev/null && git rev-parse --short HEAD)"
git push -f -q "$(cd - >/dev/null && git remote get-url origin)" live
rm -rf "$tmp"
echo "Pushed to the live branch."
