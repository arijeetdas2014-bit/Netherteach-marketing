# NetherTech Marketing Website

Standalone corporate marketing website for https://netherteach.com.

This repository is independent from the NetherTech SaaS dashboard hosted at https://dashboard.netherteach.com. Never place dashboard application code, credentials, environment files, or deployment configuration in this repository.

## Hosting
Deploy the contents of this repository's `main` branch to the document root for `netherteach.com` only. The finished pages are committed, so Hostinger needs no build step.

## Editing the site
- Page content lives in `src/pages/*.html`; the shared header, footer and `<head>` are in `src/partials/`.
- Plans, prices, contact details and URLs live in `site.json`. Change them there, not in the pages.
- After any change, run `node build.mjs` (Node 18+, no packages) and commit both the sources and the generated `*.html` and `sitemap.xml` in the root.
- Each page starts with a `<!--meta {...} -->` header (title, description, path, output file). Structured data (Organization, WebPage, breadcrumbs, product offers and FAQ) is generated from it, and FAQ markup is built from the page's `<details class="faq-item">` blocks.

## Contact form
`contact.php` emails form messages using PHP `mail()`. The recipient is kept out of Git: create `nethertech-contact-config.php` one folder above `public_html` (or `contact-config.php` next to `contact.php`) containing:

```php
<?php return ['to' => 'sales@your-domain', 'from' => 'no-reply@netherteach.com'];
```

## Clean URLs
`.htaccess` serves `/pricing` from `pricing.html`, redirects old `.html` and previous-site URLs, forces HTTPS, and hides the build sources.
