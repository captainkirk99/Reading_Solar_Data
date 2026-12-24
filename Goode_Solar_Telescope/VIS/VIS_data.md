# VIS: Visible Imaging Spectrometer

## Intro

VIS is the GST's narrowband imaging system for speckle-reconstructed
photospheric/chromospheric movies, and the instrument most external
observers have used.

## Description of the instrument

Broadband/narrowband channel with a tunable filter scanning spectral lines
(e.g. H-alpha wing scans, TiO 705.7 nm, G-band). High-order adaptive optics
plus speckle reconstruction produce diffraction-limited image sequences;
typical use is time series of bursts reconstructed into level-1 movies.

## Getting the data

- **Format:** FITS image sequences (raw bursts and/or reconstructed level-1).
- **Access:** BBSO data archive (bbso.njit.edu) and VSO.
- **Volume:** hundreds of MB to several GB per run; tens of thousands of files
  per burst day; enumerate first.
- **Watch for:** nonstandard headers (plate scale in custom keywords) and
  raw vs reconstructed products shipped side by side.
