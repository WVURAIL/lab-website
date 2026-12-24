---
layout: page
title: Pulsar search
permalink: /research-examples/
lead: For students and researchers who want to see how a search for pulsars works. The signals are simulated, so you need no telescope.
meta_description: "See how a search for pulsars works, in notebooks from 2019 with simulated signals. Read the notes and limitations, and download the reference data and diagrams."
---

A pulsar sends out regular radio pulses. On the way to us, dispersion delays the lower frequencies, and the search has to undo that delay.
This is research code from 2019, and the search has not been validated. Andrew Dyck developed it, with project setup and documentation by Pranav Sanghavi.

You can read the notebooks here. To run one of the three pulsar notebooks, you need about 10 GB of memory.
New to signal processing? Take the [course]({{ '/course/' | relative_url }}) first.

The notebooks are in [gr-transient](https://github.com/WVURAIL/gr-transient/tree/new-site), with the project's notes and records. The GNU Radio flowgraphs are in [gr-rail](https://github.com/WVURAIL/gr-radio_astro/tree/new-site/examples/transient).

[Original notebooks, pulse-detection code and observing records](https://github.com/WVURAIL/gr-transient/tree/new-site/reference/experiments) include a guide to the source revisions.

## Read a notebook

Read each notebook directly on DSPIRA. Each page includes a download for opening the example in Jupyter.

- [Pulsar simulation]({{ '/notebooks/pulsar-simulation/' | relative_url }})
- [Alternative background comparison]({{ '/notebooks/pulsar-background-comparison/' | relative_url }})
- [Earlier peak-search development]({{ '/notebooks/pulsar-search-development/' | relative_url }})
- [Bench data comparison]({{ '/notebooks/bench-development/' | relative_url }})

The [notebook catalog]({{ '/notebooks/' | relative_url }}) also includes the classroom examples.

Use Python 3, Jupyter, NumPy, SciPy, and Matplotlib.
Generated outputs use a local folder. The three pulsar notebooks have no saved outputs.
The bench comparison retains its original results but requires unavailable recordings.

## Reference datasets

These original binary files have no headers. Their original parameter labels were not independently verified. Download names now identify each processing stage.
Read the [format and provenance notes](https://github.com/WVURAIL/gr-transient/tree/new-site/examples/transients#reference-data) before interpreting them.

- [Pulse samples (download BIN)](https://raw.githubusercontent.com/WVURAIL/gr-radio_astro/new-site/examples/transient/data/signal-int16.bin)
- [Signal-to-noise output (download BIN)](https://raw.githubusercontent.com/WVURAIL/gr-transient/new-site/examples/transients/data/pulse-simulation-2019/snr.bin)
- [Correlation output (download BIN)](https://raw.githubusercontent.com/WVURAIL/gr-radio_astro/new-site/examples/transient/data/correlation.bin)
- [Dispersion trials (download BIN)](https://raw.githubusercontent.com/WVURAIL/gr-transient/new-site/examples/transients/data/pulse-simulation-2019/dispersed.bin)
- [Integrated spectra (download BIN)](https://raw.githubusercontent.com/WVURAIL/gr-transient/new-site/examples/transients/data/pulse-simulation-2019/integrated-fft.bin)
- [Noise samples (download BIN)](https://raw.githubusercontent.com/WVURAIL/gr-radio_astro/new-site/examples/transient/data/noise-int16.bin)

## Design references

- [Full detection flowgraph (download GRC)](https://raw.githubusercontent.com/WVURAIL/gr-radio_astro/new-site/examples/transient/dual-stream-detection.grc){: download="" data-download=""}
- [Full detection diagram (PNG)](https://raw.githubusercontent.com/WVURAIL/gr-transient/new-site/docs/images/transients/bench/dual-stream-detection.png)
- [Research notes and limitations](https://github.com/WVURAIL/gr-transient/tree/new-site/examples/transients)

The flowgraph uses blocks from gr-rail and reads the pulse and noise samples. [Install gr-rail]({{ '/install-software/' | relative_url }}), then open the flowgraph in the `examples/transient` folder of your copy, where the samples are.
The diagram shows the 2019 version. The [flowgraph guide](https://github.com/WVURAIL/gr-radio_astro/tree/new-site/examples/transient) lists the other flowgraphs and the changes.
For classroom telescope work, start with the [telescope software]({{ '/software/' | relative_url }}).
