# VIS: Visible Imaging Spectrometer

## Introduction

The Visible Imaging Spectrometer (VIS) is the Goode Solar Telescope's
narrowband imaging system. It produces speckle-reconstructed movies of
the photosphere and chromosphere and is the GST instrument most
external observers have used.

VIS traces its lineage to BBSO's long tradition of narrowband filter
imaging, rebuilt for the New Solar Telescope after first light in 2009.
Where the GST's spectropolarimeters sample lines deeply, VIS supplies
the high-cadence narrowband image sequences that anchor most published
GST science: H-alpha wing scans, TiO photospheric imaging, G-band
movies.

The combination that makes VIS data valuable is the GST's adaptive
optics plus speckle reconstruction. Raw exposures come in short bursts;
the reduction pipeline selects and combines the best frames into a
level-1 movie at or near the diffraction limit. That is what allows a
1.6-m telescope to track granular evolution and chromospheric dynamics
at cadences of seconds.

VIS is also the GST instrument whose data are most often requested
through the BBSO archive and the VSO, which makes it the first GST
instrument most analysts meet in practice.

## Description of the instrument

VIS is a filter-based imaging system covering the visible range,
roughly 390 to 700 nm. A tunable narrowband filter scans spectral
lines, with standard modes including H-alpha wing scans, the TiO band
at 705.7 nm, and G-band imaging. Broadband channels run in parallel for
reconstruction reference.

Behind the GST's high-order adaptive optics, VIS exposes in short
bursts and relies on post-facto reconstruction. A typical run is a time
series of bursts that the speckle pipeline reduces into a level-1 movie
at or near the diffraction limit, with cadences set by the burst
schedule rather than the camera frame rate.

The standard scientific products are time sequences, not single frames.
Granulation lifetimes, bright-point dynamics, and H-alpha fibril
evolution are the canonical VIS subjects, and the data structure
reflects that: directories of sequential frames or cubes ordered by
time.

Volume is moderate by DKIST standards but the file counts are not. A
burst-heavy day produces tens of thousands of files, and raw and
reconstructed products ship side by side in the archive. Enumerate
what a run actually contains before scripting against it.

## Getting the data

- **Format:** FITS image sequences (raw bursts and/or reconstructed level-1).
- **Access:** BBSO data archive (bbso.njit.edu) and VSO.
- **Volume:** hundreds of MB to several GB per run; tens of thousands of files
  per burst day; enumerate first.
- **Watch for:** nonstandard headers (plate scale in custom keywords) and
  raw vs reconstructed products shipped side by side.
