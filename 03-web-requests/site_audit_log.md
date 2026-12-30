# Site audit log: munyai-khuthadzo.github.io

Status as of 30 December 2026. Open items will be fixed after the Mini SEO Crawler is built, to compare before and after.

## Findings

| # | Finding | Page | Type | Found | Status |
|---|---|---|---|---|---|
| 1 | Title is 61 characters (guide: about 60) | Homepage | Improvement | 29 Dec 2026 | Open |
| 2 | Meta description is 176 characters (guide: about 160) | Homepage | Improvement | 29 Dec 2026 | Open |
| 3 | `Disallow` was used to keep the template page out of search | `projects/project-template.html` | Issue | 29 Dec 2026 | Fixed 29 Dec: `noindex` added, `Disallow` removed |
| 4 | No canonical tag | 6 project pages | Improvement | 30 Dec 2026 | Open |
| 5 | TaskFlow `ListItem` has no `position` | Homepage structured data | Issue | 30 Dec 2026 | Open |
| 6 | `ProfilePage` and `WebSite` names say "SEO Specialist"; title says "Technical SEO Specialist" | Homepage structured data | Improvement | 30 Dec 2026 | Open |

## Checked, nothing to log

- All 7 sitemap URLs return 200.
- `http://` redirects to `https://` with a 301.
- Homepage has one H1 and four H2s.
- No `<img>` tags on the 7 sitemap pages, so no alt text to check.
- Homepage has no robots meta tag, so it is indexable by default.

## Not yet checked

- Title, description and H1 on the 6 project pages.
- Broken internal links on the project pages.
