# H-alpha patrol: full-disk synoptic imaging

## Introduction

BBSO's full-disk H-alpha patrol is the longest-running data product the
site produces. A dedicated telescope photographs the whole solar disk in
H-alpha light every tens of seconds, and the archive of that monitoring
now spans more than five decades.

The patrol predates the Goode Solar Telescope itself. Big Bear began
H-alpha flare patrol work in the 1970s on film, and the digitized film
archive is part of the same product stream as the modern digital FITS
data. The observing program has outlived three telescope generations at
the site.

The scientific value is continuity. Filament eruptions, flare onset,
and chromospheric evolution need whole-disk context at moderate
resolution more than they need diffraction-limited detail, and a
50-year baseline lets rare events be studied against a statistically
meaningful background. Space-weather operations use the same data
operationally.

For data users the patrol is the opposite problem from the
high-resolution instruments. The data are small and simple; the
challenge is the archive's heterogeneity. Modern FITS, digitized film,
and JPEG browse products coexist under one heritage, and metadata
quality falls off sharply before the digital era.

## Description of the instrument

The patrol is a dedicated full-disk telescope with an H-alpha filter at
6563 Å. It images the whole solar disk on a fixed cadence, typically
one image every tens of seconds, rather than tracking a small field at
high resolution.

The observing program is synoptic, meaning the goal is coverage over
time rather than depth. Frames are recorded through the observing day
and archived per timestamp, producing a uniform sequence suitable for
flare catalogs, filament studies, and space-weather context.

The modern data stream is digital FITS. The historical stream is
different: decades of patrol film shot on earlier BBSO telescopes,
much of it now digitized into image files with minimal metadata. The
two eras share a product name but not a file structure.

Practical consequence: a reader that works on 2020s patrol FITS will
fail silently or loudly on a 1985 scanned frame. Date and provenance
must be checked per file, and filename timestamp conventions are often
the only reliable metadata for the older material.

## Getting the data

- **Format:** FITS full-disk images (recent years); JPEG browse images;
  older scans vary.
- **Access:** BBSO archive (ftp/web), VSO.
- **Volume:** MB to hundreds of MB/day.
- **Watch for:** the archive mixes modern FITS with digitized film;
  metadata quality drops sharply for pre-2000 data; filenames carry the
  timestamp convention.
