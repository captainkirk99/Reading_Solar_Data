# Reading_Solar_Data
Reading data from the Sun

This is a book about how to read data files relating to the Sun.

## The NSF Daniel K. Inouye Solar Telescope (DKIST) on Haleakalā, Maui

## Goode Solar Telescope (GST) (Big Bear Solar Observatory, California)

## GREGOR (Teide Observatory, Tenerife, Spain)

## Sunspot Solar Observatory (Lincoln National Forest, New Mexico)

## Building the book

Assemble `book.md` and convert it to `book.odt` and `book.pdf`:

```bash
/usr/bin/python3 assemble.py
```

Use the system Python (`/usr/bin/python3`), not pyenv or conda; the
LibreOffice UNO bridge (`python3-uno`) is only installed for the system
interpreter, and it is required for the table of contents, page numbering,
and PDF export.

Useful flags: `--quick` (front matter + DKIST chapter only),
`--no-pdf` (stop at `book.odt`), `--skip-toc`, `--no-spellcheck`.
