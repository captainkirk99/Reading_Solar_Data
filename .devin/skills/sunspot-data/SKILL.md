---
name: sunspot-data
description: Read and inspect Sunspot Solar Observatory / Dunn Solar Telescope data (FIRS, IBIS, ROSA, HARDcam, synoptic)
allowed-tools:
  - read
  - grep
  - glob
  - exec
---

Guide for reading data from Sunspot Solar Observatory (Sacramento Peak),
primarily the Richard B. Dunn Solar Telescope (DST).

First read `Sunspot_Solar_Observatory/instruments.md` for the instrument
table: formats and expected volumes.

## Data characteristics

- Mostly FITS via NSO/observatory archives and VSO; some legacy data are
  digitized film scans (formats vary: FITS/PNG, sparse metadata).
- No dedicated Python package; use plain FITS tooling.

## How to read

1. Identify the instrument family:
   - FIRS: multi-line IR slit spectropolarimeter rasters (He I 1083 nm,
     Fe I 1.56 µm): slit-position × wavelength × Stokes.
   - IBIS: dual Fabry-Pérot imaging spectropolarimeter cubes:
     x × y × wavelength × Stokes (Na D1, Ca II 8542, H-alpha).
   - ROSA / HARDcam: multi-channel/high-cadence image bursts.
   - Synoptic patrols: full-disk FITS.
   - Legacy flare patrol: scanned film frames; minimal headers.
2. Load:

   ```python
   import astropy.io.fits as fits
   from sunpy.map import Map
   m = Map("image.fits")
   hdul = fits.open("cube.fits")
   ```

3. Verify: Stokes axis order empirically, the spectral line sampled (FIRS
   rasters mix lines), and for IBIS whether the file is raw modulation or
   demodulated Stokes. For legacy scans, metadata may be only filename-level,
   so confirm provenance with the user.

## Pitfalls

- IBIS raw data are pre-demodulation (beamsplitter channels); reading them
  as images gives misleading results; check for the demodulated product.
- FIRS multi-line rasters: wavelength windows differ per raster, so map
  indices to lines via headers, not position.
- ROSA channels are separate files per band, so co-alignment is manual.
- Old Sac Peak datasets have heterogeneous conventions; never assume a
  header keyword from one dataset carries to another.
