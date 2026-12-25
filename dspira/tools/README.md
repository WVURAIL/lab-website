# Tools

These scripts put the lesson site together, add its downloads, and check the result.
The [DSPIRA site workflow](../../.github/workflows/dspira.yml) runs all the checks on every pull request, so you need them on your own computer only to find or repair a mistake.

Run the commands in `_dspira`, the folder that [`assemble.py`](assemble.py) writes. [Preview the site](../README.md#preview-the-site) shows how to make it.
Change a script or page in its original place, not in `_dspira`.

Some commands need Python packages. Make a place for them once, and activate it in each new terminal:

```sh
python3 -m venv ~/dspira-tools
. ~/dspira-tools/bin/activate
python3 -m pip install -r tools/check-requirements.txt -r tools/notebook-requirements.txt
```

On Ubuntu, run `sudo apt install python3-venv` first.

## Build the whole site

```sh
bundle exec jekyll build
python3 tools/publish_assets.py --site _site
```

The second command adds the hardware documents and the notebook pages. Run it again after each build.
It takes both from the newest commit on GitHub. To use another commit, add `--hardware-revision` or `--notebook-revision` with its full SHA.

## The checks

| Check | What it finds | When it fails |
| --- | --- | --- |
| `check_lessons.py` | A lesson with a wrong file name or topic, with a number or address that is taken, or with a setting that is there twice | Correct the top of the lesson, or its file name |
| `check_headings.py` | A title or heading that is not in sentence case, or ends in a period or colon | Correct it. Add a real name to `dspira/tools/heading_names.txt` |
| `check_math.py` | A displayed equation that would appear inside the line | Put a blank line above the opening `$$` and below the closing one |
| `check_links.py --offline --fail-on all` | A link to a page, heading, image or PDF that is not there | Correct the link. See [Links](#links) |
| `check_videos.py --site _site` | A video without a title or link, or one that is on a page twice | Use the shared [video include](../CONTRIBUTING.md#videos-and-printable-materials) |
| `check_teaching_documents.py --site _site --style` | A Word or PowerPoint file without its PDF, or one that does not follow the template | Correct the document or its list. See [the rules](../CONTRIBUTING.md#worksheets-guides-and-slides) |
| `check_notebook_pages.py --site _site` | A notebook page that differs from its notebook | Run `publish_assets.py` again |
| `export_assembly_guides.py --check` | A construction page that differs from its Word guide | Export it again. See [Construction guides](#construction-guides) |
| `check_layout.py --site _site` | A page that scrolls sideways on some screen | See [Layout and contrast](#layout-and-contrast) |
| `check_contrast.py --site _site` | Text that is hard to read on its background | Use another color on that page |
| `check_forum.rb _site` | A forum page without its links | Correct `_data/forum.yml`. Run this one with `ruby` |

Run each Python check with `python3 tools/` in front of its name. The checks with `--site` read the built site.
The files `test_*.py` and `test_*.js` test the scripts themselves. Run `python3 tools/NAME.py` or `node --test tools/NAME.js` after you change a script.

## Links

```sh
python3 tools/check_links.py              # all links, a few minutes
python3 tools/check_links.py --offline    # only links within the site
```

The report is in `link-report.md`. It has three groups:

- **Broken:** the page or video is gone. Replace the link.
- **Needs a human:** the script cannot tell. Google Drive and Mediasite answer "OK" for deleted files, and some websites refuse scripts. Open these links yourself.
- **OK:** nothing to do.

A link to a heading uses its text in lowercase, with hyphens for spaces and without punctuation: `#16-exercises` for "1.6. Exercises".

## Layout and contrast

Both checks open the pages in a browser. Install it once. They need the internet for the fonts:

```sh
python3 -m pip install playwright
python3 -m playwright install chromium
```

`check_layout.py` tests every page at eight widths, and the front page at every 10 pixels from 320 to 1440. `--fine` does that for every page.
The report names the widest element and the width where it is worst. Often it is one long word, a wide equation in a line of text, or a new entry in the menu.
`settling:` means that a page was too wide for a moment while it loaded. That is not a failure.

`check_contrast.py` uses the WCAG AA limits: 4.5 to 1, or 3 to 1 for large text. Teachers show these pages on projectors, where weak contrast is hard to read.
It does not test text on pictures.

## Notebooks

`_data/notebooks.json` lists the notebooks that are pages of the site.

- Each teaching notebook is in `lesson-examples/` in the repository of its lesson: `dspira`, `cra` or `dspira-lessons`. Change the `.ipynb` file there. Its small page is in `pages/` in the same repository.
- The pulsar notebook is on the branch `main` of [transient-search](https://github.com/WVURAIL/transient-search). Its small page is in `dspira/pages/` here.

The script shows the outputs that are saved in the notebook. It never runs the code.
Describe each plot for people who cannot see it, in the metadata of its output, under `dspira_alt`. Without this, the page has only a general description.

## Run the velocity curve notebook in the browser

[This lesson](https://rail.wvu.edu/dspira/notebooks/velocity-curve/) has a button **Run in browser**. It opens the notebook in JupyterLite, which needs no installation.
The first run gets Python packages from cdn.jsdelivr.net, pypi.org and files.pythonhosted.org. A school network may have to allow these addresses.

To build it, use 64-bit Linux. Run the first two commands in the environment `~/dspira-tools` from the top of this page, and the last two in a new Python 3.12 environment:

```sh
bundle exec jekyll build --config _config.yml,tools/velocity-lab.yml
python3 tools/publish_assets.py --site _site
python -m pip install --only-binary=:all: --require-hashes -r tools/velocity-lab-requirements.txt
python tools/build_velocity_lab.py --site _site
```

After an update of its packages, test it in a new browser profile:

1. Open the lesson, choose **Run in browser**, and run all cells. The amplitude is about −74.077 km/s.
2. In the CSV file, change 32.3 to 30.3 in the row for 160°. Save it and run all cells again. The amplitude is now about −74.376 km/s.
3. Reload the page. Your change is still there.

The packages in the browser are not the ones in the requirements file, so the build alone does not test them.
Update the licenses in `velocity-lab-notices/` if they changed.

## Construction guides

The pages for the horn, cradle and stand get their text and pictures from Word files in `assets/lessons/horn-construction/`, in `dspira-lessons`.
After you change a Word file, export its PDF. Then run this at the top of this repository, with the name of your copy of that branch:

```sh
python3 dspira/tools/export_assembly_guides.py --root ../dspira-lessons
```

Commit the documents, `_includes/assembly/` and `images/horn-construction/assembly/` together. Look at the pages before you publish them.
If you add or remove a picture, also change the list of picture names in the script.
The can lesson explains the same steps in more detail. Change it too when a size changes.

## Hardware documents

The amplifier documents come from the `new-site` branch of [os_radio_astro_hw](https://github.com/WVURAIL/os_radio_astro_hw/tree/new-site). Change them there.
To add one, put its path in `dspira/_data/hardware_publication.json`. Its address is then `/assets/hardware/` and that path.
To show a Word file and its PDF in the teaching catalog, also add them to `dspira/_data/hardware_documents.json`.
If a document is missing or damaged, the build stops and the last good website stays online.

## The sky-mapping scripts

The workflow also tests the scripts in `lesson-examples/sky-mapping/`. Their [guide](https://github.com/WVURAIL/dspira/blob/new-site/lesson-examples/sky-mapping/README.md#tests) has the commands.
