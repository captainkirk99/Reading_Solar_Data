# BFI: Broad-band Filter Imager

## Introduction

The Broad-band Filter Imager (BFI) is the Goode Solar Telescope's
everyday context camera. It takes simple, fast broadband images of the
photosphere and low chromosphere through fixed interference filters.

BFI's role is the one every high-resolution observatory needs filled:
continuous, well-sampled context imaging while the spectroscopic
instruments do their slow work. A NIRIS polarimetric scan or a FISS
raster takes minutes; BFI keeps a steady stream of G-band, continuum,
TiO, and Ca II H frames that tie the deeper data to the evolving
atmosphere.

The instrument sits behind the GST's adaptive optics and runs at high
cadence. Because it does no scanning and no modulation, its data are
the simplest the GST produces: two-dimensional FITS images, a filter
wheel, and a timestamp. That simplicity is the point.

In the archive, BFI data are often the natural place to start before
pulling the heavier NIRIS or FISS products, both to check seeing
quality and target selection and to supply the image context a study
will need anyway.

## Description of the instrument

BFI is a broadband imaging channel behind the GST's adaptive optics.
Fixed interference filters select the passband: G-band, continuum, TiO,
and Ca II H are the standard set, covering photosphere and low
chromosphere diagnostics.

Operation is simple imaging at fast cadence. The camera exposes
continuously, the AO loop holds the correction, and frames are written
in sequences organized by filter and time. There is no scanning, no
polarimetry, and no reconstruction stage built into the product.

The filters do the scientific work. G-band highlights small magnetic
concentrations in intergranular lanes, TiO tracks cooler photospheric
structure, Ca II H reaches the low chromosphere, and continuum frames
provide the photometric reference. BFI is typically scheduled alongside
NIRIS or FISS as the context channel.

The data arrive as high file counts of plain FITS images, with each
filter's stream in separate files. Two practical issues matter:
AO-locked and unlocked frames interleave within a burst, and filter
identification should be taken from headers rather than assumed from
directory names.

## Getting the data

- **Format:** FITS 2-D images, high file counts.
- **Access:** BBSO archive / VSO.
- **Volume:** GB/day at high cadence.
- **Watch for:** per-filter file streams (channels are separate files), and
  AO-locked vs unlocked frames interleaved in a burst.
