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
| `rail.wvu.github.io` | Lab site; its Build workflow also builds DSPIRA into `/dspira/` |
| `dspira-site` | Current DSPIRA lessons, retained historical files, and resource catalogs (no Pages site of its own) |
| `dspira-software` | Maintained telescope applications and observation-processing tools |
| `dspira-hardware` | Maintained amplifier designs and assembly references imported by DSPIRA |
| `radio-research-software` | Research acquisition, detection, and transient experiments; notebooks imported by DSPIRA |
| `lightwork` | Memo source for the standalone series and the versioned copy built at `/lightwork/` |

Keep all nine legacy repositories active. The lab, DSPIRA program, lessons,
JupyterLite, CRA and transient sites continue to serve their original pages
on `wvurail.org`. The older GNU Radio and hardware repositories retain their
source histories. Use optional links to the university site. Leave the original
pages and their download addresses in place.

`/dspira-lessons/` on this site holds redirect pages to `/dspira/`; downloads are
served once, under `/dspira/`. The `/gr-dspira/` page points to the current
software guide.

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
a forum on the University domain. The lab's `/dspiratalk/` compatibility page
continues to point there.

## LightWork release order

The lab build uses an explicit LightWork commit for the university copy.
When that commit changes, validate the standalone build first. Run its memo
index, site and download checks. The lab then reads the full memo build
without changing it. It copies current downloads and the older names
referenced by the memo pages and PDFs. The standalone build on wvurail.org
keeps every historical download address. Retain the original files and history.

Check the combined site size and the printed list of legacy filenames in CI.
Before switching the standalone series, verify the links in the revised PDFs
on the deployed university host. A preview alone cannot validate live routing.
Keep the previous pinned revision available for rollback.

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
`tools/publish_pages.py`, public resource links, and
publishing workflows. Changing repository content alone does not change external
DNS or forwarding settings.
