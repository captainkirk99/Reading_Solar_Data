---
name: dkist-data
description: Read and inspect DKIST instrument data (VBI, ViSP, VTF, DL-NIRSP, Cryo-NIRSP)
allowed-tools:
  - read
  - grep
  - glob
  - exec
---

Guide for reading data from the Daniel K. Inouye Solar Telescope (DKIST).

First read `DKIST/instruments.md` for the instrument table: formats and
expected volumes.

## Data characteristics

- Level-1 calibrated data: FITS files, one per tile/step, bundled with
  ASDF-embedded metadata (WCS, observing metadata live in ASDF, not only
  FITS headers).
- Distributed via the DKIST Data Center (data.dkist.nso.edu); datasets are
  dataset-ids retrieved via Globus or the `dkist` Python package.
- Volumes are large: VTF and VBI can be multi-TB per program. Never load a
  whole dataset eagerly; inspect one file first.

## How to read

1. Identify the product: level (0/1), instrument name, and file layout.
   FITS may be image cubes (VBI/VTF), spectra (ViSP/Cryo-NIRSP), or
   fiber-array spectra (DL-NIRSP).
2. Preferred loader: the `dkist` Python package, which returns
   `dkist.Dataset` / `ndcube.NDCube` objects with WCS-aware slicing:

   ```python
   from dkist import load_dataset
   ds = load_dataset("path/or/dataset-dir")
   ```

   It lazy-loads via dask, so slice before computing.
3. Fallback: `astropy.io.fits` for the FITS structure and
   `asdf.open(...)` for metadata:

   ```python
   import asdf, astropy.io.fits as fits
   hdul = fits.open("file.fits")
   tree = asdf.open("file.fits")
   ```

4. Verify: print the WCS, axes order, and whether Stokes parameters are
   present (polarimeters deliver IQUV). Check `tree['meta']` for
   wavelength/exposure info.

## Pitfalls

- WCS lives in the ASDF extension, so `fits.getheader` alone misses it.
- Data may be spatially tiled (VBI mosaics): check for per-tile files.
- Heliocentric/Stonyhurst coordinates need `sunpy` for interpretation.
