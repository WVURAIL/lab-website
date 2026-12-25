"""Draw .github/repositories.png, the chart in REPOSITORIES.md.

    python3 -m pip install matplotlib
    python3 .github/scripts/draw_repositories.py

ROWS below holds the words and arrows. Change them there and run it again.
"""
from pathlib import Path
import sys

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch, FancyBboxPatch

# Section, then: repository, linked from outside, old version (two lines), where the new
# version came from (rows of the same section), new version (its name on the website, then
# one or two lines). A repository with one version has no sources: its box is drawn on the left
# like a new version, and the words on the right have no box.
ROWS = [
    ('GNU RADIO', [
        ('gr-radio_astro', True, ('The shared library', 'Since 2017'), ('gr-radio_astro', 'transient-search'),
         ('Telescope software', "gr-radio_astro: Glen's programs, DSPIRA's", 'and the pulsar search')),
        ('transient-search', False, ('Pulsar search', 'Since 2019'), (),
         ('One version, on the branch main', 'A notebook with simulated', 'signals, notes and results')),
    ]),
    ('DSPIRA', [
        ('dspira', True, ('The summer course', 'Since 2017'), ('dspira', 'dspira-lessons'),
         ('Course', 'Seven labs, lectures', 'and slides')),
        ('dspira-lessons', True, ('Everything combined', 'Since 2020'), ('dspira-lessons',),
         ('Build a telescope', 'Lessons to build, set up', 'and use a horn telescope')),
        ('cra', True, ('The classroom', 'Since 2018'), ('dspira-lessons', 'cra'),
         ('For teachers', 'Activities, worksheets', 'and teacher notes')),
        ('os_radio_astro_hw', True, ('The amplifier', '2017'), ('os_radio_astro_hw',),
         ('Amplifier', 'Its design files', 'and parts guide')),
    ]),
    ('LIGHTWORK', [
        ('lightwork', True, ("Glen's memos", 'wvurail.org/lightwork'), ('lightwork',),
         ('LightWork memos', 'rail.wvu.edu/lightwork')),
    ]),
    ('THE LAB, IN TWO SEPARATE REPOSITORIES', [
        ('wvurail.github.io', True, ('wvurail.github.io', 'wvurail.org'), ('wvurail.github.io',),
         ('rail.wvu.github.io', 'rail.wvu.edu, and what', 'the DSPIRA pages share')),
    ]),
]
SEPARATE = ('RFIsher, pilotproxy, kotekan, rawice, DigitalNoiseSource,\n'
            'chime-antenna-tests, rf-bench-scripts, outrigger-tools,\n'
            'ads-b-flightpaths, wvu-beamer-theme and the FRB array paper')
BLUE, GOLD, GREY, INK, MID, FRAME = '#002855', '#EAAA00', '#E9EBEE', '#1B1F24', '#5B6570', '#8A94A0'
W, PAD, ROW, GAP, HEAD = 860, 30, 158, 14, 50
OX, OW = PAD + 16, 270              # the old version
NX = 444                            # the new version
NW = W - PAD - 16 - NX
TOP = 276
H = TOP + sum(HEAD + len(rows) * (ROW + GAP) + 6 for _, rows in ROWS) + 146

fig = plt.figure(figsize=(W / 100, H / 100), dpi=200)
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(0, W)
ax.set_ylim(H, 0)
ax.axis('off')


def box(x, y, w, h, fill, edge='none', r=12, lw=1.2, z=1):
    ax.add_patch(FancyBboxPatch((x + r, y + r), w - 2 * r, h - 2 * r, boxstyle=f'round,pad={r},rounding_size={r}',
                                fc=fill, ec=edge, lw=lw, zorder=z))


def text(x, y, words, size, color=INK, bold=False, ha='left', **kwargs):
    ax.text(x, y, words, fontsize=size, color=color, fontweight='bold' if bold else 'normal', ha=ha, va='center',
            family='DejaVu Sans', zorder=6, **kwargs)


def dot(x, y):
    ax.add_patch(Circle((x, y), 7.5, fc=GOLD, ec='none', zorder=6))


def arrow(x1, y1, x2, y2):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle='-|>', mutation_scale=17, color=MID, lw=2.2,
                                 shrinkA=0, shrinkB=0, zorder=5))


text(PAD, 44, "The lab's repositories", 23, BLUE, True)
box(PAD, 78, OX + OW - PAD, 88, '#C9CED4')
text((PAD + OX + OW) / 2, 107, 'OLD: main', 15, INK, True, 'center')
text((PAD + OX + OW) / 2, 139, 'Keeps working, fixes only', 11.4, ha='center')
box(NX, 78, W - PAD - NX, 88, BLUE)
text((NX + W - PAD) / 2, 107, 'NEW: new-site', 15, 'white', True, 'center')
text((NX + W - PAD) / 2, 139, 'Gets the improvements', 11.4, 'white', ha='center')
box(PAD + 1, 183, 24, 20, '#FAFBFC', FRAME, r=5, lw=1.4)
text(PAD + 38, 193, 'One repository', 11)
arrow(PAD, 221, PAD + 27, 221)
text(PAD + 38, 221, 'Where the new content came from', 11)
dot(PAD + 13, 249)
text(PAD + 38, 249, 'Papers, reports or other websites link to it', 11)
y = TOP
for section, rows in ROWS:
    ax.plot([PAD, W - PAD], [y, y], color='#D5D9DE', lw=1, zorder=1)
    text(PAD, y + 25, section, 12.2, MID, True)
    y += HEAD
    middle = {}
    for i, (name, linked, old, sources, new) in enumerate(rows):
        own = '.github.io' in name   # the two lab websites are repositories of their own
        row = y + i * (ROW + GAP)
        if not own:
            box(PAD, row, W - 2 * PAD, ROW, '#FAFBFC', FRAME, lw=1.4, z=2)
            text(OX + 2, row + 25, name, 13.4, MID, True)
        top = row + 48 if not own else row + 24
        middle[name] = top + 47
        box(OX, top, OW, 94, GREY if sources else 'white', 'none' if sources else BLUE, lw=2, z=3)
        text(OX + 18, top + 32, old[0], 13 if sources else 15, INK if sources else BLUE, True)
        text(OX + 18, top + 64, old[1], 11)
        if linked:
            dot(OX + OW - 12, row + 25) if not own else dot(OX + OW - 18, top + 20)
        if not sources:
            text(NX + 20, row + 44, new[0], 11.4, INK, True)
        else:
            box(NX, row + 16, NW, ROW - 32, 'white', BLUE, lw=2, z=3)
        shift = 13 if len(new) == 2 else 0
        if sources:
            text(NX + 20, row + 44 + shift, new[0], 15, BLUE, True)
        for n, line in enumerate(new[1:]):
            text(NX + 20, row + 78 + 26 * n + shift, line, 11)
    order = [row[0] for row in rows]
    for name, _, _, sources, _ in rows:
        for source in sources:
            step = order.index(source) - order.index(name)   # arrows from other rows land beside the straight one
            start = middle[source] + (0 if not step else -16 if step > 0 else 16)
            arrow(OX + OW + 4, start, NX - 5, middle[name] + (30 * step if step else 0))
    y += len(rows) * (ROW + GAP) + 6
box(PAD, y, W - 2 * PAD, 128, '#F6F7F8', '#C9CED4')
text(PAD + 20, y + 26, 'Separate projects', 12.6, INK, True)
text(PAD + 20, y + 78, SEPARATE, 11, linespacing=1.45)
fig.savefig(Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[1] / 'repositories.png',
            facecolor='white')
