<div align="center">

<img src="docs/assets/.readme/banner.svg" alt="Masla-e-Karachi landing website" width="100%">

<br>

[![Live site](https://img.shields.io/badge/Landing_site-Visit-39FF14?style=for-the-badge&labelColor=0d0d0d)](https://buildsbyaliyan.github.io/masla-e-karachi-landing/)
&nbsp;
[![Live demo](https://img.shields.io/badge/Live_demo-Vercel-39FF14?style=for-the-badge&labelColor=0d0d0d&logo=vercel&logoColor=39FF14)](https://masla-e-karachi.vercel.app/en)
&nbsp;
[![Full platform repo](https://img.shields.io/badge/Platform_source-GitHub-39FF14?style=for-the-badge&labelColor=0d0d0d&logo=github&logoColor=39FF14)](https://github.com/BuildsByAliyan/masla-e-karachi)

![HTML5](https://img.shields.io/badge/HTML5-0d0d0d?style=flat-square&logo=html5&logoColor=39FF14)
![CSS3](https://img.shields.io/badge/CSS3-0d0d0d?style=flat-square&logo=css3&logoColor=39FF14)
![JavaScript](https://img.shields.io/badge/Vanilla_JS-0d0d0d?style=flat-square&logo=javascript&logoColor=39FF14)
![GitHub Pages](https://img.shields.io/badge/Hosted_on-GitHub_Pages-0d0d0d?style=flat-square&logo=github&logoColor=39FF14)
![Dependencies](https://img.shields.io/badge/Dependencies-0-0d0d0d?style=flat-square&labelColor=0d0d0d&color=39FF14)
![CSP](https://img.shields.io/badge/CSP-strict-0d0d0d?style=flat-square&labelColor=0d0d0d&color=39FF14)
[![Site check](https://github.com/BuildsByAliyan/masla-e-karachi-landing/actions/workflows/check.yml/badge.svg)](https://github.com/BuildsByAliyan/masla-e-karachi-landing/actions/workflows/check.yml)

**Masla batao, hisaab lo.**

<br>

[Overview](#overview) &nbsp;•&nbsp;
[Live demo](#see-it-live) &nbsp;•&nbsp;
[The Problem](#the-problem--the-solution) &nbsp;•&nbsp;
[How It Works](#how-it-works) &nbsp;•&nbsp;
[Security](#security) &nbsp;•&nbsp;
[Getting Started](#getting-started) &nbsp;•&nbsp;
[Deployment](#deployment) &nbsp;•&nbsp;
[Credits](#credits)

</div>

<img src="docs/assets/.readme/divider.svg" width="100%" alt="">

## OVERVIEW

This repository is the **official landing website** of Masla-e-Karachi: a fast, framework-free introduction to an anonymous civic-complaints platform for Karachi. Report a problem, pin it on a public map, and hold the system accountable.

> [!NOTE]
> This repo is the landing site only. The full platform (Next.js + Supabase) lives in its own repository: **[BuildsByAliyan/masla-e-karachi](https://github.com/BuildsByAliyan/masla-e-karachi)**. A read-only demo with sample data is online at **[masla-e-karachi.vercel.app](https://masla-e-karachi.vercel.app/en)**.

|  |  |
| :-- | :-- |
| **Landing site** | [buildsbyaliyan.github.io/masla-e-karachi-landing](https://buildsbyaliyan.github.io/masla-e-karachi-landing/) |
| **Live demo** | [masla-e-karachi.vercel.app](https://masla-e-karachi.vercel.app/en) *(sample data only)* |
| **Platform source** | [github.com/BuildsByAliyan/masla-e-karachi](https://github.com/BuildsByAliyan/masla-e-karachi) |
| **Stack** | Plain HTML, CSS and vanilla JavaScript |
| **Tooling** | No frameworks. No npm. No build step. |
| **Theme** | Dark charcoal with neon green |
| **Pages** | Home · How It Works · Privacy · FAQ · Terms · 404 |

<br>

## SEE IT LIVE

The home page has a **"See it live"** section with real screenshots of the demo and links to the source code, the 19-page project presentation and the promo video.

<table>
<tr>
<td width="50%"><img src="docs/assets/images/preview/feed.webp" alt="Public feed with real photos"></td>
<td width="50%"><img src="docs/assets/images/preview/complaint.webp" alt="Complaint page with status timeline"></td>
</tr>
<tr>
<td align="center"><sub>Public feed</sub></td>
<td align="center"><sub>Complaint page, status timeline and responsible authority</sub></td>
</tr>
</table>

<br>

## THE PROBLEM / THE SOLUTION


<div align="center">
<img src="docs/assets/.readme/02-problem-solution.png" alt="The problem: open gutters, broken roads, uncollected garbage, fear of being exposed. The solution: report anonymously, public problem map, officer must respond, proof plus community check." width="100%">
</div>

<br>

Karachi's everyday problems are visible to everyone, yet most go unreported because people fear being exposed. Masla-e-Karachi removes that barrier: **no name, no login, just the problem and the proof.**

<br>

## HOW IT WORKS

<img src="docs/assets/.readme/flow.svg" width="100%" alt="Report, moderate, authority, community verification, resolved">

<div align="center">
<img src="docs/assets/.readme/03-how-it-works.png" alt="How it works: four steps — Category, Location, Photo or Video, Details — followed by a secret tracking code." width="100%">
</div>

<br>

| Step | Action | Description |
| :-: | :-- | :-- |
| **01** | **Category** | Pick the type of problem |
| **02** | **Location** | Drop a pin on the map |
| **03** | **Photo / Video** | Attach a photo or a 30-second video |
| **04** | **Details** | Describe the issue |

On submission, every report receives a **secret tracking code** (e.g. `MEK-8F3K-92`), so the reporter can follow progress at any time without ever creating an account.

<br>

## BUILT FOR ACCOUNTABILITY

<div align="center">
<img src="docs/assets/.readme/04-accountability.png" alt="Built for accountability: anonymous, public map, 7-day overdue flag, department ranking." width="100%">
</div>

<br>

| Feature | What it means |
| :-- | :-- |
| **Anonymous** | No name, phone number or login required |
| **Public Map** | Every problem is pinned and visible to everyone |
| **7-Day Overdue Flag** | Reports with no response after 7 days are flagged |
| **Department Ranking** | Departments are ranked on real data, not likes |

> [!WARNING]
> Masla-e-Karachi is **not an emergency service**. If life is in danger, call **15**.

<br>

---

<br>

## SECURITY

A static site has a small attack surface, and this one keeps it small on purpose.

| Protection | How |
| :-- | :-- |
| **Strict CSP on every page** | `default-src 'none'`, own scripts and styles only, one inline script allowed by SHA-256 hash, no `unsafe-inline`, no `unsafe-eval` |
| **Zero third-party code** | Fonts, scripts and icons are self-hosted. No CDN, no analytics, no trackers |
| **Clickjacking guard** | The page hides itself if another site frames it (GitHub Pages cannot send `X-Frame-Options`) |
| **Safe links and text** | Only `https://` links from `config.js`; `rel="noopener"` on external links; translated text is sanitised, never raw `innerHTML` |
| **Automatic gate** | `python3 tools/check_site.py docs` runs on every push and fails on a weakened CSP, stale hash, inline styles, broken links and more |
| **Disclosure** | [`SECURITY.md`](SECURITY.md) and `/.well-known/security.txt` |

<br>

## GETTING STARTED

Run the site locally with a single command from the project root:

```bash
python3 -m http.server 8000 -d docs
```

Then open **http://localhost:8000** in your browser. There is nothing to install or build.

### PROJECT STRUCTURE

```text
masla-e-karachi-landing/
├── docs/                      # The complete website (served by GitHub Pages)
│   ├── *.html                 # 6 pages
│   ├── css/                   # variables, base, layout, components, pages (bundled)
│   ├── js/                    # config, i18n, main, counter, faq, base-404
│   ├── lang/en.json           # All site text, in one file
│   ├── .well-known/security.txt
│   ├── assets/                # Fonts, images, favicons
│   └── humans.txt · robots.txt · sitemap.xml · .nojekyll
├── tools/                     # Helper scripts and sources (not deployed)
├── .github/                   # CI check, Dependabot, PR template
└── SECURITY.md · LICENSE · README.md
```

<br>

## CUSTOMIZATION

| To change | Edit |
| :-- | :-- |
| **Links and settings** | `docs/js/config.js` — live-demo link (`LIVE_SITE_URL`), contact email, site URL, developer info |
| **Contact email** | `CONTACT_EMAIL` in `docs/js/config.js`. If left empty, the FAQ shows *"Contact email will be added at launch."* |
| **Text content** | `docs/lang/en.json` — the only file that holds site copy |
| **Colors, fonts, spacing** | `docs/css/variables.css` |
| **Layout and components** | `docs/css/layout.css`, `components.css`, `pages.css` — each section is marked with `/* >>> ... */` |

<details>
<summary><b>Adding or editing text</b></summary>

<br>

English text is already written inline in the HTML, and the JSON file keeps it in sync. To add a new string:

1. Add `data-i18n="your.key"` to the element in the HTML.
2. Add the matching `your.key` entry to `docs/lang/en.json`.

</details>

> [!IMPORTANT]
> The site enforces a strict **Content-Security-Policy**. Inline `style=""` attributes, inline `<script>` tags and CDN resources are **not allowed**. Keep all paths **relative**.

### DEVELOPER TOOLS

Run from the project root: `python3 tools/<script>.py docs`

| Script | Purpose |
| :-- | :-- |
| `make_favicons.py` | Generates every favicon size from `tools/favicon-source/favicon.png` *(requires Pillow)* |
| `apply_author_meta.py` | Applies author meta tags and JSON-LD `sameAs` links from `developer.json` |
| `check_site.py` | **Security and quality gate** (also runs in CI): CSP rules, CSP script hash, inline styles/handlers, `rel="noopener"`, broken links, empty `CNAME` |
| `find_unused.py` | Reports unused files, CSS classes and language keys *(read-only, deletes nothing)* |
| `developer.json` | Developer name and links. Keep in sync with `DEVELOPER` in `docs/js/config.js` |

<br>

## DEPLOYMENT

The site deploys to **GitHub Pages** straight from the `docs/` folder.

1. Push the repository to GitHub.
2. Go to **Settings → Pages** and select branch `main`, folder `/docs`.
3. The site goes live at `https://<username>.github.io/<repo-name>/`.

<details>
<summary><b>Renaming the repository or username</b></summary>

<br>

Replace the old URL with the new one in:

- `docs/*.html` — canonical, `og:url`, `og:image`, JSON-LD
- `docs/sitemap.xml`
- `docs/robots.txt`
- `SITE_URL` in `docs/js/config.js`

</details>

<details>
<summary><b>Using a custom domain</b></summary>

<br>

Create `docs/CNAME` containing **one line**: the domain only, with no `https://` and no blank lines.

> [!CAUTION]
> If you are not using a custom domain, do not keep a `docs/CNAME` file. An empty `CNAME` can break GitHub Pages.

</details>

<br>

---

<br>

## CREDITS

<div align="center">
<img src="docs/assets/.readme/footer.svg" alt="Masla batao, hisaab lo." width="100%">

<br>
<br>

**Designed & developed by Aliyan Saleem**

[![Portfolio](https://img.shields.io/badge/Portfolio-0d0d0d?style=for-the-badge&logo=vercel&logoColor=39FF14)](https://portfolio-aliyan-saleem.vercel.app)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-0d0d0d?style=for-the-badge&logo=linkedin&logoColor=39FF14)](https://www.linkedin.com/in/aliyan-saleem-02a596378/)
[![YouTube](https://img.shields.io/badge/YouTube-0d0d0d?style=for-the-badge&logo=youtube&logoColor=39FF14)](https://www.youtube.com/@apexmotive.official)
[![Instagram](https://img.shields.io/badge/Instagram-0d0d0d?style=for-the-badge&logo=instagram&logoColor=39FF14)](https://www.instagram.com/creativestudi0.pk_/)
[![GitHub](https://img.shields.io/badge/GitHub-0d0d0d?style=for-the-badge&logo=github&logoColor=39FF14)](https://github.com/BuildsByAliyan)

<br>

<sub>Fonts: Inter, Space Grotesk and DM Mono, licensed under the SIL Open Font License 1.1.<br>License texts are in <code>docs/assets/fonts/licenses/</code>.</sub>

<br>

**Masla batao, hisaab lo.**

</div>
