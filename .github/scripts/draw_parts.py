"""Draw the picture of the parts, who each one is for, and what uses what.

    python3 -m pip install matplotlib
    python3 .github/scripts/draw_parts.py

It writes two files. PARTS and ARROWS below hold the words of both. Change them there and run it again.
    dspira/images/program/parts.png   for the website
    .github/parts.png                 for REPOSITORIES.md, with the names of the repositories
If you change the words, also change the alternative text where the pictures are shown.
"""
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

LEFT, RIGHT, FULL = (20, 320), (380, 320), (20, 680)   # x and width of a box
# Row, place, a place to start, name, who it is for, repository
PARTS = [
    (0, LEFT, True, 'For teachers', 'For teachers who are\nplanning a class', 'cra'),
    (0, RIGHT, True, 'Course', 'For people who want\nto learn the subject', 'dspira'),
    (1, FULL, True, 'Build a telescope', 'For classes, clubs and hobbyists', 'dspira-lessons'),
    (2, LEFT, False, 'Amplifier', 'For people who make\ntheir own', 'os_radio_astro_hw'),
    (2, RIGHT, False, 'Telescope software', 'For observers and\nprogrammers', 'gr-radio_astro'),
    (3, LEFT, False, 'Pulsar search', 'For students and\nresearchers', 'transient-search'),
    (3, RIGHT, False, 'LightWork memos', 'For telescope builders', 'lightwork'),
]
# From row and x, to row and x, label, x of the label, side of the label that this x is on
ARROWS = [
    (0, 84, 1, 84, 'some activities', 104, 'left'),
    (0, 444, 1, 444, 'Labs 6 and 7', 464, 'left'),
    (1, 84, 2, 84, 'ours, or a bought one', 104, 'left'),
    (1, 444, 2, 444, 'records the data', 464, 'left'),
    (3, 300, 2, 410, 'has a version there', 312, 'right'),
    (3, 490, 2, 490, "some memos\nuse it", 510, 'left'),
]
LEGEND = 'Blue: start here. An arrow points to what a part uses.'
WEBSITE = 'rail.wvu.edu shows them all.\nIts repository is rail.wvu.github.io.'
BLUE, INK, MID, PALE = '#002855', '#1B1F24', '#5B6570', '#C9CED4'
W, TOP, GAP = 720, 54, 92           # width, start of the first row, space between rows
NAME, WORDS, SMALL = 26, 24, 22.5   # letter sizes, in the units of the drawing


def draw(path, height, box, repositories):
    fig = plt.figure(figsize=(W / 100, height / 100), dpi=200)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, W)
    ax.set_ylim(height, 0)
    ax.axis('off')

    def text(x, y, words, size, color=INK, bold=False, ha='center'):
        ax.text(x, y, words, fontsize=size * 0.72, color=color, fontweight='bold' if bold else 'normal', ha=ha, va='center',
                family='DejaVu Sans', linespacing=1.2, zorder=6)

    def top(row):
        return TOP + row * (box + GAP)

    for row, (x, w), start, name, who, repository in PARTS:
        r = 12
        ax.add_patch(FancyBboxPatch((x + r, top(row) + r), w - 2 * r, box - 2 * r,
                                    boxstyle=f'round,pad={r},rounding_size={r}',
                                    fc=BLUE if start else 'white', ec=BLUE, lw=2, zorder=3))
        lines = who.count('\n') + 1
        used = 34 + 28 * lines + (32 if repositories else 0)     # height of the words, to center them
        y = top(row) + (box - used) / 2
        text(x + w / 2, y + 15, name, NAME, 'white' if start else BLUE, True)
        text(x + w / 2, y + 36 + 14 * lines, who, WORDS, 'white' if start else INK)
        if repositories:
            text(x + w / 2, y + 36 + 28 * lines + 18, repository, SMALL - 0.5, PALE if start else MID)
    for source, x1, target, x2, label, x, side in ARROWS:
        down = target > source
        y1 = top(source) + (box + 3 if down else -3)
        y2 = top(target) + (-4 if down else box + 4)
        ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle='-|>', mutation_scale=22, color=MID, lw=2.6,
                                     shrinkA=0, shrinkB=0, zorder=5))
        text(x, (y1 + y2) / 2, label, SMALL, ha=side)
    text(W / 2, 27, LEGEND, SMALL)
    if repositories:
        text(W / 2, top(3) + box + 44, WEBSITE, SMALL)
    fig.savefig(path, facecolor='white')
    plt.close(fig)


root = Path(__file__).resolve().parents[2]
draw(root / 'dspira/images/program/parts.png', 810, 116, False)
draw(root / '.github/parts.png', 1002, 146, True)
