# FISS: Fast Imaging Solar Spectrograph

## Introduction

The Fast Imaging Solar Spectrograph (FISS) is the Goode Solar
Telescope's chromospheric spectrograph. It scans a slit across the
field to build rasters at high spectral resolution in the two most
diagnostic chromospheric lines: H-alpha at 6563 Å and Ca II at
8542 Å.

FISS is an echelle spectrograph, using a high-dispersion grating to
reach spectral resolving power well above what a filter-based system
can achieve. Its defining feature is dual-band capability: the two
chromospheric lines are recorded simultaneously, so every raster step
carries paired line profiles rather than one line at a time.

The instrument came out of a Korean collaboration, built by Seoul
National University in partnership with BBSO, and installed at the GST
in the early 2010s. It filled the gap in the GST suite for true
spectroscopy: NIRIS does imaging polarimetry, VIS does imaging, and
FISS does full line profiles.

The science target is the dynamic chromosphere. Spicules, fibrils,
Ellerman bombs, and flare ribbons all leave signatures in the H-alpha
and Ca II 8542 Å line profiles that bisector and inversion analyses
recover. FISS rasters are the standard GST data for that work.

## Description of the instrument

FISS is a slit-scanning echelle spectrograph. The slit admits a
one-dimensional cut of the field; the echelle disperses it at high
resolution; cameras record the two target lines, H-alpha 6563 Å and
Ca II 8542 Å, simultaneously at each raster step.

The observing pattern is a raster. The slit steps across the target
while spectra accumulate, producing a cube of slit position, wavelength,
and scan step for each band. Typical rasters cover an active region in
tens of seconds to a few minutes depending on step size and exposure.

The science products are line profiles. Bisector velocities across the
line profile give height-resolved Doppler maps, line-core intensities
track chromospheric brightenings, and profile asymmetries flag dynamic
events. FISS is the GST's instrument for measuring chromospheric flows
rather than imaging them.

Data-wise, each band lives in its own wavelength window, so a raster
produces paired cubes that must be mapped to wavelength separately via
headers. Scan-direction and step metadata are needed to reconstruct the
two-dimensional map, and those headers are where most reading bugs
come from.

## Getting the data

- **Format:** FITS raster cubes (slit × wavelength × scan step).
- **Access:** BBSO archive / VSO.
- **Volume:** ~1 GB per raster; tens of GB/day.
- **Watch for:** the two lines live at different wavelength windows or
  orders; map the wavelength axis per line via headers; scan-direction
  metadata needed to reconstruct raster maps.
