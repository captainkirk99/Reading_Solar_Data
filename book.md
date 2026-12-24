```{=opendocument}
<text:p text:style-name="Title">Reading Solar Data</text:p>
<text:p text:style-name="Text_20_body"/>
<text:p text:style-name="Text_20_body"/>
<text:p text:style-name="Text_20_body"/>
<text:p text:style-name="Text_20_body"/>
<text:p text:style-name="Text_20_body"/>
<text:p text:style-name="Subtitle">A Telescope-by-Telescope Guide to Reading Ground-Based Solar Data with Python</text:p>
<text:p text:style-name="Text_20_body"/>
<text:p text:style-name="Text_20_body"/>
<text:p text:style-name="Text_20_body"/>
<text:p text:style-name="Text_20_body"/>
<text:p text:style-name="Text_20_body"/>
<text:p text:style-name="First_20_paragraph">Edward Hartnett</text:p>
```


PAGEBREAK_PLACEHOLDER

&nbsp;

&nbsp;

&nbsp;

&nbsp;

&nbsp;

&nbsp;

&nbsp;

&nbsp;

&nbsp;

&nbsp;

&nbsp;

&nbsp;

&nbsp;

&nbsp;

&nbsp;

&nbsp;

&nbsp;

&nbsp;

&nbsp;

&nbsp;

&nbsp;

&nbsp;

&nbsp;

Copyright © 2027 by Edward Hartnett.
All Rights Reserved.

Edition 1.0

Front Cover: 
Credit: NSO/NSF/AURA

The Daniel K. Inouye Solar Telescope has produced the highest
resolution image of the Sun’s surface ever taken. In this picture
taken at 789nm, we can see features as small as 30km (18 miles) in
size for the first time ever. The image shows a pattern of turbulent,
“boiling” gas that covers the entire sun. The cell-like structures,
each about the size of Texas, are the signature of violent motions
that transport heat from the inside of the sun to its surface. Hot
solar material (plasma) rises in the bright centers of “cells, ” cools
off and then sinks below the surface in dark lanes in a process known
as convection. In these dark lanes we can also see the tiny, bright
markers of magnetic fields. Never before seen to this clarity, these
bright specks are thought to channel energy up into the outer layers
of the solar atmosphere called the corona. These bright spots may be
at the core of why the solar corona is more than a million degrees!

This image covers an area 36,500 × 36,500 km (22,600 × 22,600 miles or
51 × 51 arcseconds).


PAGEBREAK_PLACEHOLDER

```{=opendocument}
<text:p text:style-name="Heading">Dedication</text:p>
```

To Maureen, for her support and encouragement over the years.


PAGEBREAK_PLACEHOLDER

```{=opendocument}
<text:p text:style-name="Heading">Foreword</text:p>
```

We cannot understand the star we orbit without looking at it closely. Only with dedicated ground-based telescopes, equipped with adaptive optics and specialized instruments, can we obtain the data needed to understand our Sun.

The last few decades have seen dramatic improvement in instrument capability. The result is an ever-growing wealth of solar physics data, much of it freely available to anyone.

As instruments become more capable, they return more data, and data richer in organization and metadata. Solar data are most frequently stored in FITS files. To learn more about scientific data formats in general, see my previous book The NetCDF Developer's Handbook: The Authoritative Guide to Writing High-Performance Programs for Scientific Data Management, available on Amazon.

But it's hard to keep track of the growing list of instruments and telescopes. This book attempts to fill that need with a quick introduction to each observatory and instrument, followed by a practical guide to reading the science data files in python. I hope these summaries and code examples help scientists attempting to make the most of the new instruments and data sets.

While organizing these notes into book form, I could not resist taking advantage of the amazing capabilities of Kindle Direct to include color photos and graphics. The telescopes, instruments, and data graphics add color and visual impact. I hope readers enjoy seeing these instruments and data as much as I do.

Note: by now, all programmers should be using LLMs to assist with their work. This book is no exception. All work has been originated by me, with LLM assistance in finding material, organizing notes, and handling style and formatting issues. Programmers interested in learning more may be interested in a previous book: The Agentic Engineer: A Senior Engineer’s Guide to Building Reliable, Production-Grade Apps with the Windsurf IDE, available on Amazon.


PAGEBREAK_PLACEHOLDER

TOC_PLACEHOLDER


# Chapter 1: DKIST, the Daniel K. Inouye Solar Telescope

Located on Haleakalā, Maui. Operated by NSO (NSF). 4-meter aperture.

## Instruments

- **VBI**: Visible Broadband Imager
- **ViSP**: Visible Spectro-Polarimeter
- **VTF**: Visible Tunable Filter (imaging spectropolarimeter; Fabry-Pérot based)
- **DL-NIRSP**: Diffraction-Limited Near-Infrared Spectro-Polarimeter
- **Cryo-NIRSP**: Cryogenic Near-Infrared Spectro-Polarimeter (coronal/limb observations)

## Instrument data overview

| Instrument | Type | Wavelength range | Data format | Typical volume |
|---------------|------------------|-------------------|-----------------|---------------------|
| VBI | Broadband imager | ~390 to 860 nm (filters: Ca II K, G-band, continuum, H-alpha, TiO) | FITS (+ ASDF metadata) | ~1 to 4 GB per tile; can reach several TB/day at full cadence |
| ViSP | Spectropolarimeter (3 arms) | ~380 to 900 nm | FITS (level-1 calibrated; ASDF headers) | Tens of GB per dataset; hundreds of GB/day |
| VTF | Imaging Fabry-Pérot spectropolarimeter | ~520 to 870 nm | FITS + ASDF | Multi-TB/day potential; among the largest producers |
| DL-NIRSP | Fiber-fed diffraction-limited IR spectropolarimeter | ~500 to 1800 nm | FITS + ASDF | Tens to hundreds of GB per observation program |
| Cryo-NIRSP | Cryogenic IR spectropolarimeter (coronal) | ~1000 to 5000 nm | FITS + ASDF | Smaller volumes, tens of GB per program |

Notes: DKIST level-1 data are distributed through the DKIST Data Center
(data.dkist.nso.edu) as FITS files bundled with ASDF-based metadata. Search
and retrieval is via the DKIST API / Globus / `dkist` Python package
(`dkist` + `sunpy`/`ndcube` ecosystem). Facility data are public after a
proprietary period.


## VBI: Visible Broadband Imager

### Intro

VBI is DKIST's highest-cadence imaging instrument, the workhorse for
diffraction-limited photospheric and chromospheric context at visible
wavelengths.

### Description of the instrument

Two channels (VBI-Blue ~390 to 550 nm, VBI-Red ~550 to 860 nm) with interference
filters including Ca II K, G-band, continuum, TiO and H-alpha. Interference
filters combined with DKIST's adaptive optics deliver the largest-aperture
broadband solar images in the world; the red channel can run H-alpha
spectral scans by stepping a filter. Data arrive as spatial tiles; a single
"exposure" is a mosaic of tiled fields.

### Getting the data

- **Format:** FITS image cubes per tile + ASDF-embedded metadata (WCS).
- **Access:** DKIST Data Center (data.dkist.nso.edu), dataset-level via
  Globus or the `dkist` Python package (`load_dataset` → lazy dask arrays).
- **Volume:** ~1 to 4 GB per tile; potentially several TB/day at full cadence;
  always inspect one tile before pulling a dataset.
- **Watch for:** tiled mosaics (per-tile files), filter index ordering, and
  WCS living in the ASDF extension rather than FITS headers.


## ViSP: Visible Spectro-Polarimeter

### Intro

ViSP is DKIST's slit-based visible spectropolarimeter, providing precision Stokes
spectra for photospheric/chromospheric magnetic field measurement.

### Description of the instrument

Three independently configurable spectral arms covering ~380 to 900 nm, so a
single raster can sample (for example) Fe I 630 nm, Ca II 854 nm and a
second magnetically sensitive line simultaneously. Full Stokes (IQUV)
polarimetry via a rotating modulator; slit-scan rasters build maps of
spectrum × position × time.

### Getting the data

- **Format:** FITS spectral cubes (slit position × wavelength × Stokes),
  level-1 calibrated; ASDF metadata extension.
- **Access:** DKIST Data Center via dataset id, using Globus download or the
  `dkist` Python package.
- **Volume:** tens of GB per dataset; hundreds of GB/day.
- **Watch for:** the three arms ship as separate extensions/files; map
  arm → spectral window via headers; demodulated Stokes at level-1 vs raw
  modulation counts at level-0 (not publicly distributed).


## VTF: Visible Tunable Filter

### Intro

VTF is DKIST's imaging spectropolarimeter, using narrowband filter scans that
image the full field of view at each tuned wavelength, combining spectral
and polarimetric information.

### Description of the instrument

A Fabry-Pérot interferometer pair tunable across ~520 to 870 nm (Na I D1,
Fe I, Ca II, H-alpha region). Unlike a slit spectrograph it captures the
whole field per wavelength step, producing x × y × wavelength × Stokes
hypercubes, with the largest data rate of the DKIST first-light suite.

### Getting the data

- **Format:** FITS hypercubes + ASDF metadata.
- **Access:** DKIST Data Center, Globus or `dkist` package.
- **Volume:** multi-TB/day potential, the largest producer in the suite.
  Slice by wavelength/Stokes before downloading or computing.
- **Watch for:** etalon step ordering vs physical wavelength, and cube size:
  eager loading a full VTF scan will exhaust memory; use dask-backed
  slicing through `dkist.Dataset`.


## DL-NIRSP: Diffraction-Limited Near-Infrared Spectro-Polarimeter

### Intro

DL-NIRSP is DKIST's fibre-fed near-infrared spectropolarimeter, sampling
many sky positions simultaneously for high-cadence 2-D magnetic maps.

### Description of the instrument

An integral field unit of optical fibres (~500 to 1800 nm) feeds a
spectrograph, so each exposure returns a sparse 2-D array of spectra rather
than a slit. Full Stokes polarimetry; designed to co-observe with ViSP and
VBI to combine photosphere+chromosphere magnetic context.

### Getting the data

- **Format:** FITS containing fibre-array spectra with a fibre→sky-position mapping
  in metadata (level-1).
- **Access:** DKIST Data Center, Globus or `dkist` package.
- **Volume:** tens to hundreds of GB per program.
- **Watch for:** the fibre→position lookup: raw files index spectra by
  fibre number, not sky coordinates; reconstruction to 2-D maps uses the
  IFU metadata. Non-uniform fibre sampling means no regular grid in x and y.


## Cryo-NIRSP: Cryogenic Near-Infrared Spectro-Polarimeter

### Intro

Cryo-NIRSP is DKIST's cryogenic infrared spectropolarimeter, purpose-built
for the faint off-limb corona; its signature science is coronal magnetic
field polarimetry.

### Description of the instrument

Cryogenically cooled (~1 to 5 µm) slit spectrograph targeting coronal lines
(e.g. Fe XIII 1.074/1.079 µm, He I 1.083 µm, Si X 1.43 µm, Fe IX ~2.8 to 4 µm
range). Full Stokes polarimetry of emission lines that are invisible at
visible wavelengths; thermal background suppression is the reason for the
cryostat.

### Getting the data

- **Format:** FITS spectral cubes; smaller files than the visible suite.
- **Access:** DKIST Data Center, Globus or `dkist` package.
- **Volume:** tens of GB per program, the lightest data footprint at DKIST.
- **Watch for:** off-limb pointing means reduced/variable AO performance and
  different WCS handling; coronal Stokes signals are ~1% polarized; check
  level-1 calibration quality flags before interpreting IQUV.


# Chapter 2: Goode Solar Telescope (GST)

Formerly the New Solar Telescope (NST) at Big Bear Solar Observatory (BBSO),
California. Operated by NJIT. 1.6-meter aperture.

## Instruments

- **VIS**: Visible Imaging Spectrometer (narrowband imager, filters incl. H-alpha, TiO, G-band)
- **NIRIS**: Near-InfraRed Imaging Spectropolarimeter (dual Fabry-Pérot, Fe I 1.56 µm polarimetry)
- **FISS**: Fast Imaging Solar Spectrograph (H-alpha / Ca II 8542 Å echelle spectrograph)
- **Broad-band Filter Imager (BFI)**: photospheric/chromospheric filter imaging
- **H-alpha full-disk patrol**: synoptic full-disk H-alpha imaging

## Instrument data overview

| Instrument | Type | Wavelength range | Data format | Typical volume |
|----------------|-----------|----------------|--------------------------|---------------------|
| VIS | Narrowband imaging system | ~390 to 700 nm (TiO, G-band, H-alpha scans) | FITS | Hundreds of MB to several GB per observing run |
| BFI | Broadband filter imager | G-band, continuum, TiO, Ca II H | FITS | GB/day at high cadence |
| NIRIS | Imaging spectropolarimeter | Fe I 1565 nm (dual Fabry-Pérot) | FITS (Stokes IQUV cubes) | GBs per scan sequence; tens of GB/day |
| FISS | Echelle spectrograph | H-alpha (6563 Å), Ca II 8542 Å | FITS (raster cubes) | ~1 GB per raster; tens of GB/day |
| H-alpha patrol | Full-disk synoptic imager | H-alpha 6563 Å | FITS (archive also JPEG) | MB to hundreds of MB/day (1 image/10 to 60 s) |

Notes: GST data are served through the BBSO archive (bbso.njit.edu) and via
VSO. FITS is the standard product; `sunpy` handles loading. Adaptive-optics
corrected bursts mean file counts per run can be in the tens of thousands.


## VIS: Visible Imaging Spectrometer

### Intro

VIS is the GST's narrowband imaging system, producing speckle-reconstructed
photospheric/chromospheric movies, and is the instrument most external
observers have used.

### Description of the instrument

Broadband/narrowband channel with a tunable filter scanning spectral lines
(e.g. H-alpha wing scans, TiO 705.7 nm, G-band). High-order adaptive optics
plus speckle reconstruction produce diffraction-limited image sequences;
typical use is time series of bursts reconstructed into level-1 movies.

### Getting the data

- **Format:** FITS image sequences (raw bursts and/or reconstructed level-1).
- **Access:** BBSO data archive (bbso.njit.edu) and VSO.
- **Volume:** hundreds of MB to several GB per run; tens of thousands of files
  per burst day; enumerate first.
- **Watch for:** nonstandard headers (plate scale in custom keywords) and
  raw vs reconstructed products shipped side by side.


## BFI: Broad-band Filter Imager

### Intro

BFI is the GST's broadband context imager, the everyday photospheric and
low-chromospheric imaging channel.

### Description of the instrument

Fixed interference filters (G-band, continuum, TiO, Ca II H) behind the
adaptive-optics system. Simple imaging, fast cadence; typically operated
alongside NIRIS or FISS for context.

### Getting the data

- **Format:** FITS 2-D images, high file counts.
- **Access:** BBSO archive / VSO.
- **Volume:** GB/day at high cadence.
- **Watch for:** per-filter file streams (channels are separate files), and
  AO-locked vs unlocked frames interleaved in a burst.


## NIRIS: Near-InfraRed Imaging Spectropolarimeter

### Intro

NIRIS is the GST's infrared imaging spectropolarimeter, producing vector
magnetograms from the Fe I 1.56 µm line, the most Zeeman-sensitive line in
routine solar use.

### Description of the instrument

Dual Fabry-Pérot etalons scan Fe I 1565 nm while a modulator cycles
polarization states, producing x × y × wavelength × Stokes cubes across the
whole field to produce fast vector magnetic maps of the photosphere.

### Getting the data

- **Format:** FITS Stokes cubes.
- **Access:** BBSO archive / VSO.
- **Volume:** GBs per scan sequence; tens of GB/day.
- **Watch for:** confirm the Stokes axis order empirically (don't assume
  IQUV), and check whether a file is modulated counts or demodulated
  Stokes; both circulate.


## FISS: Fast Imaging Solar Spectrograph

### Intro

FISS is the GST's echelle spectrograph, producing high spectral-resolution rasters
of the chromosphere in H-alpha and Ca II 8542 Å.

### Description of the instrument

A slit-scanning echelle spectrograph recording the two chromospheric lines
simultaneously on one detector (or paired cameras). Each raster step yields
full line profiles across the slit, enabling velocity diagnostics via bisectors and
line-core intensities.

### Getting the data

- **Format:** FITS raster cubes (slit × wavelength × scan step).
- **Access:** BBSO archive / VSO.
- **Volume:** ~1 GB per raster; tens of GB/day.
- **Watch for:** the two lines live at different wavelength windows or
  orders; map the wavelength axis per line via headers; scan-direction
  metadata needed to reconstruct raster maps.


## H-alpha patrol: full-disk synoptic imaging

### Intro

BBSO's full-disk H-alpha patrol provides decades of continuous chromospheric
monitoring and is the longest-running product the site produces.

### Description of the instrument

A dedicated full-disk telescope imaging the whole solar disk in H-alpha
6563 Å every tens of seconds, for flare/filament monitoring and synoptic
archives stretching back to the 1970s (much of it digitized film).

### Getting the data

- **Format:** FITS full-disk images (recent years); JPEG browse images;
  older scans vary.
- **Access:** BBSO archive (ftp/web), VSO.
- **Volume:** MB to hundreds of MB/day.
- **Watch for:** the archive mixes modern FITS with digitized film;
  metadata quality drops sharply for pre-2000 data; filenames carry the
  timestamp convention.


# Chapter 3: GREGOR

1.5-meter solar telescope at Teide Observatory, Tenerife, Spain.
Operated by the Leibniz Institute for Astrophysics Potsdam (KIS/AIP)
with German consortium partners.

## Instruments

- **GFPI**: GREGOR Fabry-Pérot Interferometer (imaging spectropolarimeter; now also branded HiFI+)
- **GRIS**: GREGOR Infrared Spectrograph (spectropolarimeter, incl. slit-scan and IFU modes)
- **HiFI**: High-resolution Fast Imager (broadband/narrowband imaging with speckle reconstruction)
- **BBI**: Blue-channel Broadband Imager
- **ZIMPOL-style polarimetry / multi-channel context imagers**: depending on campaign

## Instrument data overview

| Instrument | Type | Wavelength range | Data format | Typical volume |
|---------------|-------------------|-------------------|-----------------|---------------------|
| GFPI | Fabry-Pérot imaging spectropolarimeter | ~530 to 860 nm (e.g. Fe I lines, Ca II, H-alpha) | FITS (level-1/2 cubes) | GBs to tens of GB per spectral scan |
| GRIS | IR slit spectrograph (+ IFU option) | ~1.0 to 1.8 µm (incl. 1.56 µm polarimetry) | FITS (level-1 cubes, Stokes) | GBs to tens of GB/day |
| HiFI | High-cadence imaging (speckle) | ~450 to 860 nm | FITS (burst cubes + reconstructed) | Tens to hundreds of GB/day raw |
| BBI | Broadband imager | Blue/UV ~350 to 450 nm (Ca II H, G-band, continuum) | FITS | GB/day scale |

Notes: GREGOR data are archived at AIP (science-archive) and distributed as
FITS; level-2 products include speckle-reconstructed images and inverted
spectropolarimetry. Data policy is campaign-based; coordinated campaigns
(e.g. with DKIST, Solar Orbiter) may have separate release terms.


## GFPI: GREGOR Fabry-Pérot Interferometer

### Intro

GFPI is GREGOR's imaging spectropolarimeter, the flagship science channel,
now also operated under the HiFI+ upgrade branding.

### Description of the instrument

Dual Fabry-Pérot etalons scanning visible lines (~530 to 860 nm: Fe I lines,
Ca II, H-alpha) across the full field of view with a polarimeter producing
x × y × wavelength × Stokes cubes. Level-2 pipelines deliver speckle- and
multi-object-multi-frame (MOMFBD-) reconstructed scans plus inverted
physical parameters.

### Getting the data

- **Format:** FITS cubes (level-1 calibrated; level-2
  reconstructed/inverted).
- **Access:** AIP/GREGOR science archive (science.aip.de), with campaign-based
  releases.
- **Volume:** GBs to tens of GB per spectral scan.
- **Watch for:** always confirm the processing level; inverted products may
  not be FITS in all releases (some ship as binary formats).


## GRIS: GREGOR Infrared Spectrograph

### Intro

GRIS is GREGOR's infrared slit spectrograph, providing high-resolution IR spectra
and spectropolarimetry including the 1.56 µm vector-magnetic window.

### Description of the instrument

Grating spectrograph covering ~1.0 to 1.8 µm (He I 1083 nm, Fe I 1565 nm)
with slit-scan and (in later campaigns) image-slicer/IFU modes. Full Stokes
polarimetry; used for photospheric magnetic fields, prominences and
coronal-adjacent targets.

### Getting the data

- **Format:** FITS level-1 Stokes cubes (slit × wavelength × Stokes × scan).
- **Access:** AIP/GREGOR science archive.
- **Volume:** GBs to tens of GB/day.
- **Watch for:** IFU-mode files need separate slice-to-spatial mapping
  metadata; slit mode and IFU mode ship differently structured cubes.


## HiFI: High-resolution Fast Imager

### Intro

HiFI is GREGOR's high-cadence context imager, using speckle-burst imaging that
produces reconstructed diffraction-limited frames.

### Description of the instrument

Fast cameras taking short-exposure bursts (~450 to 860 nm), reconstructed by
speckle interferometry (KISIP/speckle pipeline) into near-diffraction-limited
images. Usually run alongside GFPI/GRIS for context and post-facto
alignment.

### Getting the data

- **Format:** FITS containing raw burst cubes (large) and reconstructed frames
  (level-2, small).
- **Access:** AIP/GREGOR science archive.
- **Volume:** tens to hundreds of GB/day raw; modest for reconstructed
  products; prefer level-2 unless the burst statistics are needed.
- **Watch for:** raw and reconstructed products live in separate
  directories; reconstruction metadata (which frames were used) is in
  headers.


## BBI: Blue-channel Broadband Imager

### Intro

BBI is GREGOR's blue/UV broadband imager, providing high-chromospheric context in
Ca II H, G-band and blue continuum.

### Description of the instrument

A broadband channel covering ~350 to 450 nm (Ca II H 396.8 nm, G-band
430.5 nm, blue continuum), capturing the brightness-sensitive upper
photosphere/chromosphere. Simple imaging, often co-pointed with GFPI scans.

### Getting the data

- **Format:** FITS 2-D images.
- **Access:** AIP/GREGOR science archive.
- **Volume:** GB/day scale.
- **Watch for:** filter identification is in headers rather than filenames
  in some releases; verify the filter keyword before combining sequences.


# Chapter 4: Sunspot Solar Observatory

Located in Lincoln National Forest (Sacramento Peak), New Mexico.
Home of the Richard B. Dunn Solar Telescope (DST); formerly the NSO
Sacramento Peak facilities.

## Instruments

- **FIRS**: Facility Infrared Spectropolarimeter (multi-line IR slit spectrograph)
- **IBIS**: Interferometric BI-dimensional Spectrometer (imaging spectropolarimeter, dual Fabry-Pérot)
- **ROSA**: Rapid Oscillations in the Solar Atmosphere (multi-band imager)
- **HARDcam**: H-alpha Rapid Dynamics camera
- **DOT-like diffraction-limited imaging / adaptive-optics corrected camera systems**
- **SPS / synoptic patrol instruments**: full-disk and prominence monitoring

## Instrument data overview

| Instrument | Type | Wavelength range | Data format | Typical volume |
|-----------------|-------------------|----------------|-----------------|---------------------|
| FIRS | IR slit spectropolarimeter | ~630 to 1565 nm (He I 1083 nm, Fe I 1.56 µm) | FITS (Stokes rasters) | Hundreds of MB to GB per raster; GBs/day |
| IBIS | Dual Fabry-Pérot imaging spectropolarimeter | ~550 to 870 nm (Na D1, Ca II 8542, H-alpha) | FITS (spectral-Stokes cubes) | Multi-GB per scan; tens of GB/day |
| ROSA | Multi-channel imager | 350 to 460 nm (Ca II K, G-band, continuum) + H-alpha core | FITS (burst cubes) | Tens to hundreds of GB/day raw |
| HARDcam | High-cadence H-alpha imager | H-alpha 6563 Å | FITS | Tens of GB/day |
| Synoptic/patrol | Full-disk monitors | H-alpha, Ca II K, continuum | FITS / JPEG browse | MB to GB/day |

Notes: DST data historically distributed via NSO and the observatory's
archive as FITS; many datasets also indexed in VSO. Sac Peak active-region
track archives (flare patrol films) exist in digitized form; formats vary
(scanned film → FITS/PNG). Confirm provenance per dataset.


## FIRS: Facility Infrared Spectropolarimeter

### Intro

FIRS is the Dunn Solar Telescope's facility IR slit spectropolarimeter, providing
multi-line infrared spectroscopy for magnetic and prominence physics.

### Description of the instrument

A facility grating spectrograph configurable across ~630 to 1565 nm (He I
1083 nm triplet, Fe I 1.56 µm, Na I D1) with full Stokes polarimetry. Slit
rasters build spectropolarimetric maps; the instrument can cover several
spectral windows per raster.

### Getting the data

- **Format:** FITS Stokes rasters (slit × wavelength × Stokes × step).
- **Access:** NSO/DST archives, VSO.
- **Volume:** hundreds of MB to GB per raster; GBs/day.
- **Watch for:** rasters mix spectral lines; map index → line via headers;
  never assume a single spectral window.


## IBIS: Interferometric BI-dimensional Spectrometer

### Intro

IBIS is the DST's imaging spectropolarimeter, producing high-resolution spectral
scans of the full field using dual Fabry-Pérot etalons.

### Description of the instrument

Dual Fabry-Pérot imaging spectrometer covering ~550 to 870 nm (Na I D1,
Fe I, Ca II 8542 Å, H-alpha), with optional polarimetry. Produces x × y ×
wavelength (× Stokes) cubes; widely used for chromospheric dynamics and
flares (co-developed with INAF-Arcetri).

### Getting the data

- **Format:** FITS cubes containing raw modulation or demodulated Stokes products.
- **Access:** NSO/DST archives, VSO; some datasets via the IBIS data pages.
- **Volume:** multi-GB per scan; tens of GB/day.
- **Watch for:** raw files are pre-demodulation beamsplitter channels;
  reading them as images is misleading; use the demodulated product unless
  doing calibration work.


## ROSA: Rapid Oscillations in the Solar Atmosphere

### Intro

ROSA is the DST's multi-channel fast imager, providing simultaneous burst imaging in
up to six bands, built for wave and dynamics studies.

### Description of the instrument

Up to six synchronized cameras (350 to 460 nm bands: Ca II K, G-band, blue
continuum, plus H-alpha core) taking speckle-reconstructable bursts at
~10 to 30 fps. Designed for propagating-wave and oscillation science where
channel-to-channel timing is critical.

### Getting the data

- **Format:** FITS burst cubes per channel.
- **Access:** NSO/DST archives, VSO.
- **Volume:** tens to hundreds of GB/day raw.
- **Watch for:** channels are separate files; co-alignment and timing sync
  between bands is manual; check per-channel exposure metadata.


## HARDcam: H-alpha Rapid Dynamics camera

### Intro

HARDcam is the DST's high-cadence H-alpha camera, providing fast chromospheric
imaging for spicules, fibrils and flare dynamics.

### Description of the instrument

A single high-frame-rate camera at H-alpha 6563 Å producing long
high-cadence movies of the chromosphere. It is often co-pointed with ROSA and
IBIS.

### Getting the data

- **Format:** FITS image sequences/cubes.
- **Access:** NSO/DST archives, VSO.
- **Volume:** tens of GB/day.
- **Watch for:** speckle reconstruction is a separate level; check whether
  the product is raw bursts or reconstructed movies.


## Synoptic patrols: Sac Peak full-disk monitors

### Intro

The observatory's synoptic program provides long-run full-disk monitoring in
H-alpha, Ca II K and continuum, including the historical flare patrol film
archive.

### Description of the instrument(s)

Dedicated patrol telescopes producing regular full-disk images, plus a
decades-deep archive of flare patrol film from Sacramento Peak (much of it
since digitized). The site also hosts international synoptic instruments
over the years.

### Getting the data

- **Format:** mixed: FITS for modern patrols; digitized film frames
  (FITS/PNG) for historical patrols; JPEG browse products.
- **Access:** NSO archives, VSO, digitized film collections.
- **Volume:** MB to GB/day.
- **Watch for:** provenance varies enormously; scanned film has minimal
  header metadata (date may live only in the filename). Confirm the era and
  digitization pipeline before building a reader.
