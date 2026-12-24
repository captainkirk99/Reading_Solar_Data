# NIRIS: Near-InfraRed Imaging Spectropolarimeter

## Introduction

The Near-InfraRed Imaging Spectropolarimeter (NIRIS) is the Goode Solar
Telescope's vector magnetograph. It produces magnetic field maps of the
photosphere from the Fe I line at 1565 nm, the most Zeeman-sensitive
spectral line in routine solar use.

The 1565 nm line matters because its effective Landé factor and long
wavelength put it deep into the Zeeman saturation regime at sunspot
field strengths. Where a visible line's Stokes V profile must be
inverted with care, the 1.56 µm line splits the polarization signal
wide open, giving direct access to field strength and orientation.

NIRIS was built at BBSO under the NJIT program led by Phil Goode and
Wenda Cao, commissioned on the New Solar Telescope in the early 2010s.
It made the GST the leading US facility for high-resolution infrared
vector magnetometry in the pre-DKIST era, and it remains the GST's core
magnetograph.

The instrument complements the visible suite rather than replacing it.
VIS and FISS work the chromosphere in H-alpha; NIRIS anchors the
photospheric magnetic field beneath them. Coordinated GST observations
pairing the two are the standard way to trace flux emergence from
photosphere to chromosphere.

## Description of the instrument

NIRIS is an imaging spectropolarimeter built around dual Fabry-Pérot
etalons. The etalons step across the Fe I 1565 nm line profile while a
polarization modulator cycles Stokes states, producing x × y ×
wavelength × Stokes cubes over the full field of view with no slit
scanning.

The dual-etalon layout narrows the passband and suppresses parasitic
light, and the infrared detectors behind it cover the field at GST's
diffraction-limited scale. Each full cycle through wavelengths and
modulation states yields a vector magnetogram; sequences of cycles give
magnetic evolution at cadences of tens of seconds.

Standard products are Stokes cubes per scan, from which inversion codes
(or direct Zeeman diagnostics) derive field strength, inclination, and
azimuth maps. NIRIS vector magnetograms are the GST's flagship data
product for flare-precursor and flux-emergence studies.

On disk the main hazard is bookkeeping. Stokes axis order varies between
releases and should be confirmed empirically rather than assumed IQUV.
Both raw modulated counts and demodulated Stokes products circulate in
the archive, and reading a modulated file as a Stokes cube produces
nonsense that looks plausible until it does not.

## Getting the data

- **Format:** FITS Stokes cubes.
- **Access:** BBSO archive / VSO.
- **Volume:** GBs per scan sequence; tens of GB/day.
- **Watch for:** confirm the Stokes axis order empirically (don't assume
  IQUV), and check whether a file is modulated counts or demodulated
  Stokes; both circulate.
