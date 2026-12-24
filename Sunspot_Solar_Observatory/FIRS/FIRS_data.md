# FIRS: Facility Infrared Spectropolarimeter

## Introduction

The Facility Infrared Spectropolarimeter (FIRS) is the Dunn Solar
Telescope's infrared slit spectropolarimeter. It delivers multi-line
spectroscopy and polarimetry for magnetic field and prominence physics.

FIRS was built by the University of Hawaii Institute for Astronomy under
Haosheng Lin and commissioned at the DST around 2009, designed to be
portable enough to visit other telescopes. It spent the DST's last NSO
decade as the site's principal spectropolarimeter and returned as the
lead instrument when the Sunspot consortium restarted science
observations.

The instrument's value is spectral coverage and flexibility. A single
grating spectrograph configurable from 630 to 1565 nm can put He I 1083
nm, Fe I 1565 nm, and Na I D1 into the same program, each with full
Stokes polarimetry. The He I triplet diagnoses chromospheric magnetic
fields and prominences; the 1565 nm iron line is the deepest Zeeman
diagnostic in routine use.

FIRS is also the reference for a whole class of data. Its multi-line,
multi-camera rasters look different from a single-line slit scan, and
understanding the FIRS data layout, several spectral windows per raster
recorded on separate cameras, is the key to reading the archive
correctly.

## Description of the instrument

FIRS is a grating spectropolarimeter with selectable configurations
covering roughly 630 to 1565 nm. Its most-used windows are the He I
triplet at 1083 nm, the Fe I lines at 1565 nm, and Na I D1 at 589 nm.
Full Stokes polarimetry comes from a rotating modulator ahead of the
slit.

The instrument's defining feature is multi-line capability. Separate
cameras and configurations can record several spectral windows during a
single raster, so one observation can pair a photospheric iron line
with the chromospheric helium triplet. That capability is also the
main data complexity: different windows arrive on different detectors
with different calibrations.

The observing pattern is the classical slit raster. The slit steps
across the target while Stokes spectra accumulate, producing cubes of
slit position, wavelength, Stokes parameter, and scan step. Cadence is
set by exposure time and step size, and the DST's high-order adaptive
optics keeps the spatial sampling at the diffraction limit in good
seeing.

FIRS rasters have been used for sunspot vector fields, prominence
magnetometry via He I 1083 nm, and IR limb observations. The archive
holds both raw modulated data and reduced Stokes products; which level
a file contains is a header question, not a filename question.

## Getting the data

- **Format:** FITS Stokes rasters (slit × wavelength × Stokes × step).
- **Access:** NSO/DST archives, VSO.
- **Volume:** hundreds of MB to GB per raster; GBs/day.
- **Watch for:** rasters mix spectral lines; map index → line via headers,
  never assume a single spectral window.
