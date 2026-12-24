# GFPI: GREGOR Fabry-Pérot Interferometer

## Introduction

The GREGOR Fabry-Pérot Interferometer (GFPI) is GREGOR's imaging
spectropolarimeter and its flagship science channel. It produces
spectral scans of the full field of view with full Stokes polarimetry,
the same class of measurement DKIST's VTF aims at but on a 1.5-m
telescope.

GFPI was built by the Leibniz Institute for Astrophysics Potsdam (AIP)
and descends from the Potsdam Fabry-Pérot tradition that ran for years
on the earlier German telescopes at Teide, including the VTT. When
GREGOR came online in 2012, GFPI became its primary high-resolution
spectropolarimetric instrument.

The instrument is operated together with GREGOR's adaptive optics and
speckle reconstruction pipelines. Raw Fabry-Pérot scans are
reconstructed with speckle or MOMFBD deconvolution to recover
diffraction-limited spatial quality across the whole spectral scan,
which is the combination that makes the data scientifically useful.
More recently the imaging system has been reorganized and rebranded as
HiFI+, with upgraded cameras and a tighter integration of the filter
and imaging paths.

For data users, GFPI occupies the middle ground between GREGOR's slit
spectrograph (GRIS) and its pure imagers: real spectral depth and
polarimetry across a full field, at the price of scans that take tens
of seconds to minutes to complete while the Sun evolves underneath.

## Description of the instrument

At the heart of GFPI are two Fabry-Pérot etalons in series, tunable
across roughly 530 to 860 nm. The dual-etalon arrangement narrows the
effective passband and suppresses parasitic light compared to a single
etalon. Standard targets include photospheric Fe I lines, the Ca II
lines, and H-alpha.

A polarization modulator ahead of the etalons cycles through Stokes
states during each spectral scan. One full scan is a cube of two spatial
dimensions, a spectral dimension stepped across a line profile, and the
four Stokes parameters. Fast broadband imaging is taken in parallel for
image reconstruction reference.

The level-2 pipeline is part of the instrument in practice. Raw scans
are corrected for instrumental effects, then speckle- or
MOMFBD-reconstructed so that each wavelength and Stokes plane recovers
near-diffraction-limited spatial quality. Inverted products, maps of
magnetic field and atmospheric parameters derived from the Stokes
profiles, are distributed for some campaigns.

The result is hypercube data with the usual Fabry-Pérot caveats: etalon
step ordering does not always map linearly to wavelength, blueshift and
cavity errors vary across the field, and processing level matters
enormously. Confirm whether a file holds raw counts, calibrated Stokes,
a reconstructed cube, or an inversion product before doing any analysis.

## Getting the data

- **Format:** FITS cubes (level-1 calibrated; level-2
  reconstructed/inverted).
- **Access:** AIP/GREGOR science archive (science.aip.de), with campaign-based
  releases.
- **Volume:** GBs to tens of GB per spectral scan.
- **Watch for:** always confirm the processing level; inverted products may
  not be FITS in all releases (some ship as binary formats).
