#!/usr/bin/env python3
"""Add the hardware documents and the notebooks to the built site, and give each document link a file version."""
import argparse
import json
from pathlib import Path

from version_downloads import version_downloads
from publish_hardware import MANIFEST as HARDWARE_MANIFEST, publish_hardware
from publish_notebooks import MANIFEST as NOTEBOOK_MANIFEST, publish_notebooks


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--site', type=Path, default=Path('_site'))
    parser.add_argument('--hardware-revision', help='Hardware source commit; defaults to the newest one on new-site')
    parser.add_argument('--notebook-revision', help='Pulsar notebook source commit; defaults to the newest one on main')
    args = parser.parse_args()
    hardware = publish_hardware(args.site, json.loads(HARDWARE_MANIFEST.read_text()), args.hardware_revision)
    print(f"Published {len(hardware['files'])} hardware documents from {hardware['revision']}.")
    notebooks = publish_notebooks(args.site, json.loads(NOTEBOOK_MANIFEST.read_text()), args.notebook_revision)
    print(f"Published {len(notebooks['notebooks'])} notebook examples from their source files.")
    updated = version_downloads(args.site)
    print(f'Updated {updated} document links with file versions.')


if __name__ == '__main__':
    main()
