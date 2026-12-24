# Cryo-NIRSP: Cryogenic Near-Infrared Spectro-Polarimeter

## Introduction

The Cryogenic Near-Infrared Spectro-Polarimeter (Cryo-NIRSP) is DKIST's
coronal instrument. It exists to measure the one quantity no other solar
instrument measures routinely: the magnetic field of the corona itself.

The coronal problem is contrast. The corona is a million times fainter
than the disk, and at visible wavelengths coronal emission lines are
swamped by scattered light. In the near-infrared the scattered sky
background falls steeply, and forbidden coronal lines such as Fe XIII at
1.074 µm become measurable. Cryo-NIRSP was built to exploit that window,
in part by cooling the whole instrument to suppress its own thermal
emission.

The scientific payoff is direct coronal magnetometry. The polarization
of coronal emission lines encodes the magnetic field direction and, with
effort, its strength. Before Cryo-NIRSP, coronal field measurements came
from rare eclipses, radio techniques, or extrapolation from the
photosphere. Routine off-limb spectropolarimetry changes that situation
fundamentally.

Cryo-NIRSP also works on the disk, where its longer wavelengths reach
cooler and more Zeeman-sensitive regimes than the visible instruments.
But its signature science is off-limb, where it trades adaptive optics
performance for access to a parameter space no previous facility
instrument could reach.

## Description of the instrument

Cryo-NIRSP is a slit spectrograph covering roughly 1 to 5 µm, with the
instrument optics cooled to cryogenic temperatures. Cooling matters
because at wavelengths beyond ~2 µm an instrument at ambient temperature
glows in its own thermal emission, swamping the faint coronal lines it is
meant to detect.

The target lines are coronal and chromospheric emission features: Fe XIII
at 1.074 and 1.079 µm, He I at 1.083 µm, Si X at 1.43 µm, and lines of
Fe IX and Si IX in the 2.8 to 4 µm region. These are forbidden lines
invisible against the bright disk but measurable off-limb, where the
scattered-light background at Haleakalā is among the lowest on Earth.

Full Stokes polarimetry is supported, which is the point of the
instrument. Coronal Stokes signals are typically at the 1% level, so
integration times are long and polarimetric calibration is a first-order
concern, not an afterthought. Users should check the calibration quality
flags in level-1 headers before interpreting IQUV products.

Off-limb operation also changes the observing geometry. Pointing is
referenced to the limb rather than disk features, adaptive optics works
poorly or not at all without bright disk structure to lock onto, and the
WCS metadata follows different conventions than disk-pointed data.
Cryo-NIRSP files are smaller than the visible-suite products, but they
demand the most care at the calibration and geometry levels.

## Getting the data

- **Format:** FITS spectral cubes; smaller files than the visible suite.
- **Access:** DKIST Data Center, Globus or `dkist` package.
- **Volume:** tens of GB per program, the lightest data footprint at DKIST.
- **Watch for:** off-limb pointing means reduced/variable AO performance and
  different WCS handling; coronal Stokes signals are ~1% polarized; check
  level-1 calibration quality flags before interpreting IQUV.
