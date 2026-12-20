# Domain record: rail.wvu.edu and wvurail.org

The lab website is live at `https://rail.wvu.edu` and is built from this
repository. The legacy lab site and its project sites stay at `wvurail.org`,
unchanged, so existing citations and bookmarks keep working.

## Domain ownership

- The University manages `rail.wvu.edu` DNS and points it at GitHub Pages.
- This repository's `CNAME` is `rail.wvu.edu`. GitHub serves only this repository
  there: every other WVURAIL project site is served under the organization site's
  domain, `wvurail.org`. Anything that must appear under `rail.wvu.edu` is
  therefore built into this site, as DSPIRA is at `/dspira/`.
- The organization site (`wvurail.github.io`) keeps `wvurail.org`. The lab manages
  that domain through Squarespace; keep it registered while published citations
  use it.

## Current publishing ownership

| Repository | Role |
| --- | --- |
| `lab-website` | Lab site; its Build workflow also builds DSPIRA into `/dspira/` |
| `dspira-site` | Current DSPIRA lessons, retained historical files, and resource catalogs (no Pages site of its own) |
| `dspira-software` | Maintained telescope applications and observation-processing tools |
| `dspira-hardware` | Maintained amplifier designs and assembly references imported by DSPIRA |
| `radio-research-software` | Research acquisition, detection, and transient experiments; notebooks imported by DSPIRA |
| `lightwork` | `main`: the original site at wvurail.org/lightwork; `rail-wvu-edu`: the memo source built at `/lightwork/` |

Keep all nine legacy repositories active. The lab, DSPIRA program, lessons,
JupyterLite, CRA and transient sites continue to serve their original pages
on `wvurail.org`. The older GNU Radio and hardware repositories retain their
source histories. Use optional links to the university site. Leave the original
pages and their download addresses in place.

The recovery releases were intentionally deleted on September 30, 2026. Their
archive-dependent `/dspira-archive/`, `/cra/`, `/gr-transient/`, and
`/dspira/history/sites/` publications are retired.
See DSPIRA's [archive retirement record](https://github.com/WVURAIL/dspira-site/blob/main/.github/ARCHIVE_RETIREMENT.md) for current ownership and retained material.

## Preserved material and current paths

Use the current information structure when adding or updating resources. Trace
renames and superseded versions before treating a historical file as missing.
Retain unique historical material at an appropriate current location and link it
from the website. Do not recreate obsolete source trees or overwrite maintained
software with older versions.

The DSPIRA history page at `/dspira/history/` provides individual resources and
historical context. These retained files live in the active repositories and do
not require the deleted recovery releases. Keep original author credits,
licenses, and historical bytes intact. Links that cite an old commit of
`dspira-software`, `dspira-hardware`, or `radio-research-software` resolve
through `pinned-<commit>` tags in those repositories; keep the tags.

Three recording files referenced by historical notebooks were not found in the
reachable repository histories. Recovery requests remain open in
`radio-research-software` [issue 1](https://github.com/WVURAIL/radio-research-software/issues/1)
and [issue 2](https://github.com/WVURAIL/radio-research-software/issues/2).
The notebooks and their saved results remain available.

Discussion pages at `/dspira/forum/` link to GitHub Discussions. They do not embed
a forum on the University domain.

## LightWork release order

LightWork keeps two copies, one per branch. `main` is the original site,
published to wvurail.org/lightwork by GitHub Pages with the Minimal theme; it
keeps every historical download address. `rail-wvu-edu` holds the new layout
and memo catalog. A new memo is added to both.

The lab build reads the tip of `rail-wvu-edu`, so the daily **Publish Pages** run
(09:17 UTC) puts a new memo on rail.wvu.edu within a day. The lab reads the full
memo build without changing it and copies current downloads and the older names
referenced by the memo pages and PDFs. If the memo checks, the site size check or
any other check fails, nothing is deployed and the last good site stays live.
To hold back a LightWork change, set `ref:` in `build.yml` to the last good commit.
GitHub pauses scheduled workflows in a public repository after 60 days without a
commit; re-enable **Publish Pages** under Actions if that happens.

## Build and deployment

Active sites publish from `main`. The lab uses Ruby 3.3 and locked Jekyll 4.4
dependencies. Its Publish Pages workflow runs the reusable Build workflow and
deploys the resulting validated artifact. The build also trims the pinned WVU
Design System stylesheet and generates compatibility routes.

Shared build tools live in `.github/site-tools/`. DSPIRA uses a pinned revision
of those tools; neither live deployment depends on the archived preview.
See [preview retirement](PREVIEW_RETIREMENT.md).

Before changing publishing or domain settings, verify:

1. `CNAME`, `_config.yml`, canonical links, and sitemaps agree on the live domain.
2. Lab, DSPIRA, and LightWork builds pass with their committed dependency locks.
3. Current pages, downloadable files, and compatibility routes still resolve.
4. Retained historical resources and their direct downloads remain available.
5. GitHub Actions deployment succeeds, followed by checks against the live site.

A future domain change would also require University DNS coordination, changes to
the `wvurail.org` Squarespace settings, and updates to the canonical targets in DSPIRA's
public resource links and publishing workflows. Changing repository content alone
does not change external DNS or forwarding settings.
