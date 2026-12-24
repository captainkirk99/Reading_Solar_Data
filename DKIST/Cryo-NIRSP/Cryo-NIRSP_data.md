# Cryo-NIRSP: Cryogenic Near-Infrared Spectro-Polarimeter

## Intro

Cryo-NIRSP is DKIST's cryogenic infrared spectropolarimeter, purpose-built
for the faint off-limb corona; its signature science is coronal magnetic
field polarimetry.

## Description of the instrument

Cryogenically cooled (~1 to 5 µm) slit spectrograph targeting coronal lines
(e.g. Fe XIII 1.074/1.079 µm, He I 1.083 µm, Si X 1.43 µm, Fe IX ~2.8 to 4 µm
range). Full Stokes polarimetry of emission lines that are invisible at
visible wavelengths; thermal background suppression is the reason for the
cryostat.

## Getting the data

- **Format:** FITS spectral cubes; smaller files than the visible suite.
- **Access:** DKIST Data Center, Globus or `dkist` package.
- **Volume:** tens of GB per program, the lightest data footprint at DKIST.
- **Watch for:** off-limb pointing means reduced/variable AO performance and
  different WCS handling; coronal Stokes signals are ~1% polarized; check
  level-1 calibration quality flags before interpreting IQUV.
