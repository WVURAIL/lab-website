# The DSPIRA lesson site

This folder holds what the pages of <https://rail.wvu.edu/dspira/> share: the look, the menus, the front pages, the help pages and the checks.
The teaching material is on the `new-site` branch of each of the three DSPIRA repositories:

| Section | Where to edit it | What is there |
| --- | --- | --- |
| Course | [dspira](https://github.com/WVURAIL/dspira/tree/new-site) | The seven labs, the lectures and slides, notebooks and analysis scripts, and the program's history |
| For teachers | [cra](https://github.com/WVURAIL/cra/tree/new-site) | Classroom activities, worksheets, teacher notes, and templates |
| Lessons | [dspira-lessons](https://github.com/WVURAIL/dspira-lessons/tree/new-site) | How to build, set up, and use a horn telescope |

The `main` branch of each of those repositories is the original site at wvurail.org. It stays as it is until July 2028.

To find the file behind a page, open the page and choose **Source on GitHub** at the bottom.
To add or change a lesson, read [CONTRIBUTING.md](CONTRIBUTING.md).

## How the site is put together

[`tools/assemble.py`](tools/assemble.py) copies this folder and the three branches into one folder. Jekyll builds that folder.
[`_data/parts.json`](_data/parts.json) lists the branches. Each file has one home: the script stops if two parts hold the same file.

The lab's [Publish Pages](https://github.com/WVURAIL/rail.wvu.github.io/actions/workflows/pages.yml) workflow does this every day at 09:17 UTC and after every change in this repository.
So a change on one of the three branches is online within a day. To publish it sooner, open that workflow and choose **Run workflow**.
If that run fails, nothing is published and the last good site stays online.
It does not repeat every check, so merge a lesson change only when its own check is green.

## Preview the site

You need Python 3, Git and Ruby 3.4. From the top of this repository:

```sh
python3 dspira/tools/assemble.py
cd _dspira
bundle install
bundle exec jekyll serve
```

Open <http://localhost:4000/dspira/>.

To see changes in your own copy of a branch, get the copy once, next to this repository, and name its folder:

```sh
git clone --branch new-site --single-branch https://github.com/WVURAIL/dspira-lessons.git ../dspira-lessons
python3 dspira/tools/assemble.py --lessons ../dspira-lessons
```

Run the second command again after each change, from the top of this repository.
For the other two branches, use `--course` with `dspira` and `--classroom` with `cra`.
If you fork one of them on GitHub, clear **Copy the `main` branch only**, because the lessons are on another branch.

Without internet, add `--offline` to use the other branches from the last run.
If the preview looks wrong, delete `_dspira` and start again.

Edit the original files, not the copies in `_dspira`. The preview leaves out the hardware documents, the notebook pages and the old download addresses.
[The tools guide](tools/README.md) shows how to add those and how to run the checks.

## What is in this folder

| Path | What it is |
| --- | --- |
| `index.html`, `pages/`, `categories/`, `tags/`, `forum/`, `all/` | The front page, the help pages, and the topic pages |
| `_data/` | The menu, the topics, the search words, and the lists of notebooks, hardware documents and old addresses |
| `_layouts/`, `_includes/`, `css/`, `assets/js/` | Page templates, styles and scripts |
| `assets/wvu-design-system/` | WVU's stylesheet. Publication removes the rules that no page uses |
| `images/` | Logos and the pictures on the front and topic pages |
| `tools/` | Scripts that put the site together, add the downloads and check the result |
| `docs/` | Records: [which repository holds what](docs/REPOSITORY_MAP.md), [what was retired](docs/ARCHIVE_RETIREMENT.md), and [where older files went](docs/CONTENT_CONSOLIDATION.md) |

The site is under the MIT [license](LICENSE), unlike the rest of this repository. [LICENSE.txt](LICENSE.txt) lists the parts that others wrote.
