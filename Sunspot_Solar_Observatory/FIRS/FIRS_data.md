# FIRS: Facility Infrared Spectropolarimeter

## Intro

FIRS is the Dunn Solar Telescope's facility IR slit spectropolarimeter, providing
multi-line infrared spectroscopy for magnetic and prominence physics.

## Description of the instrument

A facility grating spectrograph configurable across ~630 to 1565 nm (He I
1083 nm triplet, Fe I 1.56 µm, Na I D1) with full Stokes polarimetry. Slit
rasters build spectropolarimetric maps; the instrument can cover several
spectral windows per raster.

## Getting the data

- **Format:** FITS Stokes rasters (slit × wavelength × Stokes × step).
- **Access:** NSO/DST archives, VSO.
- **Volume:** hundreds of MB to GB per raster; GBs/day.
- **Watch for:** rasters mix spectral lines; map index → line via headers,
  never assume a single spectral window.
