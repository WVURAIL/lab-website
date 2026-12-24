---
layout: page
title: Parts and repositories
permalink: /repository-map/
lead: What each part is for, who it is for, and which repository holds its files.
meta_description: "See how the DSPIRA lessons, telescope software, amplifier, LightWork memos and pulsar search fit together, who each part is for, and where its files are."
---

You do not need a GitHub account to learn or to teach. The lessons and their worksheets are on this website. Use the repositories to change a page or to get the source files.

![How the parts fit together. Three parts are places to start: For teachers, for teachers who are planning a class; Course, for people who want to learn the subject; and Build a telescope, for classes, clubs and hobbyists. Some classroom activities, and Labs 6 and 7 of the course, use the telescope. The telescope uses an amplifier, ours or a bought one, and the telescope software. Some LightWork memos use Glen Langston's programs, which are part of that software. The pulsar search has a version there too.]({{ '/images/program/parts.png' | relative_url }}){: width="1440" height="1620"}

The course and some of the classroom activities use the telescope lessons. Those lessons use gr-rail to record the data, and an amplifier. Some LightWork memos use Glen Langston's programs, which are in gr-rail.

## Which repository holds what {#current-projects}

| Part | What it holds | Who it is for | Repository |
| --- | --- | --- | --- |
| [For teachers]({{ '/teach/' | relative_url }}) | Activities, worksheets and teacher notes | Teachers who are planning a class | [cra](https://github.com/WVURAIL/cra/tree/new-site) |
| [Course]({{ '/course/' | relative_url }}) | Seven labs in order, with lectures and slides | Teachers, students and hobbyists who want to learn the subject | [dspira](https://github.com/WVURAIL/dspira/tree/new-site) |
| [Build a telescope]({{ '/start/' | relative_url }}) | Lessons to build, set up and use a horn telescope | Classes, clubs and hobbyists who want a telescope | [dspira-lessons](https://github.com/WVURAIL/dspira-lessons/tree/new-site) |
| [Telescope software]({{ '/software/' | relative_url }}) | gr-rail: telescope programs and GNU Radio blocks | Observers and programmers | [gr-radio_astro](https://github.com/WVURAIL/gr-radio_astro/tree/new-site) |
| [Amplifier]({{ '/hardware/' | relative_url }}) | Design files and parts guide | People who make their own amplifier | [os_radio_astro_hw](https://github.com/WVURAIL/os_radio_astro_hw/tree/new-site) |
| [LightWork memos]({{ site.lab_url }}/lightwork/) | Numbered memos by Glen Langston and others | Telescope builders | [lightwork](https://github.com/WVURAIL/lightwork/tree/new-site) |
| [Pulsar search]({{ '/research-examples/' | relative_url }}) | Notebooks from 2019 that look for pulsars in simulated signals | Students and researchers | [gr-transient](https://github.com/WVURAIL/gr-transient/tree/new-site) |
| [The website]({{ site.lab_url }}/) | The lab's pages, and what the lesson pages share, such as the menus | Whoever maintains the website | [rail.wvu.github.io](https://github.com/WVURAIL/rail.wvu.github.io) |
{: .whole-words}

In all but the last, the current files are on the branch `new-site`, which these links open.

gr-rail has two groups of telescope programs. Both use the same blocks, so you [install one package]({{ '/install-software/' | relative_url }}).

- [`examples/dspira`](https://github.com/WVURAIL/gr-radio_astro/tree/new-site/examples/dspira): the classroom programs for these lessons
- [`examples/nsf`](https://github.com/WVURAIL/gr-radio_astro/tree/new-site/examples/nsf): Glen Langston's programs for hydrogen spectra and event detection, which some memos use

It also has Kevin Bandura's lightning detectors in [`examples/lightning`](https://github.com/WVURAIL/gr-radio_astro/tree/new-site/examples/lightning) and Andrew Dyck's pulsar search with simulated data in [`examples/transient`](https://github.com/WVURAIL/gr-radio_astro/tree/new-site/examples/transient).

## Contribute in the right place

Use the [lesson contribution guide]({{ '/newpost/' | relative_url }}) for classroom materials.
Use the [Telescope software]({{ '/software/' | relative_url }}) and [Amplifier]({{ '/hardware/' | relative_url }}) pages for telescope resources.

## Older names and links

gr-rail is the new version of the `gr-radio_astro` package. It also replaces `dspira-software` and `lightwork-software`.
The lesson pages were in one repository, `dspira-site`, until December 2026.
The original files stay on the `main` branch of each older repository, such as `gr-radio_astro`, so existing lesson plans and links keep working. They receive fixes only.
The list below shows where the updated copy of each file is.

Retained experiments and lab images are available as [historical material]({{ '/history/' | relative_url }}).

[Download the link map as JSON]({{ '/repository-links.json' | relative_url }}){: download=""}.

<details>
<summary>Find the updated copy of an older file</summary>
<div class="table-responsive">
<table class="table">
<caption>Older addresses and their updated copies</caption>
<thead><tr><th scope="col">Older address</th><th scope="col">Updated copy</th><th scope="col">Notes</th></tr></thead>
<tbody>
{% for entry in site.data.repository_links %}
<tr><td><code class="text-break">{{ entry.old | remove: 'https://' }}</code></td><td><a href="{{ entry.new }}">{{ entry.new | remove: 'https://' }}</a></td><td>{{ entry.behavior }}</td></tr>
{% endfor %}
</tbody>
</table>
</div>
</details>
