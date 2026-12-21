# Security

This repository is a static landing website (HTML, CSS and vanilla JavaScript). It has no server, no database, no login and collects no personal data.

## What protects it

- **Strict Content-Security-Policy** on every page: `default-src 'none'`, scripts and styles only from the site itself, one inline script allowed by its SHA-256 hash, no `unsafe-inline`, no `unsafe-eval`, no third-party hosts.
- **No third-party code:** fonts, icons and scripts are all self-hosted. No analytics, no trackers, no CDN.
- **Clickjacking guard** in `docs/js/config.js` (GitHub Pages cannot send an `X-Frame-Options` header, so the page hides itself if it is put inside another site's frame).
- **Safe link handling:** only `https://` links are accepted from `config.js`; external links use `rel="noopener"`.
- **Safe text injection:** translated text goes through a sanitiser, never straight into `innerHTML`.
- **Automatic checks:** `python3 tools/check_site.py docs` runs on every push (see `.github/workflows/check.yml`). It fails on inline styles or handlers, a weakened CSP, a stale CSP hash, broken local links, `target="_blank"` without `rel="noopener"`, or an empty `CNAME`.

## Reporting a vulnerability

Please do not open a public issue for a security problem. Use GitHub's private reporting:
**Security tab → Report a vulnerability** on this repository. Include the page, what you did and what happened. You will get a reply as soon as possible.

If you find a problem in the full platform instead, report it in its own repository: https://github.com/BuildsByAliyan/masla-e-karachi
