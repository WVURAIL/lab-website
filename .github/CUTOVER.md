# Domain record: rail.wvu.edu and wvurail.org

The lab website is live at `https://rail.wvu.edu` and is built from this
repository. The legacy lab site and its project sites stay at `wvurail.org`,
so existing citations and bookmarks keep working. They retire on July 1, 2028;
see [Retiring wvurail.org](#retiring-wvurailorg).

## Domain ownership

- The University manages `rail.wvu.edu` DNS (ITS help desk). It needs these records:

  | Name | Type | Value |
  | --- | --- | --- |
  | `rail.wvu.edu` | CNAME | `wvurail.github.io` |
  | `_github-pages-challenge-WVURAIL.rail.wvu.edu` | TXT | the code on the organization's Pages settings page |

  The CNAME is the organization's name followed by `.github.io`, whatever this
  repository is called. GitHub expects this form when it issues the certificate.
  Do not rename the `WVURAIL` organization.
- Keep `rail.wvu.edu` in the organization's Pages settings and in this repository's
  Pages settings. Removing it takes the site offline.
- This repository's `CNAME` is `rail.wvu.edu`. GitHub serves only this repository
  there. Every other WVURAIL project site is served under the organization site's
  domain, `wvurail.org`. Anything that must appear under `rail.wvu.edu` is built
  into this site, as DSPIRA is at `/dspira/`.
- The organization site (`wvurail.github.io`) keeps `wvurail.org`. The lab manages
  that domain through Squarespace; keep it registered while published citations
  use it.

## Current publishing ownership

| Repository | Role |
| --- | --- |
| `rail.wvu.github.io` | Lab site. Its Build workflow also builds DSPIRA into `/dspira/` and LightWork into `/lightwork/`. Its `dspira` folder has what the lesson pages share |
| `dspira`, branch `new-site` | The DSPIRA course: labs, lectures, lesson notebooks, observation-processing scripts, and retained historical files |
| `cra`, branch `new-site` | DSPIRA classroom activities, worksheets, teacher notes, and templates |
| `dspira-lessons`, branch `new-site` | DSPIRA lessons on building, setting up, and using a horn telescope |
| `gr-radio_astro`, branch `new-site` | gr-rail, the lab's GNU Radio package: its blocks, DSPIRA's telescope programs, Glen Langston's observing programs and the flowgraphs of `gr-transient`. It replaced `dspira-software` and `lightwork-software` in December 2026 |
| `os_radio_astro_hw`, branch `new-site` | Maintained amplifier designs and assembly references imported by DSPIRA |
| `gr-transient`, branch `new-site` | Notebooks, notes and records for finding pulsars and fast radio bursts; notebooks imported by DSPIRA. Called `radio-research-software` until December 2026 |
| `lightwork`, branch `new-site` | Current LightWork memos, built at `/lightwork/` |

The `main` branches of these seven older repositories hold the original files. In
`dspira`, `cra`, `dspira-lessons`, `gr-transient` and `lightwork` they are also the
original sites on wvurail.org.

Until the retirement below, keep the eight older repositories active. The lab,
DSPIRA program, lessons, CRA, transient and LightWork sites continue to
serve their original pages on `wvurail.org`. The **Old websites** workflow opens each
one every day and reports any that is offline. The older GNU Radio and hardware repositories retain their
source histories. Use optional links to the university site. Leave the original
pages and their download addresses in place.

The recovery releases were deleted on purpose on September 30, 2026. Their
archive-dependent `/dspira-archive/`, `/cra/`, `/gr-transient/`, and
`/dspira/history/sites/` publications are retired.
See DSPIRA's [archive retirement record](../dspira/docs/ARCHIVE_RETIREMENT.md) for current ownership and retained material.

## Retiring wvurail.org

Six repositories serve the old site: `wvurail.github.io`, `dspira`,
`dspira-lessons`, `lightwork`, `gr-transient` and `cra`. A seventh, `dspira-jupyter`,
was deleted on December 22, 2026; its addresses stay in the table for the redirects.

**Before May 22, 2027:** renew the `wvurail.org` registration at Squarespace. The
plan below needs it renewed through May 22, 2029.

**July 1, 2028: replace the old pages with redirects.** Delete
`.github/workflows/old-websites.yml` first, or it will report the old pages as offline
every day.

1. In `wvurail.github.io`, replace the pages with an `index.html` that forwards to
   `https://rail.wvu.edu/` and a `404.html` that looks up the requested address in
   [old-addresses.csv](old-addresses.csv) and forwards to the new one. Addresses
   without a new one go to the home page. Keep `wvurail.org` as the custom domain.
2. Turn off Pages in the other five repositories, one at a time. Check after each one
   that its old addresses reach the `404.html` from step 1.
3. Make `new-site` the default branch of `dspira`, `cra`, `dspira-lessons`, `lightwork`,
   `gr-radio_astro`, `os_radio_astro_hw` and `gr-transient`. Do not archive these
   repositories: that would also freeze `new-site`.

**May 22, 2029 (planned): finish with the domain.** If the registration is renewed
past this date, the redirects can keep running and this step moves with it.

1. Confirm that Pages is off in the other five repositories. The organization's main
   site also serves the pages of its other repositories, so after step 4 the old
   `dspira` and `lightwork` pages would replace `/dspira/` and `/lightwork/` here.
2. Remove `wvurail.org` from the old repository's Pages settings, then from the
   organization's Pages and verified domain lists.
3. Rename the old `wvurail.github.io` repository, for example to
   `wvurail-org-archive`, and archive it.
4. Rename this repository to `wvurail.github.io`, GitHub's standard name for an
   organization's site. Keep `rail.wvu.edu` as its custom domain.
5. Update this repository's name in the workflows and Markdown files here, in the
   `dspira` folder, and on the `new-site` branches of `lightwork`, `dspira`, `cra` and
   `dspira-lessons`. GitHub does not forward the name in a workflow's `uses:` line, so the checks
   of the three lesson branches fail until their `check.yml` has the new one.
   In `dspira`, also change `wvurail.github.io` to the old repository's new name
   in the six image links of `_data/historical_lab_images.json`.
   Check the lab site, `/dspira/`, `/lightwork/` and the certificate.

The University's DNS records do not change in either step.

## Preserved material and current paths

Use the current site structure when adding or updating resources. Check for
renames and newer versions before treating a historical file as missing.
Retain unique historical material at an appropriate current location and link it
from the website. Do not recreate obsolete source trees or overwrite maintained
software with older versions.

The DSPIRA history page at `/dspira/history/` provides individual resources and
historical context. These retained files live in the active repositories and do
not require the deleted recovery releases. Keep original author credits,
licenses, and historical bytes intact. Some DSPIRA pages link to old commits in
`gr-radio_astro`, `gr-transient` and `os_radio_astro_hw`. Keep the branches there and
the `archive/` and `pinned-<commit>` tags, which hold most of those commits. Two in
`gr-radio_astro`, 9de98c9 and cdbda4f, are held only by its pull requests 51 to 53.

`gr-rail`, `dspira-hardware`, `transient-search` and `lightwork-memos` were
repositories of their own until December 23, 2026. Links to those addresses, and to
the earlier names `dspira-software` and `radio-research-software`, no longer work.
The lessons were in one repository, `dspira-site`, until the same day.

Three recording files referenced by historical notebooks were not found in the
reachable repository histories. Recovery requests remain open in
[issue 31](https://github.com/WVURAIL/rail.wvu.github.io/issues/31)
and [issue 32](https://github.com/WVURAIL/rail.wvu.github.io/issues/32).
The notebooks and their saved results remain available.

Discussion pages at `/dspira/forum/` link to GitHub Discussions. They do not embed
a forum on the University domain.

## LightWork release order

LightWork keeps two copies, on two branches of `lightwork`. `main` is the original
site, published to wvurail.org/lightwork by GitHub Pages with the Minimal theme; it
keeps every historical download address. `new-site` holds the new layout
and memo catalog. A new memo is added to both.

The lab build reads the latest `new-site`, so the daily **Publish Pages** run
(09:17 UTC) puts a new memo on rail.wvu.edu within a day. The lab reads the full
memo build without changing it and copies current downloads and the older names
referenced by the memo pages and PDFs. If the memo checks, the site size check or
any other check fails, nothing is deployed and the last good site stays live.
To hold back a LightWork change, set `ref:` in `build.yml` to the last good commit.
GitHub pauses scheduled workflows in a public repository after 60 days without a
commit; turn all four on again under Actions if that happens: **Publish Pages**,
**Old websites**, **Links**, and **Lesson count and modules**.

## Build and deployment

The site publishes from `main` here, with the `new-site` branches listed above. The lab uses Ruby 3.4 and locked Jekyll 4.4
dependencies. Its Publish Pages workflow runs the reusable Build workflow and
deploys the resulting validated artifact. The build also trims the pinned WVU
Design System stylesheet and generates compatibility routes.

Shared build tools live in `.github/site-tools/`. The lessons use them too.

Before changing publishing or domain settings, verify:

1. `CNAME`, `_config.yml`, canonical links, and sitemaps agree on the live domain.
2. Lab, DSPIRA, and LightWork builds pass with their committed dependency locks.
3. Current pages, downloadable files, and compatibility routes still resolve.
4. Retained historical resources and their direct downloads remain available.
5. GitHub Actions deployment succeeds, followed by checks against the live site.

A future domain change would also require University DNS coordination, changes to
the `wvurail.org` Squarespace settings, and updates to the addresses in
`dspira/_config.yml` and in DSPIRA's public resource links. Changing repository content alone
does not change external DNS or forwarding settings.
