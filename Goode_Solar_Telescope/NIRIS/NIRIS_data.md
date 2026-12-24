# NIRIS: Near-InfraRed Imaging Spectropolarimeter

## Intro

NIRIS is the GST's infrared imaging spectropolarimeter, producing vector
magnetograms from the Fe I 1.56 µm line, the most Zeeman-sensitive line in
routine solar use.

## Description of the instrument

Dual Fabry-Pérot etalons scan Fe I 1565 nm while a modulator cycles
polarization states, producing x × y × wavelength × Stokes cubes across the
whole field to provide fast vector magnetic maps of the photosphere.

## Getting the data

- **Format:** FITS Stokes cubes.
- **Access:** BBSO archive / VSO.
- **Volume:** GBs per scan sequence; tens of GB/day.
- **Watch for:** confirm the Stokes axis order empirically (don't assume
  IQUV), and check whether a file is modulated counts or demodulated
  Stokes; both circulate.
