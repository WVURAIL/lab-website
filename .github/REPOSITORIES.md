# The lab's repositories

The lab's telescope projects have eight repositories. Seven hold one part each; the eighth is the website, which shows them all.

![How the parts fit together. Three parts are places to start: For teachers, for teachers who are planning a class; Course, for people who want to learn the subject; and Build a telescope, for classes, clubs and hobbyists. Some classroom activities, and Labs 6 and 7 of the course, use the telescope. The telescope uses an amplifier, ours or a bought one, and the telescope software. Some LightWork memos use Glen Langston's programs, which are part of that software. The pulsar search has a version there too. The repositories are cra, dspira, dspira-lessons, os_radio_astro_hw, gr-radio_astro, lightwork and gr-transient. The website, rail.wvu.github.io, shows them all.](parts.png)

## What each one is for

| Repository | On the website | What it holds | Who it is for |
| --- | --- | --- | --- |
| [`cra`](https://github.com/WVURAIL/cra/tree/new-site) | [For teachers](https://rail.wvu.edu/dspira/teach/) | Activities, worksheets and teacher notes | Teachers who are planning a class |
| [`dspira`](https://github.com/WVURAIL/dspira/tree/new-site) | [Course](https://rail.wvu.edu/dspira/course/) | Seven labs in order, with lectures and slides | Teachers, students and hobbyists who want to learn the subject |
| [`dspira-lessons`](https://github.com/WVURAIL/dspira-lessons/tree/new-site) | [Build a telescope](https://rail.wvu.edu/dspira/start/) | Lessons to build, set up and use a horn telescope | Classes, clubs and hobbyists who want a telescope |
| [`gr-radio_astro`](https://github.com/WVURAIL/gr-radio_astro/tree/new-site) | [Telescope software](https://rail.wvu.edu/dspira/software/) | gr-rail: telescope programs and GNU Radio blocks | Observers and programmers |
| [`os_radio_astro_hw`](https://github.com/WVURAIL/os_radio_astro_hw/tree/new-site) | [Amplifier](https://rail.wvu.edu/dspira/hardware/) | Design files and parts guide | People who make their own amplifier |
| [`lightwork`](https://github.com/WVURAIL/lightwork/tree/new-site) | [LightWork memos](https://rail.wvu.edu/lightwork/) | Numbered memos by Glen Langston and others on telescopes they built and tested | Telescope builders |
| [`gr-transient`](https://github.com/WVURAIL/gr-transient/tree/new-site) | [Pulsar search](https://rail.wvu.edu/dspira/research-examples/) | Notebooks from 2019 that look for pulsars in simulated signals, with older notes and records | Students and researchers |
| [`rail.wvu.github.io`](https://github.com/WVURAIL/rail.wvu.github.io) | [rail.wvu.edu](https://rail.wvu.edu/) | The website, which shows all of the above | Whoever maintains the website |

They build on each other. The course and some of the classroom activities use the telescope lessons.
Those lessons use gr-rail to record the data, and an amplifier: the one in `os_radio_astro_hw`, or a bought one.
Some memos in `lightwork` use Glen Langston's programs, which are in gr-rail.

The other repositories:

| Repository | What it holds |
| --- | --- |
| [`wvurail.github.io`](https://github.com/WVURAIL/wvurail.github.io) | The old lab website, wvurail.org, online until July 2028. Fixes only. Do not confuse it with `rail.wvu.github.io` |
| [`RFIsher`](https://github.com/WVURAIL/RFIsher) | How much radio interference a 21 cm survey can tolerate in each channel |
| [`pilotproxy`](https://github.com/WVURAIL/pilotproxy) | A detector for digital TV interference in radio telescope data |
| [`kotekan`](https://github.com/WVURAIL/kotekan) | The lab's copy of the software that CHIME and other telescopes process their data with |
| [`rawice`](https://github.com/WVURAIL/rawice) | Python tools for raw data from ICE boards |
| [`DigitalNoiseSource`](https://github.com/WVURAIL/DigitalNoiseSource) | A digital noise source for calibrating telescope beams |
| [`chime-antenna-tests`](https://github.com/WVURAIL/chime-antenna-tests) | Measurements of CHIME antennas, with the scripts |
| [`rf-bench-scripts`](https://github.com/WVURAIL/rf-bench-scripts) | Scripts for the instruments on the lab's bench |
| [`wvu-beamer-theme`](https://github.com/WVURAIL/wvu-beamer-theme) | A slide theme in WVU's colors, for LaTeX |
| [`Optimization-of-Radio-Array-Telescopes-to-Search-for-Fast-Radio-Bursts`](https://github.com/WVURAIL/Optimization-of-Radio-Array-Telescopes-to-Search-for-Fast-Radio-Bursts) | The code and text of a paper on choosing dishes for finding bursts |

## Two versions

Seven of the lab's older repositories hold two versions of their project:

- **`main`** is the old version. Teachers, papers and other websites link to it, so it gets fixes only.
- **`new-site`** is the new version, which goes with the new website, rail.wvu.edu. It gets all improvements.

This chart shows the two versions, and where the new content came from:

![Chart of the lab's repositories. Seven older repositories keep their old version on the branch main and their new version on the branch new-site. Arrows show where the new content came from. The new version of gr-radio_astro, called gr-rail, came from gr-radio_astro and gr-transient. The pulsar notebooks came from gr-transient. dspira-lessons was split into three: the course, now in dspira, the telescope lessons, which stay in dspira-lessons, and the classroom material, now in cra. The course also has material from dspira, and the classroom part from cra. The amplifier designs stay in os_radio_astro_hw, and Glen Langston's memos in lightwork. The lab's website moved from wvurail.github.io to rail.wvu.github.io.](repositories.png)

`dspira-lessons` combined the course and the classroom activities with its own telescope lessons. In the new version, each of the three is back in the repository that began it.
The lecture slides came straight from `dspira`, and most of the handouts from `cra`.

## Where things go

These have the new version on `new-site`:

| You have | Put it in |
| --- | --- |
| A classroom activity or a worksheet | [`cra`](https://github.com/WVURAIL/cra/tree/new-site) |
| A lesson, plan or drawing for building or using a telescope | [`dspira-lessons`](https://github.com/WVURAIL/dspira-lessons/tree/new-site) |
| A signal processing lab or a lecture | [`dspira`](https://github.com/WVURAIL/dspira/tree/new-site) |
| A script or notebook that belongs to a lesson | The repository of that lesson |
| A GNU Radio block, flowgraph or program | [`gr-radio_astro`](https://github.com/WVURAIL/gr-radio_astro/tree/new-site). The package there is called gr-rail |
| A design for an amplifier or another circuit board | [`os_radio_astro_hw`](https://github.com/WVURAIL/os_radio_astro_hw/tree/new-site) |
| A notebook for finding pulsars or fast radio bursts | [`gr-transient`](https://github.com/WVURAIL/gr-transient/tree/new-site) |
| A LightWork memo | [`lightwork`](https://github.com/WVURAIL/lightwork/tree/new-site), and its `main` until July 2028 |

For a pull request there, choose `new-site` as the base. GitHub suggests `main`.

These have only `main`:

| You have | Put it in |
| --- | --- |
| A page of rail.wvu.edu, or the look and the menus of the lesson pages | This repository |
| A script for an instrument on the bench | [`rf-bench-scripts`](https://github.com/WVURAIL/rf-bench-scripts) |
| Code for a paper or another instrument | A repository of its own |

## Rules

1. **Before you change an old version, ask:** could this stop a teacher who follows last year's lesson, or who updates their copy? If so, leave it.
2. **Do not rename, move or delete** the older repositories or their branches. Their website addresses are in papers, which [PUBLISHED_LINKS.md](PUBLISHED_LINKS.md) lists. The new website is built from `new-site`.
3. **Name a new repository for what it holds.** None is for "everything else".

## How it came about

GitHub gives each repository one website, so every new site became a new repository.

| Started | Repository | By | What for |
| --- | --- | --- | --- |
| June 2017 | `dspira` | Pranav Sanghavi, Kevin Bandura | Labs and lectures of the summer course for teachers |
| July 2017 | `gr-radio_astro` | Kevin Bandura | One GNU Radio library, with the programs of Glen Langston and of DSPIRA |
| October 2017 | `os_radio_astro_hw` | Kevin Bandura | The amplifier design |
| October 2018 | `cra` | John Makous | Classroom radio astronomy, by and for teachers |
| June 2019 | `gr-transient` | Andrew Dyck | A summer's search for pulsars |
| January 2020 | `lightwork` | Kevin Bandura, Glen Langston | Glen Langston's memos |
| July 2020 | `dspira-lessons` | Pranav Sanghavi, John Makous and other teachers | `dspira` and `cra` combined, with step-by-step telescope lessons |

The new versions were made in the fall of 2026. For a while some had repositories of their own.
[ARCHIVE_RETIREMENT.md](../dspira/docs/ARCHIVE_RETIREMENT.md) says what became of each and where its history is.

`scripts/draw_parts.py` draws the first picture, and `scripts/draw_repositories.py` the chart.

If the audience of a part changes, change it in all these places:

- this page, and the first picture. The picture's text for screen readers is here, in `dspira/index.html` and in `dspira/pages/repository-map.md`
- the lesson site's front page, `dspira/index.html`, and `dspira/pages/repository-map.md`
- the top of the part's own page: `pages/teach.md` in `cra`, `pages/course.md` in `dspira`, `pages/software.md` and `pages/hardware.md` in `dspira-lessons`, `dspira/pages/start.md` and `dspira/pages/research-examples.md` here, and `index.html` in `lightwork`
- the line "Who it is for" in the part's README
- the short description of its repository on GitHub

If its name changes, also change the lesson site's menu and footer, `_pages/education.html`, the chart, and the table in the READMEs of the other seven repositories.
