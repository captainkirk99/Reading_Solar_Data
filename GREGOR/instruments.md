# GREGOR

GREGOR is a 1.5-meter solar telescope located at Teide Observatory on the
island of Tenerife in the Canary Islands, Spain, at about 2,390 m
elevation. The site's excellent daytime seeing, high number of clear
observing hours, and its established infrastructure make it the premier
European ground-based solar observing location in the northern hemisphere.
GREGOR succeeded an earlier generation of German telescopes on the island,
the 45-cm VTT and the Gregory-Coudé Telescope, and is the largest solar
telescope built by a European consortium.

The project was carried out by a German consortium led by the
Leibniz-Institut für Sonnenphysik (KIS, Freiburg), together with the
Leibniz Institute for Astrophysics Potsdam (AIP), the Max Planck Institute
for Solar System Research (Göttingen), the Institute for Astrophysics and
Geophysics Göttingen, and the Astronomical Institute of the Czech Academy
of Sciences. Construction began in the mid-2000s on the site of the former
45-cm Gregory-Coudé dome, first light was achieved in 2012, and routine
science operations began around 2014. In 2020 the telescope received a new
1.5-m Zerodur primary mirror that corrected a long-standing figure error in
the original primary and dramatically improved its optical performance.
Operations are led by KIS on behalf of the consortium partners.

GREGOR's design emphasizes a completely open optical path, comprising a doublet
corrector, field stop, and heat stop, with a coude lab that hosts its
infrared and visible spectropolarimeters. It pioneered the routine use of
adaptive optics on European solar telescopes and has been a workhorse for
spectropolarimetry of sunspots, pores, magnetic elements, and chromospheric
phenomena in both the visible and near-infrared.

Going forward, GREGOR is expected to remain Europe's primary
high-resolution solar facility in the pre-EST era, running coordinated
campaigns with DKIST, Solar Orbiter, and the Japanese Hinode satellite.
Planned developments include continued upgrades to its adaptive optics and
multi-conjugate AO demonstrators, expanded IFU capability, and it serves as
a pathfinder for the 4-m European Solar Telescope (EST), which is planned
for construction on the neighboring site at Teide or on La Palma in the
coming decade.

## Instruments

- **GFPI**: GREGOR Fabry-Pérot Interferometer (imaging spectropolarimeter; now also branded HiFI+)
- **GRIS**: GREGOR Infrared Spectrograph (spectropolarimeter, incl. slit-scan and IFU modes)
- **HiFI**: High-resolution Fast Imager (broadband/narrowband imaging with speckle reconstruction)
- **BBI**: Blue-channel Broadband Imager
- **ZIMPOL-style polarimetry / multi-channel context imagers**: depending on campaign

## Instrument data overview

| Instrument | Type | Wavelength range | Data format | Typical volume |
|---|---|---|---|---|
| GFPI | Fabry-Pérot imaging spectropolarimeter | ~530-860 nm (e.g. Fe I lines, Ca II, H-alpha) | FITS (level-1/2 cubes) | GBs to tens of GB per spectral scan |
| GRIS | IR slit spectrograph (+ IFU option) | ~1.0-1.8 µm (incl. 1.56 µm polarimetry) | FITS (level-1 cubes, Stokes) | GBs to tens of GB/day |
| HiFI | High-cadence imaging (speckle) | ~450-860 nm | FITS (burst cubes + reconstructed) | Tens to hundreds of GB/day raw |
| BBI | Broadband imager | Blue/UV ~350-450 nm (Ca II H, G-band, continuum) | FITS | GB/day scale |

Notes: GREGOR data are archived at AIP (science-archive) and distributed as
FITS; level-2 products include speckle-reconstructed images and inverted
spectropolarimetry. Data policy is campaign-based: coordinated campaigns
(e.g. with DKIST, Solar Orbiter) may have separate release terms.
