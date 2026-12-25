# NetherTech Marketing Website

Standalone corporate marketing website for https://nethertech.io.

This repository is independent from the NetherTech SaaS dashboard hosted at https://dashboard.nethertech.io. Never place dashboard application code, credentials, environment files, or deployment configuration in this repository.

## Publishing
nethertech.io is served from the `main` branch: the finished pages are committed, so there is no build step on the server. After editing, run `node build.mjs`, commit both the sources and the generated files, and merge to `main`.

**Do not run `./publish.sh` for nethertech.io.** It pushes the built site to the `live` branch, and `live` is auto-deployed by Hostinger to the old misspelt domain's website (checked 25 Dec 2026), not to nethertech.io. Publishing there would replace that site's files, including any redirect to nethertech.io set up in its folder. The script is kept only in case a site is ever pointed at `live` on purpose; it copies every finished file (everything except `src/`, `site.json`, the build and publish scripts and this README).

## Hosting
Deploy this repository's `main` branch to the document root for `nethertech.io` only.

## Editing the site
- Page content lives in `src/pages/*.html`; the shared header, footer and `<head>` are in `src/partials/`.
- Plans, prices, contact details and URLs live in `site.json`. Change them there, not in the pages.
- After any change, run `node build.mjs` (Node 18+, no packages) and commit both the sources and the generated `*.html` and `sitemap.xml` in the root.
- Each page starts with a `<!--meta {...} -->` header (title, description, path, output file). Structured data (Organization, WebPage, breadcrumbs, product offers and FAQ) is generated from it, and FAQ markup is built from the page's `<details class="faq-item">` blocks.

## Themes
- The site has a dark and a light theme. On first visit it follows the visitor's device setting (`prefers-color-scheme`), and switches live if the device setting changes.
- The floating button (bottom right) flips the theme; the choice is saved in the browser (`localStorage` key `nt-theme`) and wins over the device setting from then on.
- Colours for both themes are CSS variables at the top of `assets/css/site.css`. Bump `version` in `site.json` after CSS/JS changes so browsers fetch the new files.

## Blog
- Posts are listed in `site.json` under `posts` (slug, title, excerpt, category, date, read time, thumbnail). The homepage shows the latest three; `/blog/` lists them all.
- Each article is `src/pages/blog/<slug>.html` with `"post": "<slug>"` in its meta header (adds BlogPosting structured data). Thumbnails are 1200×675 JPGs in `assets/img/blog/`.

## Contact form
`contact.php` emails form messages using PHP `mail()`. The recipient is kept out of Git: create `nethertech-contact-config.php` one folder above `public_html` (or `contact-config.php` next to `contact.php`) containing:

```php
<?php return ['to' => 'sales@your-domain', 'from' => 'no-reply@nethertech.io'];
```

## Clean URLs
`.htaccess` serves `/pricing` from `pricing.html`, redirects old `.html` and previous-site URLs, forces HTTPS, and hides the build sources.
