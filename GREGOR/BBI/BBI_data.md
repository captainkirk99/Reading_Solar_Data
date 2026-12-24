# BBI: Blue-channel Broadband Imager

## Introduction

The Blue-channel Broadband Imager (BBI) is GREGOR's short-wavelength
imaging channel. It photographs the Sun in the blue and near-UV bands
where the upper photosphere and low chromosphere leave their strongest
signatures.

Blue light is hard light for solar telescopes. Seeing is worst at short
wavelengths, instrumental scattered light is highest, and the adaptive
optics correction that works well in the red degrades toward 400 nm.
A dedicated blue imager exists anyway because the diagnostic value is
real: Ca II H at 396.8 nm and the G-band at 430.5 nm trace magnetic
flux concentrations and chromospheric brightness with a contrast no red
filter matches.

BBI's job in the instrument suite is context at the blue end. While
GFPI scans lines in the visible and GRIS works the infrared, BBI
supplies the near-simultaneous Ca II H and G-band imaging that ties the
observation to the magnetic environment. It is frequently co-pointed
with GFPI scans for exactly that purpose.

The data are correspondingly simple. Two-dimensional images, a filter
wheel, and file counts driven by cadence rather than cube depth. The
complications are in the headers and the filter bookkeeping, not the
format.

## Description of the instrument

BBI is a broadband imaging channel covering roughly 350 to 450 nm behind
GREGOR's adaptive optics. Its standard filters include Ca II H at
396.8 nm, the G-band at 430.5 nm, and blue continuum bands, the classic
set for flux-tube and bright-point studies in the upper photosphere and
low chromosphere.

Operationally the instrument is simple. The camera takes sequences of
images at the set cadence while the AO loop holds the correction.
Because seeing correction degrades toward the blue, BBI benefits more
than most channels from good conditions, and it is often scheduled in
the best seeing windows of a campaign.

The filters carry the science. G-band brightness traces small magnetic
elements embedded in granular lanes; Ca II H goes higher still into the
chromosphere; continuum provides the photometric reference. Co-pointing
with GFPI lets users tie filtergram brightness to the Stokes-derived
magnetic structure.

On disk, BBI is the lightest data at GREGOR: plain FITS images at GB
per day scale. The trap is bookkeeping, not volume. Filter
identification can live in headers rather than filenames, so verify the
filter keyword before stacking or differencing a sequence.

## Getting the data

- **Format:** FITS 2-D images.
- **Access:** AIP/GREGOR science archive.
- **Volume:** GB/day scale.
- **Watch for:** filter identification is in headers rather than filenames
  in some releases; verify the filter keyword before combining sequences.
