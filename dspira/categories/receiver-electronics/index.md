---
layout: category
category: Receiver electronics
redirect_from: /categories/telescope-hardware-setup/
lead: "Everything between the antenna and the laptop: the amplifier, the SDR, and the settings that match them."
meta_description: "Prepare the electronics for a DSPIRA horn telescope. Compare amplifiers and receivers, assemble the LNA, and connect the signal path."
---

A horn on a stand is an antenna, not yet a telescope. The receiver chain makes it a telescope. A **low-noise amplifier** on the can's probe boosts the faint signal until an SDR can detect it. A **software-defined radio** samples that signal and sends it to a computer over USB.

The amplifier largely determines telescope performance. It deserves careful attention. Build the DSPIRA amplifier from parts, or choose one of two ready-made modules. [Amplifier options]({{ '/lna/' | relative_url }}) compares them.

The SDR matters less. Several SDRs work, each with different sample rates and gains. Configure the spectrometer for your device. That is what the
source-block settings lesson is for.

Read this topic alongside
[Software setup]({{ '/categories/software-setup/' | relative_url }}), which
covers the programs the SDR feeds.
