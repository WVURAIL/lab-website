#!/usr/bin/env python3
"""
Check that the links on this site still work.

    bundle exec jekyll build
    python3 .github/scripts/check_links.py            # reads _site
    python3 .github/scripts/check_links.py --offline  # looks in _site, fetches nothing

Run it against a full Jekyll build. Internal links are checked by looking for
the file in _site, so a partial build reports its own missing pages as broken
links. For example, /feed.xml comes from the jekyll-feed plugin and is missing
from a build that did not run it. Sibling sites are the exception (see below).

PURPOSE

The build workflow checks that every page renders and that the data-driven
lists have entries. It does not check where the links go. Links to other
sites break when those sites move a page, with no change in this repository.

Three such links broke. The footer's "Lane Dept. of CSEE" link returned 404 on
every page until someone clicked it. The Reber Telescope link returned 404
because the observatory's own URL contains a typo. The GRCon18 slides returned
404 after a change of capitalisation.

The lessons repository has its own, larger version of this script. The two
sites are separate repositories with separate builds, so the script is copied
instead of shared through a package.

RESULTS

  BROKEN     Confirmed dead. Fails the run.
  CHECK      Could not be settled. Google Drive, Docs, YouTube and Mediasite
             return 200 for deleted or private items, and some hosts refuse
             scripts. A website whose front page fails too is down as a
             whole, which says nothing about one link. Sibling-site paths go
             here with --offline. Reported, never failed on.
  OK         Answered normally.

External links and sibling-site paths are sorted into these three. An
internal link passes if its file is in _site.

SIBLING SITES

The lab build adds /dspira/ and /lightwork/ from other repositories after
Jekyll runs. The weekly Links job builds only the lab, so it checks those
paths (SIBLING_PREFIXES) on the deployed server. They are fetched over HTTP
from this site's url, read from _config.yml, so a domain change needs no edit
here. With --offline they are listed as "sibling site, not checked" and never
failed on.

A status code alone cannot tell a working page from a soft 404.
"""

import argparse
import collections
import functools
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor

# Links to these have to work, even if the whole website is down.
OUR_SITES = {"rail.wvu.edu", "wvurail.org", "www.wvurail.org"}
TIMEOUT = 25
WORKERS = 8
UA = ("Mozilla/5.0 (compatible; wvurail-link-check/1.0; "
      "+https://rail.wvu.edu/)")

# Hosts whose 200 means little.
UNVERIFIABLE = ("drive.google.com", "docs.google.com", "forms.gle",
                "youtube.com", "youtu.be", "www.youtube.com",
                "mediasite.com", "wvu.mediasite.com", "linkedin.com",
                "www.linkedin.com", "twitter.com", "x.com")

# Status codes that mean the host refused a script. The page may still exist.
# 999 is LinkedIn's refusal of automated requests.
BOT_CODES = {401, 403, 405, 406, 418, 429, 503, 999}

# These paths are added after the lab-only build. The trailing slash keeps a
# local page whose path starts with these names in the local checks.
SIBLING_PREFIXES = ("/dspira/", "/lightwork/")

# The site's own url is read from this file, so a domain change needs no edit
# here. check_lesson_count.py hard-codes its domain and is listed in
# .github/CUTOVER.md for that reason.
CONFIG_YML = "_config.yml"


def urls_in(site):
    """Every href/src in the built site, with the pages they appear on."""
    found = collections.defaultdict(set)
    for dirpath, _, files in os.walk(site):
        for f in files:
            if not f.endswith(".html"):
                continue
            p = os.path.join(dirpath, f)
            page = p[len(site):].replace(os.sep, "/")
            text = open(p, encoding="utf-8", errors="replace").read()
            for u in re.findall(r'(?:href|src)="([^"]+)"', text):
                u = u.strip()
                if u.startswith(("mailto:", "tel:", "javascript:", "data:", "#")):
                    continue
                found[u].add(page)
    return found


def site_url(path=CONFIG_YML):
    """The site's own address, read from _config.yml without a YAML library.

    The line is `url: "https://rail.wvu.edu"`, quoted or not, comment or not.
    """
    text = open(path, encoding="utf-8").read()
    m = re.search(r"""^url:\s*["']?(https?://[^"'\s#]+)""", text, re.M)
    if not m:
        sys.exit(f"::error::no `url:` line found in {path}. Sibling-site links "
                 f"are fetched against it. This check reads it with a regex "
                 f"(no YAML library), so check the line's format.")
    return m.group(1).rstrip("/")


def website_is_down(url):
    """True if the front page of this website fails too. One link then proves nothing: the whole site is down."""
    parts = urllib.parse.urlsplit(url)
    if parts.hostname in OUR_SITES:       # our own sites have to work, so their links always count
        return False
    return front_page_fails(f"{parts.scheme}://{parts.netloc}/")


@functools.lru_cache(maxsize=None)
def front_page_fails(front_page):
    try:
        request = urllib.request.Request(front_page, headers={"User-Agent": UA})
        urllib.request.urlopen(request, timeout=TIMEOUT).close()
    except urllib.error.HTTPError as e:
        return e.code in (404, 410) or 500 <= e.code < 600
    except Exception:                                 # noqa: BLE001
        return True
    return False


def check(url):
    """Return ("ok", "check" or "broken", detail)."""
    verdict, detail = ask(url)
    if verdict == "broken" and website_is_down(url):
        return ("check", f"{detail}, the whole website is down")
    return (verdict, detail)


def ask(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA}, method="HEAD")
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
            return ("ok", r.status)
    except urllib.error.HTTPError as e:
        if e.code in BOT_CODES or e.code == 501:      # HEAD often unsupported
            try:                                      # so try a real GET
                req = urllib.request.Request(url, headers={"User-Agent": UA})
                with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
                    return ("ok", r.status)
            except urllib.error.HTTPError as e2:
                return (("check", e2.code) if e2.code in BOT_CODES
                        else ("broken", e2.code))
            except Exception as e2:                   # noqa: BLE001
                return ("check", type(e2).__name__)
        return ("broken", e.code)
    except Exception as e:                            # noqa: BLE001
        return ("check", type(e).__name__)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--site", default="_site")
    ap.add_argument("--offline", action="store_true")
    args = ap.parse_args()
    site = os.path.abspath(args.site)
    if not os.path.isdir(site):
        sys.exit(f"::error::{args.site} does not exist. Build the site first.")

    found = urls_in(site)
    internal = {u: p for u, p in found.items() if not urllib.parse.urlparse(u).netloc}
    external = {u: p for u, p in found.items() if urllib.parse.urlparse(u).netloc}

    # Internal links: check that the path exists in the built site. Sibling
    # sites are never in _site, so their paths are set aside and fetched below.
    broken_internal = []
    sibling = {}
    for u, pages in sorted(internal.items()):
        path = urllib.parse.urlparse(u).path
        if not path.startswith("/"):
            continue                                  # relative; rare here
        if (path + "/").startswith(SIBLING_PREFIXES):  # /dspira and /dspira/ alike
            sibling[u] = pages
            continue
        cand = [os.path.join(site, path.lstrip("/")),
                os.path.join(site, path.lstrip("/"), "index.html")]
        if not any(os.path.exists(c) for c in cand):
            broken_internal.append((u, sorted(pages)))

    print(f"{len(internal) - len(sibling)} internal links, "
          f"{len(sibling)} on sibling sites, {len(external)} external")

    results = {}
    fetch = {}                                        # link as written -> URL fetched
    if not args.offline:
        try:
            urllib.request.urlopen(
                urllib.request.Request("https://example.com",
                                       headers={"User-Agent": UA}), timeout=15)
        except Exception:                             # noqa: BLE001
            print("::warning::no internet connection. Checking internal links only.")
            args.offline = True
    if not args.offline:
        fetch = {u: u for u in external}
        if sibling:                                   # on this site's own domain
            base = site_url()
            fetch.update({u: base + u for u in sibling})
        with ThreadPoolExecutor(max_workers=WORKERS) as ex:
            for u, r in zip(fetch, ex.map(check, fetch.values())):
                host = urllib.parse.urlparse(fetch[u]).netloc.lower()
                if any(h in host for h in UNVERIFIABLE) and r[0] == "ok":
                    r = ("check", "host answers 200 for deleted content")
                results[u] = r
    else:
        # Not on disk and not fetched. Listed so the output shows they were skipped.
        results.update({u: ("check", "sibling site, not checked") for u in sibling})

    broken = {u: r for u, r in results.items() if r[0] == "broken"}
    unsure = {u: r for u, r in results.items() if r[0] == "check"}

    if unsure:
        print(f"\ncheck by hand ({len(unsure)}), not failed on:")
        for u, (_, why) in sorted(unsure.items()):
            print(f"  {fetch.get(u, u)}\n      {why}")

    if not broken and not broken_internal:
        print(f"\nno broken links."
              f"{'' if args.offline else f' {len(results) - len(unsure)} external and sibling-site links answered normally.'}")
        return 0

    print()
    for u, pages in broken_internal:
        print(f"::error::internal link goes nowhere: {u}")
        for p in pages[:4]:
            print(f"           on {p}")
    for u, (_, code) in sorted(broken.items()):
        print(f"::error::{code}: {fetch.get(u, u)}")
        for p in sorted(found[u])[:4]:
            print(f"           on {p}")
    return 1


if __name__ == "__main__":
    sys.exit(main())
