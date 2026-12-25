# Looking after the lab's websites

Start here if you have taken over the lab's websites. You need write access to the lab's GitHub organization, [WVURAIL](https://github.com/WVURAIL).
Ask Kevin Bandura, who leads the lab, to add you.

## What is where

| Address | Where to edit it |
| --- | --- |
| [rail.wvu.edu](https://rail.wvu.edu) | This repository. [README.md](README.md) says which file holds what |
| [rail.wvu.edu/dspira](https://rail.wvu.edu/dspira/) | The `dspira` folder here, and the `new-site` branches of `dspira`, `cra` and `dspira-lessons`. See [dspira/README.md](dspira/README.md). The amplifier documents come from the `new-site` branch of `os_radio_astro_hw`, and the pulsar notebook from `transient-search` |
| [rail.wvu.edu/lightwork](https://rail.wvu.edu/lightwork/) | The [`new-site` branch of `lightwork`](https://github.com/WVURAIL/lightwork/tree/new-site) |
| [wvurail.org](https://wvurail.org) and its four smaller sites | The `main` branches of `wvurail.github.io`, `dspira`, `cra`, `dspira-lessons` and `lightwork` |

These five wvurail.org sites are the originals. Teachers still use them, and papers link to them. Fix what breaks there and change nothing else.
The one exception is a new LightWork memo, which goes on both branches of `lightwork`.

Where a repository has both, `main` is the old website and `new-site` is the new one. Never merge one into the other.
A pull request into `main` there changes wvurail.org within minutes, so for a lesson always choose `new-site` as the base.

The guides:

| Guide | What it is for |
| --- | --- |
| [README.md](README.md) | The lab's own pages: add a person, a paper or a page |
| [dspira/README.md](dspira/README.md) | How the lesson site is put together, and how to preview it |
| [dspira/CONTRIBUTING.md](dspira/CONTRIBUTING.md) | Add or change a lesson, a worksheet or slides |
| [dspira/tools/README.md](dspira/tools/README.md) | The checks of the lesson site, and what to do when one fails |
| [REPOSITORIES.md](.github/REPOSITORIES.md) | What each repository of the lab holds, and where new work goes |
| [OLD-WEBSITES.md](.github/OLD-WEBSITES.md) | The two domains, and how to retire wvurail.org in 2028 |
| [List of issues](https://github.com/WVURAIL/rail.wvu.github.io/issues) | What is still missing or needs a check, for all repositories of the lab |
| [Shared tools](.github/site-tools/README.md) and [WVU's stylesheet](assets/wvu-design-system/README.md) | Run the shared checks, and update the look |

## Put a change online

- **A change here:** open a pull request, wait for its checks, and merge it. The site is online a few minutes later.
- **A change on a `new-site` branch:** it goes online with the next daily run, at 09:17 UTC. To publish it sooner, open [Publish Pages](https://github.com/WVURAIL/rail.wvu.github.io/actions/workflows/pages.yml) and choose **Run workflow**.
- **To undo a change:** open its pull request, choose **Revert**, and merge the new pull request. If it had none, run `git revert COMMIT` in your copy of that branch and push.
  After a change on a `new-site` branch, also choose **Run workflow** as above. Otherwise the mistake stays online until the next daily run.

If the Publish Pages run fails, nothing is published and the last good site stays online.
It does not repeat every check, so merge a lesson change only when its own check is green.

### A change in two places

Some changes need both a lesson branch and the `dspira` folder: a renamed topic, a renamed lab of the course, or a new version of a protected figure.
Open both pull requests. Each check fails until the other one is merged.
Merge the lesson branch first, run the failed check of the other one again, and merge it right away. The website cannot be updated in between.

### A new LightWork memo

Until July 2028 a new memo goes on both branches of `lightwork`. The [guide there](https://github.com/WVURAIL/lightwork/blob/new-site/CONTRIBUTING.md) has the steps.
The memo is on rail.wvu.edu/lightwork after the next daily run.
If a mistake in `lightwork` stops the website from updating, revert it there. You can also set `ref:` for `lightwork` in [build.yml](.github/workflows/build.yml) to the last good commit for a while.

### See how a page used to look

On a lesson page, choose **Source on GitHub** at the bottom, then **History**.
The lab's own pages have no such link: find the page's file with the [table in README.md](README.md#how-the-site-is-organized), open it on GitHub, and choose **History**.
For a lesson page before December 24, 2026, open the [history of the old repository](https://github.com/WVURAIL/dspira/commits/3bd6d342fbb2482df2087af53796071afe6f0561), pick a date, and choose **Browse files**.
[Repositories that are gone](.github/REPOSITORIES.md#repositories-that-are-gone) says where other old files are.

## Someone reports a mistake on an old page

1. Find the same page on rail.wvu.edu. [old-addresses.csv](.github/old-addresses.csv) gives the new address. A row that ends in `*` covers everything below it. Where it says "likely", open both pages and compare them.
   If the mistake is there too, correct it: a lesson or a memo on `new-site`, a page of the lab in this repository.
2. Change the old page only if it stops people from working: a link that does not open, a missing download, or a step that fails.
   The first part of the address names the repository: wvurail.org/cra/ is `cra`. The pages directly under wvurail.org are in `wvurail.github.io`. If the repository has a branch called `fixes`, look there first: the correction may already be waiting for review. Otherwise edit the file on `main`.
   Do not rename or remove anything there, because others link to it. Before you push, this command must print nothing:

   ```sh
   git diff --name-status --diff-filter=DR origin/main
   ```

3. Reply with the address of the new page.

## When a check fails

| Workflow | Runs | What a failure means |
| --- | --- | --- |
| Publish Pages | Daily, and after every change here | The site did not update. Open the run and choose **Re-run failed jobs** once, because a download can fail for a moment. If it fails again, the failed step names the file. Correct or revert the last change to it, here or in `dspira`, `cra`, `dspira-lessons`, `lightwork`, `os_radio_astro_hw` or `transient-search` |
| Build, DSPIRA site | On pull requests | The change would break a page. Fix it before merging |
| Check, on a lesson branch | On pull requests and every change there | The change breaks a rule for lesson pages. It can still go online with the next daily run, so fix it or revert it |
| Validate memos in `lightwork`, Check gr-radio_astro, Check links in `transient-search` | On every change there | The change has a mistake. Correct it or revert it |
| Links | Sundays | A link stopped working. Replace it. If a whole website is down, the report lists its links and the run does not fail |
| Lesson count and modules | Mondays | Someone added or removed a lesson. Update `materials.lesson_count` in `_data/education.yml` |
| Old websites | Daily | One of the wvurail.org sites is offline. The message shows the command that publishes it again. It needs the [GitHub CLI](https://cli.github.com): install it and run `gh auth login` once |

Dependabot opens pull requests when a package or a GitHub action has a new version. In this repository, small updates merge by themselves and larger ones wait for you. In the other repositories, all of them wait for you.
It does not update `transient-search`, `rf-bench-scripts`, `outrigger-tools`, `ads-b-flightpaths`, or the `new-site` branches of `dspira`, `cra`, `dspira-lessons`, `lightwork` and `gr-radio_astro`. Check those once a year.
It cannot update the npm package in `.github/site-tools` either, because GitHub refuses its changes there.
A failed run called `npm_and_yarn in /.github/site-tools` means that a new version is out. Install it with `npm install --prefix .github/site-tools --save-dev --save-exact purgecss@latest` and open a pull request.
To update a Ruby package of the lessons yourself, run `bundle update NAME` in the `dspira` folder, not in `_dspira`.

## When GitHub refuses a push

GitHub searches the lab's public repositories for keys and tokens that it recognizes.
It refuses a push that holds one of the common kinds. The message names the commit and the file.
Take the key out of every commit that holds it and push again. Do not use the link in the message that lets the push through.
When GitHub finds a key that is already online, it alerts the organization's owners. Replace that key where it was issued, because removing it from a repository does not make it secret again.

A new repository starts without these checks. Under **Settings**, **Advanced Security**, turn on Dependabot alerts and Dependabot security updates, then Secret Protection with Push protection, Generic patterns and Validity checks.

## Take over from someone

1. **Make the emails reach you.** GitHub sends the failures of a scheduled workflow to the person who last changed its schedule.
   Change the minute in the `cron:` line of [pages.yml](.github/workflows/pages.yml), [links.yml](.github/workflows/links.yml), [lesson-count.yml](.github/workflows/lesson-count.yml) and [old-websites.yml](.github/workflows/old-websites.yml), and commit from your own account.
   Then turn on email for failed workflows in your GitHub notification settings.
   To hear about new lessons, corrections and questions, open `rail.wvu.github.io`, `dspira`, `cra`, `dspira-lessons`, `gr-radio_astro` and `lightwork` on GitHub and choose **Watch**, then **All Activity**.
2. **Check who owns the organization.** Its [People page](https://github.com/orgs/WVURAIL/people) lists the owners. Keep at least two who work at the university.
3. **Find out who can get into each account** in the table below, and make sure that two people can. If you don't know who holds one, ask Kevin Bandura.

| Account | What it is for |
| --- | --- |
| Squarespace | The registration of wvurail.org |
| WVU ITS help desk | The address rail.wvu.edu |
| rail@wvu.edu | The lab's email address on the websites. The old sites show an older Gmail address until the pull requests from `fixes` are merged |
| YouTube, DSPIRA channel | The lesson videos |
| Google Drive | The USB and Raspberry Pi images, and other files that lessons link to |
| WVU Mediasite | 24 recorded lectures that the course links to |
| PyPI, project `rfisher` | New versions of RFIsher |
| Zenodo | Archives each GitHub release of the lab's repositories and gives it a DOI |

The fonts come from the Adobe Fonts project of the WVU Design System (`yys7vri`), so the lab needs no account for them. If they stop loading, copy the current address from the [Design System](https://designsystem.wvu.edu/).

## Dates and routine

- **Once a month:** check that [Publish Pages](https://github.com/WVURAIL/rail.wvu.github.io/actions/workflows/pages.yml) ran today. GitHub stops scheduled workflows after 60 days without a commit in the repository. The page of each workflow then has a button that turns it on again. Four run on a schedule: Publish Pages, Old websites, Links, and Lesson count and modules.
- **Watch the size.** GitHub allows 1 GB for the whole website, and about 430 MB of it was free in December 2026.
  Publish Pages prints the size in its step "Publish the lessons at /dspira/". Put videos on YouTube, not in a repository.
- **Before May 22, 2027:** renew wvurail.org through May 22, 2029. The [public record](https://rdap.org/domain/wvurail.org) shows the current date next to "expiration".
- **July 1, 2028, and May 22, 2029:** retire the wvurail.org sites. [OLD-WEBSITES.md](.github/OLD-WEBSITES.md) has the steps, and lists the papers that link to these sites.

## What you must never delete

- **In `dspira`, `cra`, `dspira-lessons`, `lightwork` and `os_radio_astro_hw`:** the branches `main` and `new-site`.
- **In `gr-radio_astro`:** the branches `main`, `new-site`, `gr38` and `gr37-maint`. The last two are for older versions of GNU Radio.
- **In `transient-search`, `wvurail.github.io` and this repository:** the branch `main`.
- **In any repository:** a branch called `fixes`, until its pull request is merged into `main`. It holds corrections that wait for review.
- **The repositories that papers link to**, such as `DigitalNoiseSource`, `rawice` and `Optimization-of-Radio-Array-Telescopes-to-Search-for-Fast-Radio-Bursts`. [This table](.github/OLD-WEBSITES.md#links-that-cannot-change) lists them.
- **In every repository:** the tags. Releases, Zenodo records, papers or documents point to them.
- **In every repository:** the saved versions under `refs/archive/`. GitHub does not show them in its list of branches or tags. [Repositories that are gone](.github/REPOSITORIES.md#repositories-that-are-gone) shows how to see them.

`main` is what teachers and papers link to. The new website is built from `new-site`: if that branch is deleted or renamed in one of these repositories, nothing can be published until it is back.

Don't rewrite commits that are already on these branches (no force push). People update their copies with `git pull`, which then stops.

An organization owner can restore a deleted repository for 90 days, under **Deleted repositories** in the organization's settings.
