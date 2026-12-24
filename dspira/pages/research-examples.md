---
layout: page
title: Pulsar search
permalink: /research-examples/
lead: For students and researchers who want to see how a search for pulsars works. The signals are simulated, so you need no telescope.
meta_description: "See how a search for pulsars works, in a Python notebook with simulated signals. Read each step, run the search in GNU Radio, and see results from 2019."
---

A pulsar is a star that turns quickly and sends out radio waves in narrow beams. Each time a beam sweeps past us, we receive a pulse.
Space spreads each pulse out in time: its low frequencies arrive last. A search has to undo this delay.
How large the delay is depends on the pulsar, so the search tries many values and keeps the one that gives the strongest pulses.

This is research code from 2019, and the search has not been validated.
Andrew Dyck developed it at West Virginia University. Pranav Sanghavi set up and documented the project.

New to signal processing? Take the [course]({{ '/course/' | relative_url }}) first.

## Follow the search step by step

The notebook [Pulsar simulation]({{ '/notebooks/pulsar-simulation/' | relative_url }}) makes the pulses of a pulsar, adds noise, and finds the pulses again.
You can read it on this website. To run it, you need Python and about 5 GB of memory.

[How the search works](https://github.com/WVURAIL/transient-search/blob/main/docs/how-the-search-works.md) explains the same steps with pictures.

## Run it in GNU Radio

The [pulse search flowgraphs](https://github.com/WVURAIL/gr-radio_astro/tree/new-site/examples/transient) do the search with the blocks of gr-radio_astro. The simulated signals come with them.
[Install gr-radio_astro]({{ '/install-software/' | relative_url }}) first. The flowgraphs are in the folder `examples/transient` of your copy.

## What it found

The [results from 2019](https://github.com/WVURAIL/transient-search/blob/main/docs/results.md) show the search on simulated pulsars and on a recording of a real one, B0329+54.
They also show a try with the 40-foot telescope at Green Bank, which found no pulsar.

All files are in the repository [transient-search](https://github.com/WVURAIL/transient-search).
