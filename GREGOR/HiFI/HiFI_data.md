# HiFI: High-resolution Fast Imager

## Introduction

The High-resolution Fast Imager (HiFI) is GREGOR's high-cadence imaging
system. It records short-exposure bursts across the visible range and
feeds them through speckle interferometry to produce reconstructed
near-diffraction-limited frames of the solar surface.

HiFI's role is context and reconstruction reference. Solar
spectropolarimeters like GFPI and GRIS integrate for seconds or minutes;
HiFI freezes the seeing in milliseconds and provides the sharp broadband
reference against which slower instruments are aligned. Nearly every
GREGOR campaign runs HiFI alongside the spectrographs for exactly this
reason.

The method is the same one Lucky Imaging and classical solar speckle
interferometry use. A burst of short exposures captures realizations of
the turbulence; a speckle reconstruction algorithm (the KISIP pipeline
at Freiburg, or MOMFBD-style restoration) combines them into a single
image whose resolution approaches the diffraction limit of the 1.5-m
aperture.

The data product split follows from that method. Raw bursts are enormous
and mostly of interest to people doing their own reconstructions or
studying seeing statistics. The level-2 reconstructed frames are small,
sharp, and what almost everyone actually wants.

## Description of the instrument

HiFI is a set of fast cameras behind GREGOR's adaptive optics, covering
roughly 450 to 860 nm with interchangeable broadband and narrowband
filters. Exposures run at tens of frames per second and are recorded as
burst cubes of hundreds to thousands of frames per filter setting.

The reconstruction pipeline is the second half of the instrument.
Speckle interferometry combines each burst into one restored frame,
suppressing the atmospheric blurring that the AO cannot fully correct.
The KISIP speckle code at KIS Freiburg is the standard pipeline; the
reconstructed output is a level-2 product with the burst-selection
metadata recorded in the headers.

HiFI rarely observes alone. Its frames are the spatial reference for
GFPI scans and GRIS rasters, used both for post-facto co-alignment and
as the contextual imaging in published work. Campaign data releases
therefore ship HiFI products alongside the spectropolarimeter data.

Users pulling HiFI data face one real decision: raw bursts or
reconstructions. The raw cubes run tens to hundreds of GB per day and
are only needed for custom reconstruction work or seeing diagnostics.
The level-2 frames are modest in size and already carry the metadata on
which input frames were used.

## Getting the data

- **Format:** FITS containing raw burst cubes (large) and reconstructed frames
  (level-2, small).
- **Access:** AIP/GREGOR science archive.
- **Volume:** tens to hundreds of GB/day raw; modest for reconstructed
  products; prefer level-2 unless the burst statistics are needed.
- **Watch for:** raw and reconstructed products live in separate
  directories; reconstruction metadata (which frames were used) is in
  headers.
