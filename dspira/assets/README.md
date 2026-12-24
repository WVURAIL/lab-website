# File organization guide

The three lesson repositories use the same folders on their `new-site` branches: [dspira](https://github.com/WVURAIL/dspira/tree/new-site), [cra](https://github.com/WVURAIL/cra/tree/new-site) and [dspira-lessons](https://github.com/WVURAIL/dspira-lessons/tree/new-site).
A resource goes in the repository of the lesson that uses it.

Choose a folder by the resource's purpose. Use lowercase names with hyphens for teaching files and images.
Keep printable worksheets beside their editable originals. Link labels on the website should describe the resource in ordinary language.

## Lessons and lectures

The lesson web pages live in `_posts` because Jekyll requires that directory.
Their `permalink` fields preserve public addresses independently of source filenames.

`lessons` holds instructional guides and background handouts, and `worksheets` the student exercises.
Many topics have a folder of the same name in both, and some also in `images`. Look for the folder of your topic before you make a new one.

Some of the folders in `lessons`:

| Folder | Contents |
| --- | --- |
| `electromagnetic-spectrum` | Background introduction to wavelengths and radiation |
| `horn-construction` | Horn, can, cradle, stand, and mini-horn construction instructions |
| `simple-spectrometer` | Spectrometer construction guide |
| `velocity-curve` | Unit outline and astronomy background handouts |
| `earth-motion`, `earth-orbit`, `milky-way`, `observation-planning` | Teacher notes of these activities |
| `software-setup`, `telescope-research` | Handouts for setting up and using a telescope |

`lessons/lectures` groups lecture slides by subject:

- `astronomy`: PDF lecture decks and editable institute slides.
- `digital-signal-processing`: institute DSP slides and the Fourier project.
- `radio-astronomy`: the Imaging and Deconvolution lecture.

Files sit directly in each subject folder. Known years go at the end of filenames, such as `dark-matter-2018.pptx`.
The lecture index records titles, credits, and available date information.
Do not infer a year for undated material. Original source notices remain with the lecture collection.
Printable teaching figures live in `lessons/astronomy-figures/` and retain their original rights and credits.
Teacher notes share their topic's lesson folder. Student activities belong in `worksheets/`.

The telescope equipment checklist and two-horn setup instructions now live directly on their lesson pages.
Their former PDF addresses remain available through pinned compatibility downloads.
Keep construction packets, slide decks, worksheets, and teacher planning sheets when their printable format serves the activity.

## Worksheets

`worksheets` contains student exercises and their companion answers. Some of its folders:

| Folder | Contents |
| --- | --- |
| `simple-spectrometer` | Five paired PDF and Word worksheets |
| `fourier-series` | Paired PDF and Word Fourier activity with graphs, masks and pulse sounds |
| `electromagnetic-spectrum` | Paired PDF and Word activity and answer key; original JPEGs retained |
| `velocity-curve` | Observation sheets, introductory exercises, and companion answers |
| `earth-motion`, `earth-orbit`, `milky-way`, `observation-planning` | Worksheets of these activities |

A complete worksheet belongs here even when its original format is an image.
An illustration used within a page belongs in `images/` instead.
Use a matching base name for editable and printable versions, such as `01-simple-waveform.docx` and `01-simple-waveform.pdf`.
Existing public answer keys stay with their worksheets. Keep restricted classroom materials outside this public repository.

## Teaching document style

Start new material with the Word template or PowerPoint template.
Open the template in the desktop application and save a working `.docx` or `.pptx` copy.
The Word file includes heading styles, a data table, and automatic page fields.
The PowerPoint file includes six named layouts with inherited branding and automatic slide numbers.
Use Home > New Slide to add a layout. Keep Arial text and the numbered footer.
Every page needs a navy header band with a gold rule, white 16-point WVU DSPIRA lettering, and the university name.
Fit the banner within the existing header space so worksheet content and diagrams do not move or shrink.
The colors follow [WVU's visual identity](https://scm.wvu.edu/brand/visual-identity/): navy `#002855` and gold `#EEAA00` for digital documents.
Arial is an [accepted Helvetica substitute](https://wvu.atlassian.net/wiki/spaces/ITS/pages/301465848) for editable classroom files.
Preserve author credits, diagrams, equations, and space for student answers.
Measuring models must retain their physical scale and include printing instructions.

Export the matching PDF with Arial installed. Inspect every page for wrapping, missing symbols, clipped figures, and blank pages.
Word theme fonts can override an explicit font, so check the exported PDF as well as the editable file.
Original equations and labels within diagrams may retain their mathematical typefaces.

Register each pair in the list in `_data/teaching_documents/`, on the same branch.
Reusable template downloads and their PDF previews are listed separately in `_data/teaching_templates.json` in cra.
Lesson pages link to PDFs; editable downloads appear only in the [teacher catalog](https://rail.wvu.edu/dspira/teaching-resources/).
Maintain these local teaching files instead of sending readers to older Google document copies.
External publications and historical research references retain their publisher's formatting.

After building the site, run the document checks. [The tools guide](../tools/README.md) shows how to set up Python for them.

```sh
python3 -m pip install -r tools/check-requirements.txt
python3 tools/check_teaching_documents.py --site _site --style
```

## Images and styles

[`images`](../images/) holds illustrations, screenshots, and photographs, grouped by topic.
The DSP lab folders use descriptive names such as `dsp-intro`, `fourier-series`, and `digital-filters`.
I/Q notebook figures live in `images/iq/`. Its separate stylesheet lives in `css/iq-notebook.css`.
The notebook page remains available at `/dspira/iq/`.

`images/branding/` holds logos and the social card; `images/program/` holds program photographs.
`images/modules/` contains module thumbnails.
`images/night-horn/` contains the nighttime horn photograph and its homepage display versions.
Photo and diagram bytes remain unchanged when files move.

## Templates and website files

- `templates`: branded Word and PowerPoint templates, PDF previews, and lesson planning and Markdown templates.
- [js](js/): website behavior.
- [wvu-design-system](wvu-design-system/): the vendored stylesheet, navigation script, and notices.
- [../css](../css/): lesson and notebook styles.
- ../lesson-examples: lesson notebooks, analysis scripts, figure generators, and sample data, using lowercase Python filenames.

## Files kept in other places

- [gr-rail](https://github.com/WVURAIL/gr-radio_astro/tree/new-site): GNU Radio blocks, flowgraphs, and telescope programs.
- [os_radio_astro_hw](https://github.com/WVURAIL/os_radio_astro_hw/tree/new-site/assembly): amplifier parts guides and component locations.
- [LightWork](https://rail.wvu.edu/lightwork/): technical memos.

Link to those resources instead of committing another copy here.
Keep original author credits, licenses, and editable files with their material.

The build copies the hardware PDFs and Word files listed in the [hardware publication manifest](../_data/hardware_publication.json) to `/dspira/assets/hardware/`.
Visitors can then read and download them on the lesson site. Edit the originals in [os_radio_astro_hw](https://github.com/WVURAIL/os_radio_astro_hw/tree/new-site).

## Old download addresses

`FilesUploaded`, `assets/teaching`, and the top-level `iq` folder are no longer source directories.
Their old public download and image addresses remain available.
[`_data/legacy_assets.json`](../_data/legacy_assets.json) records former paths and their maintained sources.
[`tools/publish_assets.py`](../tools/publish_assets.py) creates compatibility files after the Jekyll build.
Local aliases follow the current resource. Downloads owned elsewhere use pinned revisions with verified checksums.
Historical software copies and the older memo retain their original bytes through immutable commits.
No retired repository is required.

The build of the website runs this step. To run it yourself, in `_dspira`:

```sh
bundle exec jekyll build
python3 tools/test_publish_assets.py
python3 tools/test_publish_hardware.py
python3 tools/publish_assets.py --site _site
```

Update current links and the compatibility map whenever an existing resource moves.
The former twelve-byte `FilesUploaded/blankfile` placeholder was removed; substantive downloads remain available.

### Frozen compatibility files

Pinned downloads now come from [local snapshots](../tools/compatibility/README.md).
The publisher checks every SHA-256 before writing the historical file. Normal
aliases continue to follow the current published versions.
