# GFPI: GREGOR Fabry-Pérot Interferometer

## Intro

GFPI is GREGOR's imaging spectropolarimeter, the flagship science channel,
now also operated under the HiFI+ upgrade branding.

## Description of the instrument

Dual Fabry-Pérot etalons scanning visible lines (~530 to 860 nm: Fe I lines,
Ca II, H-alpha) across the full field of view with a polarimeter producing
x × y × wavelength × Stokes cubes. Level-2 pipelines deliver speckle- and
multi-object-multi-frame (MOMFBD-) reconstructed scans plus inverted
physical parameters.

## Getting the data

- **Format:** FITS cubes (level-1 calibrated; level-2
  reconstructed/inverted).
- **Access:** AIP/GREGOR science archive (science.aip.de), with campaign-based
  releases.
- **Volume:** GBs to tens of GB per spectral scan.
- **Watch for:** always confirm the processing level; inverted products may
  not be FITS in all releases (some ship as binary formats).
