---
name: gst-data
description: Read and inspect Goode Solar Telescope / BBSO instrument data (VIS, BFI, NIRIS, FISS, H-alpha patrol)
allowed-tools:
  - read
  - grep
  - glob
  - exec
---

Guide for reading data from the Goode Solar Telescope (GST, formerly NST)
at Big Bear Solar Observatory.

First read `Goode_Solar_Telescope/instruments.md` for the instrument table:
formats and expected volumes.

## Data characteristics

- All FITS. Archives: bbso.njit.edu and the Virtual Solar Observatory (VSO).
- Burst imaging means very high file counts (tens of thousands of files per
  run is normal). Always enumerate before opening.
- No dedicated Python package; use plain FITS tooling.

## How to read

1. Identify the instrument family:
   - VIS / BFI: narrowband/broadband image FITS (2-D or small cubes).
   - NIRIS: Stokes IQUV cubes at Fe I 1565 nm; check NAXIS and the Stokes axis.
   - FISS: echelle spectral rasters (H-alpha, Ca II 8542 Å): wavelength × slit × time.
   - H-alpha patrol: full-disk 2-D FITS.
2. Load with `astropy.io.fits` (or `sunpy.map.Map` for images, which gives
   coordinate-aware plotting):

   ```python
   import astropy.io.fits as fits
   from sunpy.map import Map
   m = Map("file.fits")          # images
   hdul = fits.open("cube.fits") # NIRIS/FISS cubes
   ```

3. Verify: header keys for wavelength/WAVELNTH, exposure, AO lock status,
   and Stokes dimension order. BBSO headers are not always standard-WCS,
   so check CTYPE/CDELT before assuming `sunpy` interprets coordinates.

## Pitfalls

- Nonstandard headers: plate scale may be in custom keywords.
- NIRIS polarization cubes: confirm axis order empirically; do not assume
  IQUV ordering.
- Missing AO-locked frames interleave with unlocked ones; quality varies
  frame to frame within a burst.
