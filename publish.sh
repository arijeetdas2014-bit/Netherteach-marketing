#!/bin/sh
# Builds the site and adds the finished files as a new commit on the `live` branch,
# which Hostinger pulls. History is kept, so the server can always fast-forward.
# WARNING (25 Dec 2026): `live` auto-deploys to the OLD misspelt domain's Hostinger site, not to
# nethertech.io (which serves `main`). See README before running this.
set -e
repo=$(pwd)
remote=$(git remote get-url origin)
node build.mjs
tmp=$(mktemp -d)
git clone -q --branch live --single-branch "$remote" "$tmp" 2>/dev/null || { git -C "$tmp" init -q -b live; }
find "$tmp" -mindepth 1 -maxdepth 1 ! -name .git -exec rm -rf {} +
# Copy every finished file: everything in the repo except sources, tooling and Git files,
# so new page folders (industries, solutions, country pages...) are never left out.
for f in ./* ./.htaccess; do
  case "$(basename "$f")" in
    src|node_modules|build.mjs|publish.sh|README.md|site.json|.git|.gitignore) ;;
    *) cp -r "$f" "$tmp"/ ;;
  esac
done
cd "$tmp"
git add -A
if git diff --cached --quiet; then echo "Nothing changed."; else
  git commit -qm "Publish site from $(git -C "$repo" rev-parse --short HEAD)"
  git push -q "$remote" live
  echo "Pushed to the live branch."
fi
rm -rf "$tmp"
