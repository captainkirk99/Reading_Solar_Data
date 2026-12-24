# FISS: Fast Imaging Solar Spectrograph

## Intro

FISS is the GST's echelle spectrograph for high spectral-resolution rasters
of the chromosphere in H-alpha and Ca II 8542 Å.

## Description of the instrument

A slit-scanning echelle spectrograph recording the two chromospheric lines
simultaneously on one detector (or paired cameras). Each raster step yields
full line profiles across the slit, providing velocity diagnostics via bisectors and
line-core intensities.

## Getting the data

- **Format:** FITS raster cubes (slit × wavelength × scan step).
- **Access:** BBSO archive / VSO.
- **Volume:** ~1 GB per raster; tens of GB/day.
- **Watch for:** the two lines live at different wavelength windows or
  orders; map the wavelength axis per line via headers; scan-direction
  metadata needed to reconstruct raster maps.
