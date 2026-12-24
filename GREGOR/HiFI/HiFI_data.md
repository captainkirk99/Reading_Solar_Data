# HiFI: High-resolution Fast Imager

## Intro

HiFI is GREGOR's high-cadence context imager for speckle-burst imaging that
produces reconstructed diffraction-limited frames.

## Description of the instrument

Fast cameras taking short-exposure bursts (~450 to 860 nm), reconstructed by
speckle interferometry (KISIP/speckle pipeline) into near-diffraction-limited
images. Usually run alongside GFPI/GRIS for context and post-facto
alignment.

## Getting the data

- **Format:** FITS containing raw burst cubes (large) and reconstructed frames
  (level-2, small).
- **Access:** AIP/GREGOR science archive.
- **Volume:** tens to hundreds of GB/day raw; modest for reconstructed
  products; prefer level-2 unless the burst statistics are needed.
- **Watch for:** raw and reconstructed products live in separate
  directories; reconstruction metadata (which frames were used) is in
  headers.
