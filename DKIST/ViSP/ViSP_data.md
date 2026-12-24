# ViSP: Visible Spectro-Polarimeter

## Intro

ViSP is DKIST's slit-based visible spectropolarimeter, providing precision Stokes
spectra for photospheric/chromospheric magnetic field measurement.

## Description of the instrument

Three independently configurable spectral arms covering ~380 to 900 nm, so a
single raster can sample (for example) Fe I 630 nm, Ca II 854 nm and a
second magnetically sensitive line simultaneously. Full Stokes (IQUV)
polarimetry via a rotating modulator; slit-scan rasters build maps of
spectrum × position × time.

## Getting the data

- **Format:** FITS spectral cubes (slit position × wavelength × Stokes),
  level-1 calibrated; ASDF metadata extension.
- **Access:** DKIST Data Center via dataset id, using Globus download or the
  `dkist` Python package.
- **Volume:** tens of GB per dataset; hundreds of GB/day.
- **Watch for:** the three arms ship as separate extensions/files; map
  arm → spectral window via headers; demodulated Stokes at level-1 vs raw
  modulation counts at level-0 (not publicly distributed).
