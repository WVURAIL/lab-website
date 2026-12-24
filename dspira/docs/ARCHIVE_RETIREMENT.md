# Retired repositories and websites

The public recovery releases were intentionally deleted on September 30, 2026.
DSPIRA and the lab website no longer download their archives or publish the
archive-dependent institute, CRA, and transient website copies.
The original websites are still online at wvurail.org.

## Current website ownership

- The lessons, teaching resources, and downloads come from active repositories. [REPOSITORY_MAP.md](REPOSITORY_MAP.md) lists them.
- The historical experiment catalog and lab images remain under `/dspira/history/`.
  Their files are on the `new-site` branch of `dspira` and do not depend on release assets.
- The lab's Publish Pages workflow rebuilds daily, so changes on the branches reach `/dspira/`.
- The former `/dspira/history/sites/`, `/dspira-archive/`, `/cra/`, and
  `/gr-transient/` publications are retired. Do not link current pages to them.

Original source records, author credits, and licenses stay with retained files.
The current repository map identifies maintained projects and replacement links.

## Software repositories

gr-rail, on the `new-site` branch of `gr-radio_astro`, is the current software. It replaces
`dspira-software`, which was created on October 23, 2026.

`gr-dspira`, John Makous's practice blocks from 2018, was deleted on December 22,
2026. Two of its blocks are the exercises
in `lesson-examples/signal-sources`, on the `new-site` branch of `dspira`.

`keysight-vna-control` became part of `rf-bench-scripts` and was deleted on December 23, 2026.

On the same day, four repositories moved into the older ones, each to a branch called `new-site`:

- `gr-rail` in `gr-radio_astro`
- `dspira-hardware` in `os_radio_astro_hw`
- `transient-search` in `gr-transient`
- `lightwork-memos` in `lightwork`

Each has the full history of the repository's `main`, and all tags moved too.
The four repositories were then deleted, so links to them, and to the earlier names
`dspira-software` and `radio-research-software`, no longer work.

`dspira-site` held all the lessons of the new site. On December 23, 2026 it was split into the
`new-site` branches of `dspira`, `cra` and `dspira-lessons`, and then deleted. What the lesson
pages share is in the folder `dspira` of this repository.

## Complete histories

The complete history of each retired repository is kept in the repository that took
over its files, with every branch and pull request. The texts of the pull requests are there
too, except for `gr-dspira`, `keysight-vna-control` and `lightwork-software`. Ordinary clones
do not download any of this. Open a link to browse it; the first page shows how to get all of it.
The lesson branches leave out replaced versions of large files; the history of `dspira-site` has them.

| Retired repository | Its history |
| --- | --- |
| `dspira-site` | [in `dspira`](https://github.com/WVURAIL/dspira/tree/51487c5a1126390296dd272111c27b90116e6b9b) |
| `gr-rail` (first `dspira-software`) | [in `gr-radio_astro`](https://github.com/WVURAIL/gr-radio_astro/tree/ab99b1897a749956fe02d728b6db54c575a02376) |
| `lightwork-software` | [in `gr-radio_astro`](https://github.com/WVURAIL/gr-radio_astro/tree/99d6b15aab331fc0d9944d5fb2fa7573b83d1ae3) |
| `gr-dspira` | [in `gr-radio_astro`](https://github.com/WVURAIL/gr-radio_astro/tree/7526b5caeac1697824d4e4814af52bee0bca9499) |
| `transient-search` (first `radio-research-software`) | [in `gr-transient`](https://github.com/WVURAIL/gr-transient/tree/fb5512f27e92a3488878ceeeb7ef16dfcc8cc21b) |
| `dspira-hardware` | [in `os_radio_astro_hw`](https://github.com/WVURAIL/os_radio_astro_hw/tree/fa8c578fc0410380cbb36bd9a8ca97017ac601e8) |
| `lightwork-memos` | [in `lightwork`](https://github.com/WVURAIL/lightwork/tree/258522c761d49a7c232b775bf78c80d3c1052463) |
| `dspira-jupyter` | [in `cra`](https://github.com/WVURAIL/cra/tree/4f57767db037a6195622738d030ec0e1d3dbf6a0) |
| `keysight-vna-control` | [in `rf-bench-scripts`](https://github.com/WVURAIL/rf-bench-scripts/tree/fb257cddec526951e236a2b29be4a7e194f2a902) |

These are the refs named `refs/archive/<repository>/2026-12-23`. Do not delete them.
The older repositories themselves, `dspira`, `dspira-lessons`, `cra`, `gr-radio_astro`,
`gr-transient`, `lightwork`, and `os_radio_astro_hw`, are still in use and keep their own histories.
