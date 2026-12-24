---
name: gregor-data
description: Read and inspect GREGOR telescope instrument data (GFPI, GRIS, HiFI, BBI)
allowed-tools:
  - read
  - grep
  - glob
  - exec
---

Guide for reading data from the GREGOR 1.5 m telescope at Teide
Observatory, Tenerife.

First read `GREGOR/instruments.md` for the instrument table: formats and
expected volumes.

## Data characteristics

- FITS, distributed via the AIP science archive (GREGOR data archive) and
  campaign-specific releases.
- Levels matter: level-1 (calibrated raw products) vs level-2 (speckle
  reconstructed, or spectropolarimetric inversions). Check the level
  keyword before interpreting.
- No dedicated Python package; use plain FITS tooling.

## How to read

1. Identify the instrument family:
   - GFPI: Fabry-Pérot imaging spectropolarimeter cubes:
     x × y × wavelength × Stokes.
   - GRIS: IR slit/IFU spectral cubes incl. 1.56 µm Stokes polarimetry.
   - HiFI: high-cadence image bursts (raw) + speckle-reconstructed frames
     (level-2).
   - BBI: blue/UV broadband images.
2. Load:

   ```python
   import astropy.io.fits as fits
   from sunpy.map import Map
   m = Map("image.fits")
   hdul = fits.open("cube.fits")
   print(hdul.info())            # GFPI/GRIS cube extensions first
   ```

3. Verify: axis order (check NAXISn + CTYPEn + comments), whether the cube
   is raw or reconstruction, and the Stokes convention. AIP files carry
  processing history in headers, so read the HISTORY/COMMENT cards.

## Pitfalls

- Level-2 inverted products are not FITS in all releases; some inversion
  outputs are binary/IDL-save. Ask the user for the specific product before
  writing a reader.
- IFU-mode GRIS files have non-obvious spatial mapping: the slit-to-spatial
  reconstruction lives in separate metadata.
- Coordinated-campaign data may carry different release terms and formats
  than facility standard.
