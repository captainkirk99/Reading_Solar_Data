# DL-NIRSP: Diffraction-Limited Near-Infrared Spectro-Polarimeter

## Introduction

The Diffraction-Limited Near-Infrared Spectro-Polarimeter (DL-NIRSP) is
DKIST's fiber-fed infrared spectropolarimeter. It samples many sky
positions simultaneously, giving high-cadence two-dimensional magnetic
maps that a slit spectrograph cannot match in time.

DL-NIRSP exists to fix the slit problem. A slit spectrograph delivers a
full spectrum along a line, but building a map means scanning, and the
Sun does not hold still. An integral field unit fixes this by feeding the
spectrograph with an array of optical fibers, so one exposure returns
spectra from a sparse two-dimensional field at once. The price is sparse
and irregular spatial sampling instead of a continuous image.

The near-infrared wavelength coverage is deliberate. Lines around 1.56
µm are among the most Zeeman-sensitive diagnostics in solar physics, and
infrared continua trace cooler, deeper photospheric layers. DL-NIRSP
brings that diagnostic space to a 4-m diffraction-limited aperture.

The instrument was designed to co-observe with ViSP and VBI. ViSP
contributes visible lines with the sharpest photospheric diagnostics,
VBI supplies imaging context, and DL-NIRSP adds the infrared magnetic
vector, all pointing at the same target. That coordinated mode is where
DKIST's instrument architecture shows its value.

## Description of the instrument

The front end of DL-NIRSP is an integral field unit: a bundle of optical
fibers intercepting the focal plane and reformatting a two-dimensional
patch of sky into a line that feeds the spectrograph. Each fiber carries
light from one sky position into the spectrograph, covering roughly 500
to 1800 nm across its channel selection. One exposure therefore returns a
sparse two-dimensional array of spectra rather than a slit spectrum.

Full Stokes polarimetry is available via a modulator ahead of the fiber
unit, and level-1 data are delivered demodulated and calibrated. The
fibers also act as the spatial sampling pattern: the fiber positions on
the sky are fixed by hardware and are not a regular x-y grid.

That sampling pattern defines how the data are read. Files index spectra
by fiber number, and the mapping from fiber to sky position lives in the
metadata rather than in a rectangular array. Reconstructing an image
means applying the fiber-position lookup and resampling onto a grid, a
step the `dkist` and related pipelines handle but that surprises users
expecting an ordinary image cube.

Design intent matters here. DL-NIRSP was built to run alongside ViSP and
VBI, so a single program can pair diffraction-limited infrared Stokes
maps with visible spectra and broadband context of the same region,
which is the combination magnetic-field studies need.

## Getting the data

- **Format:** FITS fibre-array spectra with a fibre→sky-position mapping
  in metadata (level-1).
- **Access:** DKIST Data Center, Globus or `dkist` package.
- **Volume:** tens to hundreds of GB per program.
- **Watch for:** the fibre→position lookup: raw files index spectra by
  fibre number, not sky coordinates; reconstruction to 2-D maps uses the
  IFU metadata. Non-uniform fibre sampling means no regular grid in x and y.
