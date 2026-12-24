# DL-NIRSP: Diffraction-Limited Near-Infrared Spectro-Polarimeter

## Intro

DL-NIRSP is DKIST's fibre-fed near-infrared spectropolarimeter, sampling
many sky positions simultaneously for high-cadence 2-D magnetic maps.

## Description of the instrument

An integral field unit of optical fibres (~500 to 1800 nm) feeds a
spectrograph, so each exposure returns a sparse 2-D array of spectra rather
than a slit. Full Stokes polarimetry; designed to co-observe with ViSP and
VBI to combine photosphere+chromosphere magnetic context.

## Getting the data

- **Format:** FITS fibre-array spectra with a fibre→sky-position mapping
  in metadata (level-1).
- **Access:** DKIST Data Center, Globus or `dkist` package.
- **Volume:** tens to hundreds of GB per program.
- **Watch for:** the fibre→position lookup: raw files index spectra by
  fibre number, not sky coordinates; reconstruction to 2-D maps uses the
  IFU metadata. Non-uniform fibre sampling means no regular grid in x and y.
