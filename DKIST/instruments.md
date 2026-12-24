# DKIST: Daniel K. Inouye Solar Telescope

The Daniel K. Inouye Solar Telescope (DKIST) is the world's largest and
most powerful solar telescope, with a 4.24-meter primary mirror (4.0 m
clear aperture). It sits at an elevation of about 3,050 m near the summit
of Haleakalā on the island of Maui, Hawaiʻi, a site chosen for its
excellent and stable daytime seeing, low sky brightness, and
long-established heritage of solar observing at the Mees Solar
Observatory. The telescope is operated by the NSF's National Solar
Observatory (NSO) under AURA, with funding from the U.S. National Science
Foundation.

The project has roots going back to the late 1990s, when the U.S. solar
community, through the committee that produced the "Solar Magnetometry"
decadal recommendations, called for a 4-m class high-resolution solar
telescope. Originally named the Advanced Technology Solar Telescope
(ATST), the project survived a site-selection competition that pitted
Haleakalā against Big Bear, Mexico's San Pedro Mártir, and the Canary
Islands; Haleakalā was selected in 2004. Construction began in late 2012
after environmental review and negotiation with the native Hawaiian
community, for whom Haleakalā is a sacred site; the telescope was renamed
for Senator Daniel K. Inouye in 2013. First light came in December 2019,
and the first published VBI images, the highest-resolution images of the
Sun ever taken, were released in early 2020. Commissioning of the
full instrument suite continued through 2022 to 2024, with science operations
and open-sky community proposal cycles ramping up during that period.

DKIST's scientific mission centers on resolving the fundamental magnetic
and dynamic scales of the solar atmosphere: the transport of magnetic
flux through the photosphere, the structure of spicules and fibrils, the
mechanisms of coronal heating, and the magnetic drivers of flares and
coronal mass ejections. Its five first-generation instruments span the
visible and infrared, and its coude lab is a flexible, rotating platform
designed so all five instruments can observe simultaneously or in
coordinated modes, an architecture no previous solar telescope offered.
The Cryo-NIRSP instrument additionally gives DKIST a unique off-limb
coronal spectropolarimetry capability, exploiting the exceptionally dark
infrared sky above Haleakalā.

In the coming years, DKIST is expected to operate for decades as the
flagship of a worldwide high-resolution solar observing network, with
regular open proposal cycles, synoptic campaigns, and coordinated
observations with Solar Orbiter, Parker Solar Probe, GREGOR, and the GST.
Planned second-generation instrument development, expanded
multi-conjugate adaptive optics, and growing synergy with the proposed
European Solar Telescope are part of its long-term vision.

## Instruments

- **VBI**: Visible Broadband Imager
- **ViSP**: Visible Spectro-Polarimeter
- **VTF**: Visible Tunable Filter (imaging spectropolarimeter; Fabry-Pérot based)
- **DL-NIRSP**: Diffraction-Limited Near-Infrared Spectro-Polarimeter
- **Cryo-NIRSP**: Cryogenic Near-Infrared Spectro-Polarimeter (coronal/limb observations)

## Instrument data overview

| Instrument | Type | Wavelength range | Data format | Typical volume |
|---|---|---|---|---|
| VBI | Broadband imager | ~390-860 nm (filters: Ca II K, G-band, continuum, H-alpha, TiO) | FITS (+ ASDF metadata) | ~1-4 GB per tile; can reach several TB/day at full cadence |
| ViSP | Spectropolarimeter (3 arms) | ~380-900 nm | FITS (level-1 calibrated; ASDF headers) | Tens of GB per dataset; hundreds of GB/day |
| VTF | Imaging Fabry-Pérot spectropolarimeter | ~520-870 nm | FITS + ASDF | Multi-TB/day potential; among the largest producers |
| DL-NIRSP | Fiber-fed diffraction-limited IR spectropolarimeter | ~500-1800 nm | FITS + ASDF | Tens to hundreds of GB per observation program |
| Cryo-NIRSP | Cryogenic IR spectropolarimeter (coronal) | ~1000-5000 nm | FITS + ASDF | Smaller volumes, tens of GB per program |

Notes: DKIST level-1 data are distributed through the DKIST Data Center
(https://dkist.data.nso.edu/) as FITS files bundled with ASDF-based metadata. Search
and retrieval is via the DKIST API / Globus / `dkist` Python package
(`dkist` + `sunpy`/`ndcube` ecosystem). Facility data are public after a
proprietary period.
