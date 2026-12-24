# Goode Solar Telescope (GST)

The Goode Solar Telescope sits on a man-made island in Big Bear Lake in the
San Bernardino Mountains of southern California, at an elevation of roughly
2,060 m. The lake site was chosen deliberately: the water surrounding the
telescope suppresses the ground-layer turbulence that degrades seeing at
land-based sites, giving Big Bear a long-standing reputation for excellent
daytime image quality. With a 1.6-meter aperture, the GST was the
largest-aperture solar telescope in the world when it achieved first light,
and it remains the highest-resolution solar telescope in the United States.

The observatory has a layered history. Big Bear Solar Observatory was
founded in 1969 by the California Institute of Technology under Hal Zirin,
and for decades it produced some of the most influential observations of
solar flares and magnetic fields in the field. Operations passed to the New
Jersey Institute of Technology in 1997. The original dome and telescopes
were replaced by the New Solar Telescope, which saw first light in 2009 and
was renamed the Goode Solar Telescope in 2017 in honor of the late Philip
R. Goode, the NJIT solar physicist who led its development. The telescope
was also the first major solar facility designed around adaptive optics
from the start, and its high-order AO system, and later multi-conjugate
AO experiments, demonstrated that a ~1.5 m class telescope could deliver
diffraction-limited images of the photosphere and chromosphere for hours at
a time.

Scientifically, the GST has focused on the small-scale magnetic structure
of sunspots and pores, flare precursors, and the fine structure of the
chromosphere, exploiting its combination of visible and near-infrared
instrumentation. Its complementary full-disk H-alpha patrol provides
decades-spanning synoptic context that is valuable in its own right.

Looking ahead, the GST is positioned as a key complement to DKIST:
its southern-California longitude offers different weather and longitudinal
coverage, and coordinated campaigns pairing GST's visible/NIR imaging and
spectropolarimetry with DKIST's larger-aperture observations have already
become routine. Continuing instrument upgrades, including multi-conjugate
adaptive optics (clear-AO) development and next-generation infrared
spectropolarimetry, are planned to keep the facility scientifically
productive alongside the 4-m class telescopes.

## Instruments

- **VIS**: Visible Imaging Spectrometer (narrowband imager, filters incl. H-alpha, TiO, G-band)
- **NIRIS**: Near-InfraRed Imaging Spectropolarimeter (dual Fabry-Pérot, Fe I 1.56 µm polarimetry)
- **FISS**: Fast Imaging Solar Spectrograph (H-alpha / Ca II 8542 Å echelle spectrograph)
- **Broad-band Filter Imager (BFI)**: photospheric/chromospheric filter imaging
- **H-alpha full-disk patrol**: synoptic full-disk H-alpha imaging

## Instrument data overview

| Instrument | Type | Wavelength range | Data format | Typical volume |
|---|---|---|---|---|
| VIS | Narrowband imaging system | ~390-700 nm (TiO, G-band, H-alpha scans) | FITS | Hundreds of MB to several GB per observing run |
| BFI | Broadband filter imager | G-band, continuum, TiO, Ca II H | FITS | GB/day at high cadence |
| NIRIS | Imaging spectropolarimeter | Fe I 1565 nm (dual Fabry-Pérot) | FITS (Stokes IQUV cubes) | GBs per scan sequence; tens of GB/day |
| FISS | Echelle spectrograph | H-alpha (6563 Å), Ca II 8542 Å | FITS (raster cubes) | ~1 GB per raster; tens of GB/day |
| H-alpha patrol | Full-disk synoptic imager | H-alpha 6563 Å | FITS (archive also JPEG) | MB to hundreds of MB/day (1 image/10 to 60 s) |

Notes: GST data are served through the BBSO archive (bbso.njit.edu) and via
VSO. FITS is the standard product; `sunpy` handles loading. Adaptive-optics
corrected bursts mean file counts per run can be in the tens of thousands.
