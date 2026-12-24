# Contributing to DSPIRA

Teachers can send a Word document, shared document, or worksheet to rail@wvu.edu.
Start with the [submission guide](https://rail.wvu.edu/dspira/contribute/). GitHub is optional for lesson authors.

Choose the template that fits your contribution:

- [Word lesson template (.dotx)](https://rail.wvu.edu/dspira/assets/templates/wvu-dspira-lesson-template.dotx) for an editable classroom document.
- [Website lesson template (Markdown)](https://rail.wvu.edu/dspira/assets/templates/lesson-template.txt) for a lesson submitted through GitHub.

Use the submission guide's download links to save these files. Save the Markdown template as `lesson-template.md`.

## Choose the right place

Lessons are in three repositories, each on its `new-site` branch. Pick the one that fits your lesson:

- [dspira](https://github.com/WVURAIL/dspira/tree/new-site): the seven labs, the lectures and slides, the lesson notebooks and analysis scripts.
- [cra](https://github.com/WVURAIL/cra/tree/new-site): classroom activities, worksheets, teacher notes, and templates.
- [dspira-lessons](https://github.com/WVURAIL/dspira-lessons/tree/new-site): building, setting up, and using a telescope, including two horns together.

The menus, page templates, and checks are in the [`dspira` folder of rail.wvu.github.io](https://github.com/WVURAIL/rail.wvu.github.io/tree/main/dspira).
Other material has its own place:

- [gr-radio_astro](https://github.com/WVURAIL/gr-radio_astro/tree/new-site): gr-radio_astro, our GNU Radio blocks and telescope programs. The classroom's are in `examples/dspira`, Glen Langston's in `examples/nsf`, and the pulsar search in `examples/transient`.
- [os_radio_astro_hw](https://github.com/WVURAIL/os_radio_astro_hw/tree/new-site): board designs and fabrication files.
- [lightwork](https://github.com/WVURAIL/lightwork/tree/new-site): numbered technical memos.
- [transient-search](https://github.com/WVURAIL/transient-search): a notebook, notes, and results for finding pulsars and fast radio bursts.

`transient-search` has one branch, `main`. The others have `new-site` branches too, so choose `new-site` as the base of a pull request; GitHub suggests `main`.
`main` is the old version there, for people who still use it, and gets fixes only. `lightwork` is the exception: its `main` also gets each new memo until July 2028.

Link to the original application or hardware download instead of copying it.
Keep editable lesson originals with the lesson's other assets. Large datasets and
system images need a separate download location, linked from the lesson page.

## Submit a lesson with GitHub

1. Start from the [website lesson template](https://rail.wvu.edu/dspira/assets/templates/lesson-template.txt). Replace every prompt.
2. Save it under `_posts/` as `YYYY-MM-DD-short-name.md`, with today's date, on the `new-site` branch of the repository you chose above. A lesson with a later date stays hidden until that day.
   The short name is the address: `2026-12-24-building-a-horn.md` is at rail.wvu.edu/dspira/building-a-horn/. Use a few plain words, in lowercase with hyphens.
3. Set `title`, `summary`, `categories`, and `order`. For an activity with worksheets, also set `needs` and `handouts`, and `level` and `answers` if you know them: the [page for teachers](https://rail.wvu.edu/dspira/teach/) shows them.
4. Choose exactly one category from [`_data/modules.yml`](_data/modules.yml). `order` places the lesson within it: a larger number comes later, and gaps are fine. A topic can have lessons in more than one repository; the check says if a number is taken.
5. Put worksheets under `assets/worksheets/<lesson-slug>/`, with PDFs beside their editable originals.
   Put guides under `assets/lessons/<lesson-slug>/` and illustrations under `images/<topic>/`.
   Use lowercase filenames with hyphens.
6. Use `{{ '/assets/worksheets/<lesson-slug>/worksheet.pdf' | relative_url }}` for worksheet links.
7. Start section headings at `##`. The layout supplies the page's main heading.
   Write titles and headings in sentence case, with no closing period or colon.
   If the check rejects a real name, say so in the pull request. A maintainer adds it to [the list of names](tools/heading_names.txt) and runs the check again.
   End summaries and descriptions with a period.
8. Describe images with useful alt text. Keep prose sentences at 20 words or fewer.
9. Include author credit and source information. Preserve existing licenses and quoted material.
10. Open a pull request against `new-site`, not `main`. Describe the classroom testing performed.
11. After the lesson is online, change `materials.lesson_count` in [`_data/education.yml`](https://github.com/WVURAIL/rail.wvu.github.io/blob/main/_data/education.yml). The lab's pages show this number.

The checks build the whole site with your change. After the merge, the page is online within a day.
[Preview the site](README.md#preview-the-site) on your own computer when reviewing changes.

## Add a worksheet to an activity

1. In [cra](https://github.com/WVURAIL/cra/tree/new-site), put the Word file and its PDF in `assets/worksheets/<activity>/`, next to the ones already there.
2. On the activity's page in `_posts/`, add a link to the PDF.
3. Add both files to the activity's list in `_data/teaching_documents/classroom.json`. The downloads for teachers come from this list.
4. Open a pull request into `new-site`. Its check names a file or a list entry that is missing.

## Videos and printable materials

Embed lesson videos with the shared include. Give each video a descriptive title and its original YouTube URL.
Use `start=433` to begin at 7:13. For a playlist, replace `video` with `playlist` and use the playlist ID.
To play several videos in your own order, list the later video IDs in `next`, separated by commas.

```liquid
{% include youtube.html video="Oo28QCEZe_g" title="Setting up a horn telescope" url="https://youtu.be/Oo28QCEZe_g" %}
```

Wrap the include in `<figure class="lesson-video">` and `</figure>` on separate lines.
Use a unique figure ID when another sentence links to the video.
The title becomes a linked caption that also works in print. The player loads lazily.

Put short instructions directly on the lesson page.
Keep PDFs that serve a printing purpose, such as construction plans, worksheets, presentations, and teacher planning sheets.

## Worksheets, guides and slides

Every teaching document has two files with the same name: one to edit and a PDF to print, such as `worksheet.docx` and `worksheet.pdf`.
Start from the Word or PowerPoint template in the [teaching catalog](https://rail.wvu.edu/dspira/teaching-resources/). They have the page setup, the headings, the header and the footer.

- Use Arial. Equations and labels in diagrams may keep their own fonts.
- Keep the template's header, and the footer with the site address and page number. The colors are [WVU's](https://scm.wvu.edu/brand/visual-identity/): navy `#002855` and gold `#EEAA00`.
- Use real headings, lists and tables. Leave space for students' answers.
- Keep author credits, citations, image descriptions and source notices.
- Keep the size of printable models and technical drawings, and say how to print them.
- Change the editable file first, then export the PDF again, with Arial installed. Look at every page for cut-off text, missing symbols and broken equations.
- If the equations of an old slide come out wrong, export the PDF from PowerPoint itself.
- Add both files to the list in `_data/teaching_documents/` on the same branch. The teaching catalog shows them.
- On the lesson page, link to the PDF. The teaching catalog has the editable file.

Some figures are protected: the document check compares them with [`tools/teaching_figure_checks.json`](tools/teaching_figure_checks.json).
When you replace one, compare it with the original first, then change its entry there. This is [a change in two places](../MAINTAINING.md#a-change-in-two-places).

## Review and publication

A maintainer checks metadata, links, files, and accessibility structure. An educator
reviews the activity. The author checks a preview before the maintainer publishes it.
Record these reviews in the pull request or submission discussion.

These materials are public. Keep student records and restricted answer keys out of
the repository, issues, attachments, and preview. Teacher-only navigation does not
provide access control.

## Where files belong

The three repositories use the same folders. Put a file in the repository of the lesson that uses it.

| Folder | What goes there |
| --- | --- |
| `_posts/` | The lesson pages |
| `assets/worksheets/<lesson-slug>/` | Worksheets and their public answer keys, also a worksheet that is an image |
| `assets/lessons/<lesson-slug>/` | Guides, background handouts and teacher notes |
| `assets/lessons/lectures/<subject>/` | Lecture slides, in `dspira`. The README there lists presenters, authors and sources |
| `assets/lessons/astronomy-figures/` | Printable figures, in `dspira`, with their credits |
| `assets/templates/` | The Word, PowerPoint and Markdown templates, in `cra` |
| `images/<topic>/` | Pictures on the pages: figures, screenshots and photographs |
| `lesson-examples/` | Notebooks, analysis scripts and sample data of the lessons in the same repository |

- Look for the folder of your topic before you make a new one.
- Use lowercase file names with hyphens. Python files use underscores.
- Put a known year at the end of the name, such as `dark-matter-2018.pptx`. Do not guess a year.
- Keep credits, licenses and editable originals with their files.
- Programs, board designs and memos have [their own repositories](#choose-the-right-place). Link to them instead of adding a copy.

If you rename a lesson that is online, its address changes too. Add the old address to the `redirect_from:` line at the top of the lesson, so that old links still open it.
Most lessons already have this line. Keep what is in it and make a list: `redirect_from: [/LNA, /its-old-name/]`.
Links in other lessons must change too; the check names them.
A download has no such line. Keep its name when you replace it, because others may link to it.
