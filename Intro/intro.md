# Introduction

This book is a practical guide to finding, understanding, and reading data from ground-based solar observatories. Each observatory chapter introduces its instruments and data products, then shows how to inspect science files with Python.

The examples focus on understanding file structure, interpreting metadata, and taking the first steps toward working with images, spectra, and related observations. Readers should have a basic familiarity with Python and scientific computing.

## Data Formats

Astronomical data, including solar data, are usually distributed in FITS format. FITS can store images, spectra, tables, and the metadata needed to interpret them. Some modern data products also use ASDF to describe more complex structures, including the coordinate transformations that connect array indices to positions on the Sun.

A file format tells us how information is stored, not what every number means. Two instruments can both produce valid FITS files while organizing their data very differently. Before reading an unfamiliar product, check its data level, array dimensions, units, and coordinate metadata. A calibrated intensity image, a sequence of raw detector exposures, and a magnetic-field map require different interpretation even when their filenames end in `.fits`.

### FITS

The Flexible Image Transport System (FITS) is a long-established standard for astronomical data. A FITS file contains one or more header-data units, usually called HDUs. Each HDU has a header and may have a data array or table. The first is the primary HDU; additional HDUs are extensions. The primary HDU may contain the science image, or it may contain only metadata while the measurements live in extensions.

Headers consist of keyword-value records, often with explanatory comments. Standard keywords describe the stored data: `BITPIX` identifies the numeric storage type, `NAXIS` gives the number of array dimensions, and `NAXIS1`, `NAXIS2`, and subsequent keywords give their lengths. Other keywords may record exposure time, observation time, wavelength, units, and processing history. Instrument-specific keywords add details that must be interpreted using the product documentation.

FITS images are not limited to two dimensions. An array might contain two spatial axes, or it might include wavelength, time, polarization, or scan position. Do not infer the axis meanings from the array shape alone. World Coordinate System (WCS) metadata describe how pixel coordinates relate to physical coordinates; simple cases use a reference pixel, a reference value, and a scale, while more complicated cases require additional transformations.

FITS is independent of the language used to read it. The same image can be processed in C, Fortran, or Python without changing the file. What changes is the way the program represents the array in memory and addresses individual pixels. FITS stores image pixels with the first axis varying fastest: adjacent values along `NAXIS1` are adjacent in the uncompressed image data stream.

Consider an image with `NAXIS1 = 2048` and `NAXIS2 = 1024`, where the first axis is x and the second is y. Its natural representations are:

| Language | Array representation | Pixel at FITS coordinates (x, y) |
|---|---|---|
| C | `float image[1024][2048]` | `image[y - 1][x - 1]` |
| Fortran | `real :: image(2048, 1024)` | `image(x, y)` |
| Python / NumPy | An array with shape `(1024, 2048)` | `image[y - 1, x - 1]` |

These examples assume floating-point output and, for Fortran, the default lower bound of one. They describe the same pixel sequence, not three differently oriented images. C arrays are row-major, with the last subscript varying fastest. Fortran arrays are column-major, with the first subscript varying fastest, matching FITS axis order directly. Astropy presents conventional FITS images with the axis lengths reversed in the NumPy shape, so the first FITS axis is the last NumPy axis. A three-dimensional FITS image with axis lengths `(nx, ny, nwavelength)` correspondingly appears in Astropy with shape `(nwavelength, ny, nx)`.

C programs often allocate one flat buffer instead of a multidimensional array. For zero-based indices `ix` and `iy`, the offset is `iy * nx + ix`. A buffer allocated as `float *` is not a `float **`: a pointer-to-pointer normally represents a separate arrangement of row pointers, not the contiguous pixel buffer expected by a FITS image-reading routine.

Index origins are a separate issue from storage order. FITS pixel coordinates and CFITSIO pixel-coordinate arguments are one-based, even in a C program. C and NumPy array indices are zero-based; Fortran arrays default to one-based indexing but can be declared with other lower bounds. Similarly, CFITSIO's absolute HDU numbering starts at one, while Astropy's HDU list starts at zero. Coordinate libraries help manage these differences, but the caller still needs to know which convention each interface expects.

The stored numeric type is also distinct from the application's array type. For image arrays, `BITPIX = 16` specifies signed 16-bit integers, `BITPIX = -32` specifies 32-bit floating-point values, and `BITPIX = -64` specifies 64-bit floating-point values. These are file-format definitions, not promises about the size of a C `int` or a Fortran default `real`. CFITSIO lets the caller request a supported output type and performs conversion; Astropy chooses a corresponding NumPy representation, with possible changes when scaling is applied.

FITS image values can carry a linear scaling, with physical value equal to `BZERO + BSCALE * stored_value`; the defaults are zero and one respectively. Readers normally apply this scaling unless configured otherwise. FITS also defines a standard byte order for image data, independent of the host computer. Use a FITS library to handle byte order, scaling, and undefined pixels rather than treating the file as a dump of native C or Fortran memory.

FITS also supports ASCII and binary tables, commonly used for catalogs, observing logs, or auxiliary measurements. A single observation may span several files, and one file may contain several distinct products. Inspect the HDU list before deciding which extension to read.

### ASDF

The Advanced Scientific Data Format (ASDF) is designed to store structured scientific data. Its metadata form a tree that can contain mappings, lists, arrays, and descriptions of scientific objects. A typical ASDF file combines a readable YAML metadata section with binary array storage. Schemas and extension definitions allow software to validate structures and reconstruct supported object types.

ASDF is particularly useful when metadata are more complicated than a collection of header keywords. A coordinate transformation, for example, may be represented as a sequence of mathematical models rather than reduced to a simple linear scale. The Generalized World Coordinate System (GWCS) package uses this model-based approach, and its transformations can be serialized using ASDF extensions.

In DKIST level-1 data distributions, an ASDF metadata file can describe a dataset whose image arrays remain in separate FITS files. The ASDF file and FITS files therefore serve complementary roles rather than necessarily being alternative copies of the same data. Keep the associated files together and preserve the expected directory layout when using the dataset-loading tools.

The Python `asdf` package provides general access to ASDF files. Reconstructing specialized objects may also require the extensions supplied by the relevant scientific packages. For instrument products, the observatory's supported reader is usually a better starting point than navigating the metadata tree by hand.

## Software Tools

The examples in this book use Python because its numerical, plotting, and astronomy libraries make it straightforward to inspect data interactively. Lower-level libraries remain important, particularly for existing C and Fortran applications or software that needs direct control over file access. Whichever language is used, the first task is the same: inspect the file structure and metadata before loading or interpreting the full observation.

### CFITSIO C Library

CFITSIO is a widely used library for reading and writing FITS files from C, with Fortran interfaces also available. It provides routines for opening files, selecting HDUs, reading and updating header keywords, and accessing image arrays and table columns. It also handles features such as supported FITS compression and conversion between numeric storage types.

A typical CFITSIO program opens a file, moves to the required HDU, checks its dimensions and data type, reads the desired pixels or table rows, and closes the file. Reading a subset rather than the entire array is especially useful for large solar observations. CFITSIO routines commonly share an integer status argument: a nonzero status records an error, and subsequent calls generally return without doing further work until that status is handled.

In C, the open file is represented by a `fitsfile *` handle. Routines such as `fits_open_file`, `fits_movabs_hdu`, `fits_get_img_size`, `fits_read_pix`, and `fits_close_file` cover the basic image-reading workflow. The caller allocates an output buffer large enough for the requested pixels and specifies its numeric type, for example `TFLOAT` for a buffer of C `float` values. The image dimensions should be read from the file before allocating that buffer, rather than assumed from the instrument name.

CFITSIO handles the mechanics of FITS access; it does not supply the scientific interpretation of an instrument's products. Calibration conventions, axis meanings, and the relationship between files still come from the data documentation. Existing C pipelines can use CFITSIO directly, while Python users can usually begin with higher-level interfaces.

### FITS in Fortran

CFITSIO also provides Fortran-callable routines using the established FITSIO interface. The workflow is the same as in C: open the file, select an HDU, inspect its header, allocate an appropriate array, read the data, and close the file. The interface uses an integer unit number to identify an open file rather than exposing the C `fitsfile *` handle.

Common routines include `ftgiou` to obtain a unit number, `ftopen` to open an existing file, `ftmahd` to move to an absolute HDU number, `ftclos` to close the file, and `ftfiou` to release the unit number. Image-reading routines are selected for the required output type; for example, `ftgpve` reads image elements into a single-precision real buffer. As in the C interface, a shared status argument carries errors between calls. Applications should follow the library's documented cleanup pattern so that an earlier error does not prevent an open file from being closed.

Fortran's array layout makes the relationship to FITS dimensions straightforward. After reading `NAXIS1` and `NAXIS2` as `nx` and `ny`, a program can allocate an image as `image(nx, ny)`. The first subscript follows the first FITS axis, so a column at fixed x is `image(x, :)`, while a row at fixed y is `image(:, y)`. In C or an Astropy NumPy array, the corresponding row is selected by fixing the first index instead.

When moving data between languages, preserve the distinction between axis labels and memory layout. Reversing the order in which dimensions are written in a declaration is not the same operation as transposing the science image. Verify the mapping with a known pixel location and its coordinate metadata, especially for cubes with wavelength, polarization, or time axes.

### FITS in Python

Astropy's `astropy.io.fits` module is the main FITS interface used in this book. It exposes a file as an HDU list, headers as keyword-accessible objects, and image data as NumPy arrays. The following example lists a file's contents and inspects one selected HDU:

```python
from astropy.io import fits

filename = "observation.fits"
hdu_index = 0

with fits.open(filename) as hdul:
    hdul.info()
    hdu = hdul[hdu_index]
    print(hdu.header)
    if hdu.data is not None:
        print(hdu.data.shape, hdu.data.dtype)
```

Replace the filename with a local data file and choose `hdu_index` after inspecting the HDU list. Index zero selects the primary HDU, which does not always contain an array. Using a `with` block ensures that the HDU list is closed when inspection finishes.

For image arrays, NumPy supplies slicing and numerical operations, while Matplotlib provides plotting. Astropy also supplies units, time handling, and WCS tools. SunPy adds solar-specific coordinates and data containers; its `Map` interface is useful for supported two-dimensional solar images, but it is not a universal reader for arbitrary spectral or polarimetric cubes.

Large datasets need some care. Astropy can use memory mapping for suitable local FITS images, allowing access without immediately copying the entire array into memory. Scaling, compression, and later array operations can still allocate substantial memory. Instrument packages may instead expose Dask-backed arrays that defer reading and computation until a result is requested. In either case, select a manageable region, time range, or wavelength interval before making a full copy or plot.

The DKIST examples also use the `dkist` package, which connects dataset metadata, coordinate information, and the associated FITS arrays. Other instruments may be adequately served by Astropy alone or may need their own readers. The instrument chapters explain which approach is appropriate and which assumptions must be checked before interpreting the data.
