# VBI: Visible Broadband Imager

## Intro

VBI is DKIST's highest-cadence imaging instrument, the workhorse for
diffraction-limited photospheric and chromospheric context at visible
wavelengths.

## Description of the instrument

Two channels (VBI-Blue ~390 to 550 nm, VBI-Red ~550 to 860 nm) with interference
filters including Ca II K, G-band, continuum, TiO and H-alpha. Interference
filters combined with DKIST's adaptive optics deliver the largest-aperture
broadband solar images in the world; the red channel can run H-alpha
spectral scans by stepping a filter. Data arrive as spatial tiles; a single
"exposure" is a mosaic of tiled fields.

## Getting the data

- **Format:** FITS image cubes per tile + ASDF-embedded metadata (WCS).
- **Access:** DKIST Data Center (data.dkist.nso.edu), dataset-level via
  Globus or the `dkist` Python package (`load_dataset` → lazy dask arrays).
- **Volume:** ~1 to 4 GB per tile; potentially several TB/day at full cadence;
  always inspect one tile before pulling a dataset.
- **Watch for:** tiled mosaics (per-tile files), filter index ordering, and
  WCS living in the ASDF extension rather than FITS headers.
