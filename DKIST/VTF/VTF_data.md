# VTF: Visible Tunable Filter

## Introduction

The Visible Tunable Filter (VTF) is DKIST's imaging spectropolarimeter.
Where ViSP slices the field with a slit, VTF images the entire field of
view at every tuned wavelength, combining spatial coverage, spectral
resolution, and polarimetry in a single observing mode.

VTF was built by the Leibniz-Institut für Sonnenphysik (KIS) in Freiburg,
Germany, and is the largest Fabry-Pérot-based solar instrument ever
constructed. Its etalons are roughly 25 cm in aperture, an order of
magnitude larger than the etalons used in instruments like IBIS, NIRIS,
or GFPI. Building tunable etalons that size with the required optical
quality was one of the hardest instrument challenges in the DKIST
project, and commissioning of VTF lagged the rest of the first-light
suite for that reason.

The instrument fills a gap the other instruments leave open. A slit
spectrograph gives perfect spectral sampling of a one-dimensional field;
a broadband imager gives a two-dimensional field with almost no spectral
information. VTF gives a two-dimensional field with real spectral and
polarimetric depth, at the cost of temporal smearing: the Sun evolves
while the etalons step through the line.

When it reaches full operation VTF is expected to be the largest data
producer in the DKIST suite. Every wavelength step and every modulation
state is a full-frame exposure, and scans accumulate into x × y ×
wavelength × Stokes hypercubes that can reach TB scale per day.

## Description of the instrument

At the heart of VTF is a pair of tunable Fabry-Pérot etalons, cryogenically
stabilized and piezo-scanned, tunable across roughly 520 to 870 nm. The
passband is narrow enough to resolve photospheric and chromospheric line
profiles: Na I D1, Fe I photospheric lines, Ca II, and the H-alpha region
are all in reach. Unlike a slit spectrograph, every exposure captures the
whole field of view at one wavelength and one polarization state.

A spectral scan is a sequence of etalon steps across a line profile,
each step repeated over the states of the polarization modulator. The
product is an x × y × wavelength × Stokes hypercube, with the spatial
axes coming free and the spectral and polarimetric axes built up over the
scan duration. Solar evolution during the scan is the price paid for that
full field.

The large etalon aperture is what makes VTF both powerful and delicate.
Cavity spacing errors across a 25-cm etalon translate directly into
wavelength errors across the field, which is why VTF data products carry
calibration products (cavity maps, blueshift maps) that users may
encounter in headers and auxiliary data.

VTF produces the largest data rate of the DKIST first-light suite. A
modest program is hundreds of GB; a full day at aggressive cadence is
multi-TB. Loading a full scan eagerly will exhaust memory, which is why
the `dkist` package serves VTF datasets as dask-backed arrays meant to be
sliced in wavelength and Stokes before any real work.

## Getting the data

- **Format:** FITS hypercubes + ASDF metadata.
- **Access:** DKIST Data Center, Globus or `dkist` package.
- **Volume:** multi-TB/day potential, making it the largest producer in the suite.
  Slice by wavelength/Stokes before downloading or computing.
- **Watch for:** etalon step ordering vs physical wavelength, and cube size;
  eager loading a full VTF scan will exhaust memory; use dask-backed
  slicing through `dkist.Dataset`.
