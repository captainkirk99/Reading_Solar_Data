# GRIS: GREGOR Infrared Spectrograph

## Intro

GRIS is GREGOR's infrared slit spectrograph for high-resolution IR spectra
and spectropolarimetry including the 1.56 µm vector-magnetic window.

## Description of the instrument

Grating spectrograph covering ~1.0 to 1.8 µm (He I 1083 nm, Fe I 1565 nm)
with slit-scan and (in later campaigns) image-slicer/IFU modes. Full Stokes
polarimetry; used for photospheric magnetic fields, prominences and
coronal-adjacent targets.

## Getting the data

- **Format:** FITS level-1 Stokes cubes (slit × wavelength × Stokes × scan).
- **Access:** AIP/GREGOR science archive.
- **Volume:** GBs to tens of GB/day.
- **Watch for:** IFU-mode files need separate slice-to-spatial mapping
  metadata; slit mode and IFU mode ship differently structured cubes.
