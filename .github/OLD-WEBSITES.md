# The old websites and how to retire them

The lab's old website is [wvurail.org](https://wvurail.org). Four smaller sites are under the same address: /dspira, /dspira-lessons, /cra and /lightwork.
Teachers still use these five sites, and papers link to them. They stay as they are until **July 1, 2028**. Then their addresses lead to the new website until **May 22, 2029**.

[MAINTAINING.md](../MAINTAINING.md#someone-reports-a-mistake-on-an-old-page) says what to do until then when someone reports a mistake.

## The two domains

**rail.wvu.edu** is the new website, which this repository publishes. The university's IT help desk manages its DNS. It needs these two records:

| Name | Type | Value |
| --- | --- | --- |
| `rail.wvu.edu` | CNAME | `wvurail.github.io` |
| `_github-pages-challenge-WVURAIL.rail.wvu.edu` | TXT | The code on the Pages settings page of the organization |

- The CNAME is the organization's name followed by `.github.io`, whatever this repository is called. Do not rename the organization.
- Keep `rail.wvu.edu` in the Pages settings of the organization and of this repository. Without it, the website goes offline.
- GitHub shows only this repository at rail.wvu.edu. That is why the lessons and the LightWork memos are built into it.

**wvurail.org** belongs to the lab, through Squarespace. It is the custom domain of the repository `wvurail.github.io`.
GitHub also serves the sites of the lab's other repositories there, such as wvurail.org/cra. They are the `main` branches of `dspira`, `dspira-lessons`, `cra` and `lightwork`.

## Before May 22, 2027

Renew wvurail.org at Squarespace, through May 22, 2029. The steps below need it until then.

## July 1, 2028: send visitors to the new website

Delete `.github/workflows/old-websites.yml` first. Otherwise it reports the old sites as offline every day.

1. In `wvurail.github.io`, replace the pages with two files:
   - an `index.html` that forwards to `https://rail.wvu.edu/`
   - a `404.html` that finds the requested address in [old-addresses.csv](old-addresses.csv) and forwards to the new one

   Keep `wvurail.org` as the custom domain. The table works like this:
   - An address that ends in `*` stands for everything below it. Use it only when the address has no row of its own.
   - An address that is not in the table goes to `https://rail.wvu.edu/`.
2. Turn off Pages in `dspira`, `dspira-lessons`, `cra` and `lightwork`, one at a time. After each one, check that its old addresses lead to the new pages.
3. Make `new-site` the default branch of `dspira`, `cra`, `dspira-lessons`, `lightwork`, `gr-radio_astro` and `os_radio_astro_hw`.
   Do not archive these repositories: that would also freeze `new-site`, which the new website is built from.
4. On the `new-site` branch of `lightwork`, remove the sentence about the original LightWork site from `index.html`, because its link would lead back to the same page.
   From then on a new memo goes only to `new-site`. Say so in the README.md and CONTRIBUTING.md there.

## May 22, 2029: give up the domain

If you renew wvurail.org again, the forwarding can keep running, and these steps can wait.

1. Check that Pages is off in `dspira`, `dspira-lessons`, `cra` and `lightwork`. After step 4, the old `dspira` and `lightwork` pages would otherwise replace the new ones at /dspira/ and /lightwork/.
2. Remove `wvurail.org` from the Pages settings of `wvurail.github.io`, then from the organization's Pages settings and its list of verified domains.
3. Rename `wvurail.github.io`, for example to `wvurail-org-archive`, and archive it.
4. Rename this repository to `wvurail.github.io`, GitHub's standard name for the website of an organization. Keep `rail.wvu.edu` as its custom domain.
5. Change this repository's name in its own files, in `transient-search`, and on the `new-site` branches of the six other repositories. `git grep -l rail.wvu.github.io` lists the files.
   GitHub does not forward the old name in the `uses:` line of a workflow. So the checks of the three lesson branches fail until their `check.yml` has the new name.
6. Open the lab's pages, /dspira/ and /lightwork/, and check that the browser shows no security warning.

The university's DNS records stay the same in all these steps.

## Who links to the old websites and the repositories

This was checked in December 2026, in papers, theses, talks, other websites, mailing lists and other people's code. A search can miss links.

GitHub forwards the pages and files of a renamed repository. It does not forward website addresses such as wvurail.org/dspira.

### Links that cannot change

These are in published papers and reports. They stop working when their target does.

| Source | What it links |
| --- | --- |
| NSF outcomes report, award 1611114 | wvurail.org/dspira-lessons, /dspira, /cra |
| URSI paper, 2018 | wvurail.org/dspira |
| BHARAT horn paper, 2022 ([10.1119/5.0065381](https://doi.org/10.1119/5.0065381)) | wvurail.org/dspira-lessons |
| Cosmic Backscatter, 2023 ([10.1145/3626111.3628203](https://doi.org/10.1145/3626111.3628203)) | wvurail.org/dspira-lessons/BuildingHornTelescope_Overview |
| CHART paper, 2023 ([10.1088/1361-6552/ad0542](https://doi.org/10.1088/1361-6552/ad0542)) | wvurail.org/lightwork |
| Pyramidal horn paper, 2026 ([10.1007/s12036-026-10198-5](https://doi.org/10.1007/s12036-026-10198-5)) | wvurail.org/dspira-lessons |
| WVU dissertation, 2022 ([10.33915/etd.11352](https://doi.org/10.33915/etd.11352)) | GitHub: `os_radio_astro_hw`, `gr-radio_astro`; wvurail.org/dspira-lessons |
| Zenodo, December 2024 ([10.5281/zenodo.14583457](https://doi.org/10.5281/zenodo.14583457)) | GitHub: `gr-radio_astro`, tag `v2024.12-gr310` |
| Astronomical Journal, 2026 ([10.3847/1538-3881/aeab9c](https://doi.org/10.3847/1538-3881/aeab9c)) | GitHub: `DigitalNoiseSource`, tag `peacc_v1.0.0` |
| arXiv [2411.00057](https://arxiv.org/abs/2411.00057) | Seven LightWork memos: five at `lightwork/blob/master/memos/`, two at wvurail.org/lightwork |
| arXiv [2604.09859](https://arxiv.org/abs/2604.09859) | GitHub: `DigitalNoiseSource`; the first version links `rawice` |
| arXiv [2001.06526](https://arxiv.org/abs/2001.06526) | GitHub: `Optimization-of-Radio-Array-Telescopes-to-Search-for-Fast-Radio-Bursts` |

### Links by repository

| Repository | Linked from |
| --- | --- |
| `gr-radio_astro` | Many places: PhysicsOpenLab (the `gr38` branch and the wiki's install page), the RTL-SDR Blog, astronomy.me.uk, the GNU Radio mailing list, a student guide in Chile, and other people's projects |
| `dspira-lessons` | Many places: papers from 2022 to 2026, the NSF award page, talks for physics teachers, astronomy.me.uk, and the SARA list |
| `dspira` | Many places: the NSF award page, the 2018 GNU Radio Conference page, PhysicsOpenLab, and flyers |
| `lightwork` | Many places: the GNU Radio mailing list, astronomy.me.uk, and Glen Langston's repositories |
| `cra` | A few places: the NSF award page, the RTL-SDR Blog (2019), PhysicsOpenLab, and a CHART memo |
| `os_radio_astro_hw` | A few places: the 2018 GNU Radio Conference page and the 2022 dissertation |
| `transient-search`, first called `gr-transient` | Only the lab's own pages |
| `pilotproxy` | Kotekan's build and documentation |
| `RFIsher` | PyPI |
| `rf-bench-scripts`, `chime-antenna-tests`, `wvu-beamer-theme` | Nowhere found |
