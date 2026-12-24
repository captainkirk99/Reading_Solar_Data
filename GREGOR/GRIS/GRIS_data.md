# GRIS: GREGOR Infrared Spectrograph

## Introduction

The GREGOR Infrared Spectrograph (GRIS) is the telescope's infrared slit
spectropolarimeter. It covers the 1.0 to 1.8 µm window that contains two
of the most valuable lines in solar magnetometry: the He I triplet at
1083 nm and the Fe I line at 1565 nm, the most Zeeman-sensitive photospheric
line in routine use.

GRIS was built by a consortium led by the Instituto de Astrofísica de
Canarias (IAC) together with German partners, and installed at GREGOR in
the mid-2010s. It continues a long line of infrared spectropolarimetry at
Teide, succeeding the Tenerife Infrared Polarimeter (TIP) that ran on the
earlier VTT. When GREGOR's replacement primary mirror went in during 2020,
GRIS became the instrument best positioned to exploit the improved
image quality in the infrared, where diffraction-limited performance is
easier to hold than in the visible.

The science case is magnetic structure. Fe I 1565 nm splits fully in
sunspot fields, giving direct access to field strength; He I 1083 nm
diagnoses chromospheric fields and prominences. GRIS is also the standard
complement to GFPI: GFPI scans the visible photosphere and chromosphere
while GRIS holds the infrared vector.

For data users GRIS is the most conventional GREGOR instrument. Slit,
grating, modulator, Stokes cube. The complications arrive with the IFU
mode added in later campaigns, which changes the file layout entirely.

## Description of the instrument

GRIS is a grating spectrograph fed by a slit, operating over roughly 1.0
to 1.8 µm on infrared detectors. The standard observing pattern is a
slit-scan raster: the slit steps across the target while spectra
accumulate, building maps of spectrum, position, Stokes parameters, and
time. Full Stokes polarimetry is provided by a rotating modulator.

The workhorse setups are Fe I 1565 nm for photospheric vector
magnetometry and He I 1083 nm for chromospheric lines and prominences.
The 1565 nm line is deep in the Zeeman saturation regime for sunspot
fields, which makes inversion to field strength cleaner than at visible
wavelengths.

In later campaigns GRIS added an image-slicer mode. A slicer reformats a
two-dimensional field into a pseudo-slit, so one exposure covers a small
area rather than a line, trading field size for simultaneity. Slicer data
ship with a different cube structure than slit data, and the
slice-to-sky mapping lives in the metadata.

GRIS pairs naturally with GFPI and HiFI during coordinated campaigns,
and those campaign releases are how most users receive the data. The
pipeline products are level-1 Stokes cubes; further calibration and
inversion are left to the user or the SDC tools.

## Getting the data

- **Format:** FITS level-1 Stokes cubes (slit × wavelength × Stokes × scan).
- **Access:** AIP/GREGOR science archive.
- **Volume:** GBs to tens of GB/day.
- **Watch for:** IFU-mode files need separate slice-to-spatial mapping
  metadata; slit mode and IFU mode ship differently structured cubes.
