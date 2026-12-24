# IBIS: Interferometric BI-dimensional Spectrometer

## Intro

IBIS is the DST's imaging spectropolarimeter, providing high-resolution spectral
scans of the full field using dual Fabry-Pérot etalons.

## Description of the instrument

Dual Fabry-Pérot imaging spectrometer covering ~550 to 870 nm (Na I D1,
Fe I, Ca II 8542 Å, H-alpha), with optional polarimetry. Produces x × y ×
wavelength (× Stokes) cubes; widely used for chromospheric dynamics and
flares (co-developed with INAF-Arcetri).

## Getting the data

- **Format:** FITS cubes containing raw modulation or demodulated Stokes products.
- **Access:** NSO/DST archives, VSO; some datasets via the IBIS data pages.
- **Volume:** multi-GB per scan; tens of GB/day.
- **Watch for:** raw files are pre-demodulation beamsplitter channels;
  reading them as images is misleading; use the demodulated product unless
  doing calibration work.
