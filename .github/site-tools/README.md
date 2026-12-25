# Shared site tools

The Build workflow uses these tools on the whole website, and the DSPIRA site
workflow uses the stylesheet trimmer on the lessons.

Install dependencies and run the tests from the repository root:

```sh
python3 -m pip install -r .github/site-tools/requirements-checks.txt
python3 -m unittest discover -s .github/site-tools/tests -v
npm ci --prefix .github/site-tools
npm test --prefix .github/site-tools
```

Trim a built site's stylesheet:

```sh
node .github/site-tools/scripts/trim_styles.mjs _site assets/wvu-design-system/site.min.css
```

Check that every link inside a built website works:

```sh
python3 .github/site-tools/scripts/check_internal_links.py --site _site --url https://rail.wvu.edu/
```

The Build workflow runs this on the complete website. On your own computer `_site`
has only the lab's pages, so every link to /dspira/ and /lightwork/ is reported as
missing. Use this instead:

```sh
python3 .github/scripts/check_outside_links.py --offline
```

Two other scripts are in `.github/scripts/`: `check_outside_links.py` opens the links to other websites, and `check_lesson_count.py` compares the lesson count. They run every week.
