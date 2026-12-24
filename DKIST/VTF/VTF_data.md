# VTF: Visible Tunable Filter

## Intro

VTF is DKIST's imaging spectropolarimeter, using narrowband filter scans that
image the full field of view at each tuned wavelength, combining spectral
and polarimetric information.

## Description of the instrument

A Fabry-Pérot interferometer pair tunable across ~520 to 870 nm (Na I D1,
Fe I, Ca II, H-alpha region). Unlike a slit spectrograph it captures the
whole field per wavelength step, producing x × y × wavelength × Stokes
hypercubes at the largest data rate of the DKIST first-light suite.

## Getting the data

- **Format:** FITS hypercubes + ASDF metadata.
- **Access:** DKIST Data Center, Globus or `dkist` package.
- **Volume:** multi-TB/day potential, making it the largest producer in the suite.
  Slice by wavelength/Stokes before downloading or computing.
- **Watch for:** etalon step ordering vs physical wavelength, and cube size;
  eager loading a full VTF scan will exhaust memory; use dask-backed
  slicing through `dkist.Dataset`.
