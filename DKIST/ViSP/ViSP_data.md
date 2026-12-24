# ViSP: Visible Spectro-Polarimeter

## Introduction

The Visible Spectro-Polarimeter (ViSP) is DKIST's slit-based
spectropolarimeter at visible wavelengths. It delivers precision Stokes
spectra for measuring photospheric and chromospheric magnetic fields, the
core measurement DKIST was built to improve.

Slit spectrographs are the classical way to do solar spectropolarimetry.
The slit isolates a one-dimensional cut across the target, the grating
disperses it, and a polarimeter splits the light into its Stokes
components. Scanning the slit across the field builds a map of spectrum,
position, and polarization as a function of time. ViSP does this at the
diffraction limit of a 4-m telescope, which puts it in a class no slit
spectrograph has occupied before.

ViSP's distinguishing feature is its three independently configurable
spectral arms. Each arm can be pointed at a different spectral window, so
one raster can sample, for example, Fe I 630 nm, Ca II 854 nm, and a
second magnetically sensitive line at the same time. That multiplies the
diagnostic power of a single observation but complicates the data: the
three arms arrive as separate extensions with separate calibrations.

The trade-off is spatial coverage. A slit sees one line of the Sun at a
time, so building a two-dimensional map costs observing time, and solar
evolution is frozen into the raster at different times for different slit
positions. For quantitative magnetic field measurement, ViSP's spectral
and polarimetric precision usually wins that trade anyway.

## Description of the instrument

ViSP consists of three spectral arms sharing one slit assembly. Each arm
has its own grating and camera and can be configured independently,
covering roughly 380 to 900 nm between them. A single raster can therefore
record lines such as Fe I 630.2 nm and Ca II 854.2 nm simultaneously, or
pair a photospheric line with a chromospheric one.

Polarimetry is provided by a rotating modulator in the beam ahead of the
slit. The modulator cycles through polarization states at high rate, and
the demodulation pipeline converts the raw modulation counts into Stokes
I, Q, U, and V. Level-1 data arrive already demodulated and calibrated;
the modulation counts themselves are level-0 and not publicly
distributed.

The observing pattern is a slit-scan raster. The slit holds still or
steps across the field while spectra accumulate, producing a data cube of
slit position, wavelength, and Stokes parameter for each step, for each
of the three arms. Raster step size, integration time, and the number of
steps are all set by the observer.

The result is the highest-quality visible Stokes spectra available at
solar spatial resolution. The cost is data volume and complexity: three
arms, each a full spectral cube per step, means a single program can
produce hundreds of GB and the user must track which arm carried which
spectral window.

## Getting the data

- **Format:** FITS spectral cubes (slit position × wavelength × Stokes),
  level-1 calibrated; ASDF metadata extension.
- **Access:** DKIST Data Center via dataset id, using Globus download or the
  `dkist` Python package.
- **Volume:** tens of GB per dataset; hundreds of GB/day.
- **Watch for:** the three arms ship as separate extensions/files; map
  arm → spectral window via headers; demodulated Stokes at level-1 vs raw
  modulation counts at level-0 (not publicly distributed).
