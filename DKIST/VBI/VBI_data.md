# VBI: Visible Broadband Imager

## Introduction

The Visible Broadband Imager (VBI) is DKIST's highest-cadence imaging
instrument and the workhorse of the first-light suite. It produces
diffraction-limited broadband images of the photosphere and chromosphere
at visible wavelengths, delivered as tiled mosaics that cover the
instrument's field of view.

VBI was the first DKIST instrument to produce science images. Its
first-light image of a sunspot, taken on 28 January 2020, was at the time
the highest-resolution image of the Sun ever released. The G-band and
Ca II K images that followed showed granular detail at roughly 30 km
resolution, demonstrating what a 4-m aperture buys at visible
wavelengths.

Within the DKIST suite, VBI plays the context role. While ViSP, VTF, and
the infrared instruments measure spectra and polarization, VBI supplies
the high-cadence imaging reference those measurements are co-registered
against. A typical program runs VBI continuously alongside one or more
spectropolarimeters, so nearly every DKIST dataset has VBI context
attached to it.

VBI data are also the largest-volume product most users touch. A single
exposure is not one frame but a mosaic of tiled fields, and at full
cadence the instrument can produce several TB of images per day. That
scale shapes how the data are stored, shipped, and read.

## Description of the instrument

VBI is split into two independent channels. VBI-Blue covers roughly 390 to
550 nm with interference filters at Ca II K, the G-band, and blue
continuum bands. VBI-Red covers roughly 550 to 860 nm with filters at
continuum, TiO, and H-alpha. Each channel has its own detector and filter
train, so the two channels can run different programs in parallel.

The red channel does more than broadband imaging. Its H-alpha filter can
step across the line profile, turning VBI into a coarse imaging
spectrometer over the whole field of view. The spectral resolution is far
below what VTF or ViSP deliver, but the cadence and full-field coverage
make H-alpha scans one of VBI's most used modes.

The focal plane is not one continuous chip. Each exposure is a mosaic of
tiled fields, and the data arrive organized per tile rather than per
image. That structure follows you all the way through the data files,
the WCS metadata, and the processing code.

Behind all of this sits DKIST's high-order adaptive optics, which keeps
the 4-m aperture at its diffraction limit for minutes to hours in good
seeing. VBI is the instrument where that aperture advantage is most
visible: no other solar imager delivers broadband images this sharp at
this cadence over this field.

## Getting the data

- **Format:** FITS image cubes per tile + ASDF-embedded metadata (WCS).
- **Access:** DKIST Data Center (data.dkist.nso.edu), dataset-level via
  Globus or the `dkist` Python package (`load_dataset` → lazy dask arrays).
- **Volume:** ~1 to 4 GB per tile; potentially several TB/day at full cadence;
  always inspect one tile before pulling a dataset.
- **Watch for:** tiled mosaics (per-tile files), filter index ordering, and
  WCS living in the ASDF extension rather than FITS headers.
