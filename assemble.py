#!/usr/bin/env python3
"""Assemble the book from an explicitly ordered list of Markdown files."""

import argparse
import html
import re
import shutil
import socket
import struct
import subprocess
import time
import math
import zipfile
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUTPUT_FILE = ROOT / "book.md"
VERSION_FILE = ROOT / "VERSION"

# Markdown image reference: ![alt text](url "optional title")
_IMAGE_RE = re.compile(r"!\[(?P<alt>[^\]]*)\]\((?P<url>[^\s\)]*)(?P<rest>\s+(?:\"[^\"]*\"|'[^']*'))?\)")

# Default printed width for images that do not specify one.
DEFAULT_IMAGE_WIDTH = "6.5in"

# Tallest an image may print. Portrait images that would exceed this at the
# default width are given a height instead, so the caption fits on the same
# page. The 8.5 x 11 in page has a 9 in text block; this leaves room for
# pandoc's alt-text caption and the italic caption paragraph below it.
MAX_IMAGE_HEIGHT_IN = 6.5

# Change this list to control the complete order of sections in book.md.
#
# Each entry is a chapter. A plain string is a stand-alone chapter. A tuple of
# (chapter_file, [section_files]) is a mission chapter followed by its
# instrument and data articles, whose headings are demoted one level so they
# appear as sections within the mission chapter.
CHAPTERS: list[str | tuple[str, list[str]]] = [
    "book/title.md",
    "book/copyright.md",
    "book/dedication.md",
    "book/foreword.md",
    "book/toc.md",
    "Intro/intro.md",
    ("DKIST/instruments.md", [
        "DKIST/VBI/VBI_data.md",
        "DKIST/ViSP/ViSP_data.md",
        "DKIST/VTF/VTF_data.md",
        "DKIST/DL-NIRSP/DL-NIRSP_data.md",
        "DKIST/Cryo-NIRSP/Cryo-NIRSP_data.md",
    ]),
    ("Goode_Solar_Telescope/instruments.md", [
        "Goode_Solar_Telescope/VIS/VIS_data.md",
        "Goode_Solar_Telescope/BFI/BFI_data.md",
        "Goode_Solar_Telescope/NIRIS/NIRIS_data.md",
        "Goode_Solar_Telescope/FISS/FISS_data.md",
        "Goode_Solar_Telescope/Halpha/Halpha_data.md",
    ]),
    ("GREGOR/instruments.md", [
        "GREGOR/GFPI/GFPI_data.md",
        "GREGOR/GRIS/GRIS_data.md",
        "GREGOR/HiFI/HiFI_data.md",
        "GREGOR/BBI/BBI_data.md",
    ]),
    ("Sunspot_Solar_Observatory/instruments.md", [
        "Sunspot_Solar_Observatory/FIRS/FIRS_data.md",
        "Sunspot_Solar_Observatory/IBIS/IBIS_data.md",
        "Sunspot_Solar_Observatory/ROSA/ROSA_data.md",
        "Sunspot_Solar_Observatory/HARDcam/HARDcam_data.md",
        "Sunspot_Solar_Observatory/Synoptic/Synoptic_data.md",
    ]),
]


def _flatten_chapters(
    chapters: list[str | tuple[str, list[str]]],
) -> list[tuple[str, bool]]:
    """Return (path, is_section) pairs in book order."""
    result: list[tuple[str, bool]] = []
    for entry in chapters:
        if isinstance(entry, str):
            result.append((entry, False))
        else:
            chapter, sections = entry
            result.append((chapter, False))
            result.extend((section, True) for section in sections)
    return result


# Flat, ordered list of every Markdown file in the book.
MARKDOWN_FILES = [path for path, _ in _flatten_chapters(CHAPTERS)]

# Manuscript source directories checked by the built-in spellcheck step.
SPELLCHECK_DIRS = [
    "book",
    "Intro",
    "DKIST",
    "GREGOR",
    "Goode_Solar_Telescope",
    "Sunspot_Solar_Observatory",
]


def _is_relative_path(url: str) -> bool:
    """Return True for a relative local path, not a URL or absolute path."""
    if not url:
        return False
    if url.startswith(("http://", "https://", "ftp://", "file://", "/", "#")):
        return False
    if ":" in url.split("?")[0].split("#")[0]:
        # Windows-style absolute paths or mailto: / data: URLs.
        return False
    return True


def _rewrite_image_paths(text: str, source_dir: Path) -> str:
    """Rewrite local image references so they are relative to the project root."""

    def repl(match: re.Match[str]) -> str:
        url = match.group("url")
        rest = match.group("rest") or ""
        alt = match.group("alt")
        if _is_relative_path(url):
            if not (source_dir / url).is_file():
                raise FileNotFoundError(
                    f"Image referenced in {source_dir.relative_to(ROOT)} does not exist: {url}"
                )
            resolved = (source_dir / url).relative_to(ROOT).as_posix()
            return f"![{alt}]({resolved}{rest})"
        return match.group(0)

    return _IMAGE_RE.sub(repl, text)


def _png_icc_profile_description(png_path: Path) -> str | None:
    """Return the description of a PNG's embedded ICC profile, or None if it has none."""
    data = png_path.read_bytes()
    if not data.startswith(b"\x89PNG\r\n\x1a\n"):
        return None
    pos = 8
    while pos + 8 <= len(data):
        (length,) = struct.unpack(">I", data[pos : pos + 4])
        chunk_type = data[pos + 4 : pos + 8]
        body = data[pos + 8 : pos + 8 + length]
        if chunk_type == b"IDAT":
            return None
        if chunk_type == b"iCCP":
            name, _, rest = body.partition(b"\x00")
            description = name.decode("latin-1", "replace") or "unnamed"
            try:
                icc = zlib.decompress(rest[1:])
                (tag_count,) = struct.unpack(">I", icc[128:132])
                for i in range(tag_count):
                    sig, offset, size = struct.unpack(
                        ">4sII", icc[132 + 12 * i : 144 + 12 * i]
                    )
                    if sig == b"desc":
                        tag = icc[offset : offset + size]
                        if tag[:4] == b"desc":
                            (n,) = struct.unpack(">I", tag[8:12])
                            description = tag[12 : 12 + n].rstrip(b"\x00").decode(
                                "latin-1", "replace"
                            )
                        elif tag[:4] == b"mluc":
                            (n, off) = struct.unpack(">II", tag[20:28])
                            description = tag[off : off + n].decode("utf-16-be", "replace")
                        break
            except (zlib.error, struct.error):
                pass
            return description
        pos += 12 + length
    return None


def _warn_about_icc_profiles(md_path: Path) -> None:
    """Name the PNGs whose embedded ICC profiles make libpng warn during conversion.

    LibreOffice prints 'libpng warning: iCCP: known incorrect sRGB profile'
    without saying which image caused it. Strip the profile to silence it,
    e.g. `mogrify -strip FILE.png`.
    """
    seen: set[str] = set()
    for match in _IMAGE_RE.finditer(md_path.read_text(encoding="utf-8")):
        url = match.group("url")
        if url in seen or not url.lower().endswith(".png"):
            continue
        seen.add(url)
        description = _png_icc_profile_description(ROOT / url)
        if description is None:
            continue
        if description.lower().startswith("srgb"):
            print(
                f"WARNING: {url} embeds an sRGB ICC profile ({description}); "
                "this is what libpng reports as 'known incorrect sRGB profile'. "
                f"Safe to remove with: mogrify -strip {url}"
            )
        else:
            print(
                f"WARNING: {url} embeds a non-sRGB ICC profile ({description}); "
                "convert it to sRGB before stripping to keep colours correct"
            )


def _run_spellcheck() -> None:
    """Run codespell over the manuscript Markdown directories.

    If codespell is not installed, the check is skipped with a warning.
    If codespell reports misspellings, the build stops so they can be fixed.
    """
    if not shutil.which("codespell"):
        print("codespell not found in PATH; skipping spellcheck")
        return

    cmd = ["codespell"]
    ignore_file = ROOT / ".codespell-ignore.txt"
    if ignore_file.is_file():
        cmd += ["--ignore-words", str(ignore_file)]
    subprocess.run([*cmd, *SPELLCHECK_DIRS], cwd=ROOT, check=True)


def _image_dimensions(path: Path) -> tuple[int, int] | None:
    """Return (width, height) in pixels for a PNG or JPEG, or None if unknown."""
    if not path.is_file():
        return None
    data = path.read_bytes()
    if data.startswith(b"\x89PNG\r\n\x1a\n") and data[12:16] == b"IHDR":
        width, height = struct.unpack(">II", data[16:24])
        return width, height
    if data.startswith(b"\xff\xd8"):
        pos = 2
        while pos + 9 <= len(data) and data[pos] == 0xFF:
            marker = data[pos + 1]
            (length,) = struct.unpack(">H", data[pos + 2 : pos + 4])
            if marker in (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7, 0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF):
                height, width = struct.unpack(">HH", data[pos + 5 : pos + 9])
                return width, height
            pos += 2 + length
    return None


def _default_image_size(url: str) -> str:
    """Return the size attribute for an image that does not specify one.

    Landscape and mildly portrait images get the default width. Tall portrait
    images are limited by height instead so they do not fill the page and
    push their caption onto the next one.
    """
    dims = _image_dimensions(ROOT / url) if _is_relative_path(url) else None
    if dims:
        width_px, height_px = dims
        default_width_in = float(DEFAULT_IMAGE_WIDTH.rstrip("in"))
        if width_px and default_width_in * height_px / width_px > MAX_IMAGE_HEIGHT_IN:
            return f"{{height={MAX_IMAGE_HEIGHT_IN}in}}"
    return f"{{width={DEFAULT_IMAGE_WIDTH}}}"


def _add_image_size_attributes(text: str) -> str:
    """Append a default size attribute to image references that lack one.

    Must run after `_rewrite_image_paths` so image URLs are root-relative.
    """
    result: list[str] = []
    last_end = 0
    for match in _IMAGE_RE.finditer(text):
        start, end = match.span()
        result.append(text[last_end:end])
        following = text[end:].lstrip()
        if not following.startswith("{"):
            result.append(_default_image_size(match.group("url")))
        last_end = end
    result.append(text[last_end:])
    return "".join(result)


_TABLE_SEPARATOR_RE = re.compile(r"^\s*\|?\s*:?-+:?\s*(\|\s*:?-+:?\s*)+\|?\s*$")

# Auto-sized table columns. Columns whose longest cell is at most
# SHORT_TABLE_COLUMN_CHARS characters are given their full content width so
# they never wrap; the remaining width, out of TABLE_LINE_CHARS (roughly the
# characters that fit across the 6.5 in text block), is shared among the
# other columns in proportion to their longest cell, capped so one very long
# cell does not squeeze the rest.
SHORT_TABLE_COLUMN_CHARS = 25
MAX_TABLE_COLUMN_DASHES = 60
MIN_TABLE_COLUMN_DASHES = 6
TABLE_LINE_CHARS = 90
# Header cells are bold sans-serif, wider than the body font the character
# counts above assume; a column is never narrower than its header times this.
HEADER_WIDTH_FACTOR = 1.3

_MD_LINK_RE = re.compile(r"\[([^\]]*)\]\([^)]*\)")


def _visible_length(cell: str) -> int:
    """Length of a table cell as printed: link URLs and emphasis marks removed."""
    return len(_MD_LINK_RE.sub(r"\1", cell).replace("**", "").replace("`", ""))


def _split_table_row(line: str) -> list[str]:
    """Split a pipe-table row into cell strings, dropping the outer pipes."""
    stripped = line.strip()
    if stripped.startswith("|"):
        stripped = stripped[1:]
    if stripped.endswith("|"):
        stripped = stripped[:-1]
    return [cell.strip() for cell in stripped.split("|")]


def _header_floor(header: str) -> int:
    """Minimum dashes so a bold header cell stays on one line."""
    return math.ceil(_visible_length(header) * HEADER_WIDTH_FACTOR) + 2


def _column_dashes(widths: list[int], headers: list[str]) -> list[int]:
    """Turn per-column longest-cell lengths into separator dash counts.

    Every column gets at least enough width for its header; long-text
    columns share whatever is left in proportion to their content.
    """
    widths = [min(w, MAX_TABLE_COLUMN_DASHES) for w in widths]
    floors = [_header_floor(h) for h in headers]
    short = {k for k, w in enumerate(widths) if w <= SHORT_TABLE_COLUMN_CHARS}
    if short and len(short) < len(widths):
        fixed = sum(max(widths[k] + 2, floors[k]) for k in short)
        flexible = sum(w for k, w in enumerate(widths) if k not in short)
        remaining = TABLE_LINE_CHARS - fixed
        if remaining >= MIN_TABLE_COLUMN_DASHES * (len(widths) - len(short)):
            dashes = [
                max(widths[k] + 2, floors[k])
                if k in short
                else round(remaining * w / flexible)
                for k, w in enumerate(widths)
            ]
            # Lift any long-text column below its header floor, taking the
            # difference from the widest long-text column.
            for k in range(len(dashes)):
                if k not in short and dashes[k] < floors[k]:
                    widest = max(
                        (j for j in range(len(dashes)) if j not in short and j != k),
                        key=lambda j: dashes[j],
                        default=None,
                    )
                    if widest is not None:
                        dashes[widest] -= floors[k] - dashes[k]
                    dashes[k] = floors[k]
            return dashes
    return [max(w, MIN_TABLE_COLUMN_DASHES, f) for w, f in zip(widths, floors)]


def _autosize_pipe_tables(text: str) -> str:
    """Size pipe-table columns by their content.

    When a pipe table has a row longer than pandoc's column width, pandoc sets
    the relative column widths from the number of dashes in the separator
    line. The manuscript writes separators as `|---|---|---|`, which gives
    every column the same width no matter what it holds. For separators whose
    dash groups are all the same length, rewrite them so each column's dashes
    follow its content (see `_column_dashes`). Separators with unequal dash
    groups are taken as deliberate and left alone. Fenced code blocks are
    skipped.
    """
    lines = text.split("\n")
    in_fence = False
    for i, line in enumerate(lines):
        if re.match(r"^\s*(```|~~~)", line):
            in_fence = not in_fence
            continue
        if in_fence or i == 0 or not _TABLE_SEPARATOR_RE.match(line):
            continue
        if "|" not in lines[i - 1]:
            continue
        groups = _split_table_row(line)
        dash_counts = [len(group.strip(":")) for group in groups]
        if len(set(dash_counts)) != 1:
            continue
        n_cols = len(groups)
        headers = (_split_table_row(lines[i - 1]) + [""] * n_cols)[:n_cols]
        widths = [0] * n_cols
        j = i - 1
        while j < len(lines) and "|" in lines[j] and lines[j].strip():
            if j != i:
                for k, cell in enumerate(_split_table_row(lines[j])[:n_cols]):
                    widths[k] = max(widths[k], _visible_length(cell))
            j += 1
        if not any(widths):
            continue
        new_groups = []
        for group, dashes in zip(groups, _column_dashes(widths, headers)):
            dashes = "-" * dashes
            left = ":" if group.startswith(":") else ""
            right = ":" if group.endswith(":") else ""
            new_groups.append(f"{left}{dashes}{right}")
        lines[i] = "|" + "|".join(new_groups) + "|"
    return "\n".join(lines)


def _preserve_blank_lines(text: str) -> str:
    """Preserve runs of blank lines by turning them into non-breaking-space paragraphs."""
    return re.sub(
        r"\n{3,}",
        lambda match: "\n\n" + "&nbsp;\n\n" * (len(match.group()) - 2),
        text,
    )


def _title_to_raw_odf(text: str) -> str:
    """Convert title.md into raw ODF paragraphs so title/subtitle are not headings."""
    lines = text.splitlines()
    body: list[str] = ["```{=opendocument}"]
    paragraph_count = 0
    for line in lines:
        stripped = re.sub(r"^#+\s*", "", line).strip()
        if stripped == "":
            body.append('<text:p text:style-name="Text_20_body"/>')
        elif paragraph_count == 0:
            body.append(
                '<text:p text:style-name="Title">'
                f"{html.escape(stripped)}</text:p>"
            )
            paragraph_count += 1
        elif paragraph_count == 1:
            body.append(
                '<text:p text:style-name="Subtitle">'
                f"{html.escape(stripped)}</text:p>"
            )
            paragraph_count += 1
        else:
            body.append(
                '<text:p text:style-name="First_20_paragraph">'
                f"{html.escape(stripped)}</text:p>"
            )
            paragraph_count += 1
    body.append("```")
    return "\n".join(body)


def _prefix_chapter_numbers(text: str, start: int) -> tuple[str, int]:
    """Prefix the first top-level heading in a file with 'Chapter N:'.

    Lines inside fenced code blocks are ignored so Python comments are not
    mistaken for headings.
    """
    lines = text.split("\n")
    in_fence = False
    for i, line in enumerate(lines):
        if re.match(r"^\s*(```|~~~)", line):
            in_fence = not in_fence
            continue
        match = None if in_fence else re.match(r"^#\s+(.+?)\s*$", line)
        if match:
            n = start + 1
            lines[i] = f"# Chapter {n}: {match.group(1)}"
            return "\n".join(lines), n
    return text, start


_REFERENCE_HEADINGS = {"references", "further reading"}


def _strip_reference_sections(text: str) -> str:
    """Remove References / Further Reading sections and their contents.

    A section runs from its heading to the next heading of the same or a
    higher level, or to the end of the file. Fenced code blocks are ignored.
    """
    lines = text.splitlines()
    result: list[str] = []
    in_fence = False
    skip_level = 0
    for line in lines:
        if re.match(r"^\s*(```|~~~)", line):
            in_fence = not in_fence
            if not skip_level:
                result.append(line)
            continue
        heading = None if in_fence else re.match(r"^(#{1,6})\s+(.+?)\s*#*\s*$", line)
        if heading:
            level = len(heading.group(1))
            if skip_level and level <= skip_level:
                skip_level = 0
            if heading.group(2).strip().lower() in _REFERENCE_HEADINGS:
                skip_level = level
        if not skip_level:
            result.append(line)
    return "\n".join(result).rstrip()


def _demote_headings(text: str) -> str:
    """Push every ATX heading down one level, leaving fenced code blocks alone."""
    lines = text.splitlines()
    in_fence = False
    for i, line in enumerate(lines):
        if re.match(r"^\s*(```|~~~)", line):
            in_fence = not in_fence
            continue
        if not in_fence and re.match(r"^#{1,5}\s", line):
            lines[i] = "#" + line
    return "\n".join(lines)


def _quick_file_list(
    files: list[tuple[str, bool]],
) -> list[tuple[str, bool]]:
    """Return front matter, intro, and the first mission chapter only."""
    result: list[tuple[str, bool]] = []
    seen_mission = False
    for path, is_section in files:
        if path.startswith(("book/", "Intro/")):
            result.append((path, is_section))
            continue
        if not is_section:
            if seen_mission:
                break
            seen_mission = True
        result.append((path, is_section))
    return result


def assemble(
    insert_toc: bool = True,
    convert_pdf: bool = True,
    quick: bool = False,
    spellcheck: bool = True,
) -> None:
    """Write the explicitly ordered Markdown files to book.md."""
    if spellcheck:
        _run_spellcheck()

    files = _flatten_chapters(CHAPTERS)
    if quick:
        files = _quick_file_list(files)

    with OUTPUT_FILE.open("w", encoding="utf-8") as book:
        chapter_num = 0
        for index, (relative_path, is_section) in enumerate(files):
            markdown_file = ROOT / relative_path
            if not markdown_file.is_file():
                raise FileNotFoundError(
                    f"Configured Markdown file does not exist: {markdown_file}"
                )

            if index:
                book.write("\n\n")
            text = markdown_file.read_text(encoding="utf-8").rstrip()
            if relative_path == "book/copyright.md" and VERSION_FILE.is_file():
                version = VERSION_FILE.read_text(encoding="utf-8").strip()
                text = re.sub(r"^Edition .*$", f"Edition {version}", text, flags=re.MULTILINE)
            if relative_path == "book/title.md":
                text = _title_to_raw_odf(text)
            elif relative_path in ("book/dedication.md", "book/foreword.md"):
                heading = (
                    "Dedication" if relative_path == "book/dedication.md" else "Foreword"
                )
                text = re.sub(
                    rf"^#\s*({heading}.*)$",
                    '```{=opendocument}\n'
                    f'<text:p text:style-name="Heading">\\1</text:p>\n'
                    '```',
                    text,
                    flags=re.MULTILINE,
                )
            if not relative_path.startswith("book/"):
                text = _strip_reference_sections(text)
            if is_section:
                text = _demote_headings(text)
            elif not relative_path.startswith("book/"):
                text, chapter_num = _prefix_chapter_numbers(text, chapter_num)
            if relative_path.startswith("book/"):
                text = _preserve_blank_lines(text)
            text = _autosize_pipe_tables(text)
            text = _rewrite_image_paths(text, markdown_file.parent)
            text = _add_image_size_attributes(text)
            book.write(text)
            book.write("\n")

    _convert_to_odt(OUTPUT_FILE, insert_toc=insert_toc, convert_pdf=convert_pdf)


def _start_libreoffice_listener(port: int = 2002) -> subprocess.Popen:
    """Start a headless LibreOffice listener on the given port."""
    # Make sure no stale listener owns the port.
    subprocess.run(
        ["pkill", "-9", "soffice.bin"],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    time.sleep(1)

    cmd = [
        "libreoffice",
        "--headless",
        "--nologo",
        "--norestore",
        "--nolockcheck",
        "--nodefault",
        "--nofirststartwizard",
        f"--accept=socket,host=localhost,port={port};urp;StarOffice.ServiceManager",
    ]
    proc = subprocess.Popen(cmd, stdout=subprocess.DEVNULL, stderr=None)

    deadline = time.time() + 30
    while time.time() < deadline:
        try:
            with socket.create_connection(("localhost", port), timeout=1):
                return proc
        except OSError:
            time.sleep(0.5)

    proc.terminate()
    raise RuntimeError("LibreOffice listener did not start")


def _create_heading1_no_toc_style(doc) -> str:
    """Create a paragraph style that looks like Heading 1 but is not in the TOC."""
    para_styles = doc.StyleFamilies.getByName("ParagraphStyles")
    if para_styles.hasByName("Heading1NoToc"):
        return "Heading1NoToc"
    src = para_styles.getByName("Heading 1")
    dst = doc.createInstance("com.sun.star.style.ParagraphStyle")
    for name in (
        "CharHeight",
        "CharWeight",
        "CharPosture",
        "CharFontName",
        "CharFontFamily",
        "ParaTopMargin",
        "ParaBottomMargin",
        "ParaLeftMargin",
        "ParaFirstLineIndent",
        "ParaLineSpacing",
        "ParaAdjust",
    ):
        try:
            dst.setPropertyValue(name, src.getPropertyValue(name))
        except Exception:
            pass
    para_styles.insertByName("Heading1NoToc", dst)
    return "Heading1NoToc"


def _apply_front_matter_heading_styles(doc) -> None:
    """Make dedication/foreword headings match Heading 1 without being in the TOC."""
    style_name = _create_heading1_no_toc_style(doc)
    targets = {"Dedication", "Foreword"}
    enum = doc.getText().createEnumeration()
    while enum.hasMoreElements():
        para = enum.nextElement()
        if not para.supportsService("com.sun.star.text.Paragraph"):
            continue
        if para.getString().strip() in targets:
            para.setPropertyValue("ParaStyleName", style_name)


def _enlarge_title_page_author(doc) -> None:
    """Set the author line on the title page in a larger sans-serif face.

    ``_title_to_raw_odf`` emits the author as a plain First paragraph after
    the Subtitle paragraph, so it renders at body size. Give it the
    Subtitle's font at a size between the subtitle (18pt) and the body.
    """
    subtitle = doc.StyleFamilies.getByName("ParagraphStyles").getByName("Subtitle")
    enum = doc.getText().createEnumeration()
    seen_subtitle = False
    while enum.hasMoreElements():
        para = enum.nextElement()
        if not para.supportsService("com.sun.star.text.Paragraph"):
            continue
        style = para.getPropertyValue("ParaStyleName")
        if style == "Subtitle":
            seen_subtitle = True
        elif seen_subtitle and para.getString().strip():
            para.setPropertyValue("CharHeight", 16.0)
            para.setPropertyValue("CharFontName", subtitle.getPropertyValue("CharFontName"))
            return


def _ensure_page_styles(doc) -> None:
    """Ensure Standard has no footer and Body has a page-number footer."""
    import uno

    page_styles = doc.StyleFamilies.getByName("PageStyles")
    standard = page_styles.getByName("Standard")
    if standard.getPropertyValue("FooterIsOn"):
        standard.setPropertyValue("FooterIsOn", False)

    if page_styles.hasByName("Body"):
        return
    body = doc.createInstance("com.sun.star.style.PageStyle")
    page_styles.insertByName("Body", body)
    body.setPropertyValue("FooterIsOn", True)
    footer_text = body.getPropertyValue("FooterText").getText()
    cursor = footer_text.createTextCursorByRange(footer_text.getStart())
    page_field = doc.createInstance("com.sun.star.text.TextField.PageNumber")
    page_field.NumberingType = uno.getConstantByName(
        "com.sun.star.style.NumberingType.ARABIC"
    )
    footer_text.insertTextContent(cursor, page_field, False)


def _start_chapters_on_new_page(doc) -> None:
    """Give every Heading 1 a page break before it.

    Chapter headings are the only paragraphs styled Heading 1; front matter
    headings use raw ODF paragraphs or Heading1NoToc. The first chapter
    heading instead switches to the Body page style and restarts page
    numbering at 1, which is itself a page break.
    """
    from com.sun.star.style.BreakType import PAGE_BEFORE

    para_styles = doc.StyleFamilies.getByName("ParagraphStyles")
    para_styles.getByName("Heading 1").setPropertyValue("BreakType", PAGE_BEFORE)

    enum = doc.getText().createEnumeration()
    while enum.hasMoreElements():
        para = enum.nextElement()
        if not para.supportsService("com.sun.star.text.Paragraph"):
            continue
        if para.getPropertyValue("ParaStyleName") == "Heading 1":
            para.setPropertyValue("PageDescName", "Body")
            para.setPropertyValue("PageNumberOffset", 1)
            return


def _center_and_keep_figures(doc) -> None:
    """Center each figure and keep it on the same page as its captions.

    Pandoc emits an image as a FigureWithCaption paragraph, with the picture
    anchored as a character, followed by a FigureCaption paragraph holding
    the alt text; the manuscript's italic caption paragraph comes after that.
    Centering the FigureWithCaption paragraph centers the picture; captions
    stay left-aligned. Setting keep-with-next on the first two paragraphs
    makes LibreOffice move all three together at a page break. The italic
    caption is an ordinary body paragraph, so it is marked do-not-split;
    otherwise LibreOffice may leave its last line on the next page.
    """
    CENTER = 3  # com.sun.star.style.ParagraphAdjust.CENTER
    enum = doc.getText().createEnumeration()
    after_figure = False
    while enum.hasMoreElements():
        para = enum.nextElement()
        if not para.supportsService("com.sun.star.text.Paragraph"):
            continue
        style = para.getPropertyValue("ParaStyleName")
        if style in ("FigureWithCaption", "FigureCaption"):
            para.setPropertyValue("ParaKeepTogether", True)
            after_figure = True
        elif after_figure:
            para.setPropertyValue("ParaSplit", False)
            after_figure = False
        if style == "FigureWithCaption":
            para.setPropertyValue("ParaAdjust", CENTER)


def _graphics_in_paragraph(para) -> list:
    """Return the graphic objects anchored as characters inside a paragraph."""
    graphics = []
    portions = para.createEnumeration()
    while portions.hasMoreElements():
        portion = portions.nextElement()
        if portion.getPropertyValue("TextPortionType") != "Frame":
            continue
        contents = portion.createContentEnumeration("com.sun.star.text.TextContent")
        while contents.hasMoreElements():
            content = contents.nextElement()
            if content.supportsService("com.sun.star.text.TextGraphicObject"):
                graphics.append(content)
    return graphics


def _move_alt_text_to_images(doc, text) -> None:
    """Attach each figure's alt text to the image and remove the visible copy.

    Pandoc prints the Markdown alt text as a FigureCaption paragraph under the
    picture, duplicating the manuscript's own caption. Store it as the
    image's Description, which the tagged-PDF export writes as the image's
    alternative text, and delete the paragraph. (LibreOffice joins Title and
    Description into the PDF alt text, so only Description is set.)
    """
    enum = text.createEnumeration()
    figure_para = None
    to_remove: list = []
    while enum.hasMoreElements():
        para = enum.nextElement()
        if not para.supportsService("com.sun.star.text.Paragraph"):
            figure_para = None
            continue
        style = para.getPropertyValue("ParaStyleName")
        if style == "FigureWithCaption":
            figure_para = para
            continue
        if style == "FigureCaption" and figure_para is not None:
            alt = para.getString().strip()
            for graphic in _graphics_in_paragraph(figure_para):
                graphic.setPropertyValue("Description", alt)
            to_remove.append(para)
        figure_para = None
    for para in to_remove:
        text.removeTextContent(para)


def _paragraphs_in(text):
    """Yield every paragraph in a text, descending into table cells."""
    enum = text.createEnumeration()
    while enum.hasMoreElements():
        element = enum.nextElement()
        if element.supportsService("com.sun.star.text.Paragraph"):
            yield element
        elif element.supportsService("com.sun.star.text.TextTable"):
            for name in element.getCellNames():
                yield from _paragraphs_in(element.getCellByName(name))


def _strip_external_hyperlinks(doc) -> int:
    """Turn external hyperlinks into plain text, for the printed edition.

    Called after the ODT has been stored and before the PDF export, so the
    ODT (and any eBook built from it) keeps its links while the print PDF
    has neither hotspots nor blue underlined link text. Internal links
    (table of contents) are left alone.
    """
    count = 0
    for para in _paragraphs_in(doc.getText()):
        portions = para.createEnumeration()
        while portions.hasMoreElements():
            portion = portions.nextElement()
            if portion.getPropertyValue("TextPortionType") != "Text":
                continue
            url = portion.getPropertyValue("HyperLinkURL")
            if not url or url.startswith("#"):
                continue
            portion.setPropertyValue("HyperLinkURL", "")
            portion.setPropertyValue("UnvisitedCharStyleName", "")
            portion.setPropertyValue("VisitedCharStyleName", "")
            count += 1
    return count


def _export_tagged_pdf(doc, pdf_path: Path) -> None:
    """Export the open document as a tagged PDF so image alt text is preserved."""
    import uno
    from com.sun.star.beans import PropertyValue

    filter_data = uno.Any(
        "[]com.sun.star.beans.PropertyValue",
        (PropertyValue("UseTaggedPDF", 0, True, 0),),
    )
    props = (
        PropertyValue("FilterName", 0, "writer_pdf_Export", 0),
        PropertyValue("FilterData", 0, filter_data, 0),
    )
    doc.storeToURL(pdf_path.as_uri(), props)
    print(f"Exported {pdf_path}")


def _insert_page_breaks(doc, text, smgr, ctx) -> None:
    """Replace PAGEBREAK_PLACEHOLDER paragraphs in the front matter with page breaks."""
    controller = doc.getCurrentController()
    frame = controller.getFrame()
    dispatcher = smgr.createInstanceWithContext(
        "com.sun.star.frame.DispatchHelper", ctx
    )

    enum = text.createEnumeration()
    paragraphs: list = []
    while enum.hasMoreElements():
        para = enum.nextElement()
        if para.supportsService("com.sun.star.text.Paragraph"):
            paragraphs.append(para)

    placeholder_indices = [
        i
        for i, para in enumerate(paragraphs)
        if "PAGEBREAK_PLACEHOLDER" in para.getString()
    ]

    for idx in reversed(placeholder_indices):
        next_para = paragraphs[idx + 1]
        text.removeTextContent(paragraphs[idx])
        view_cursor = controller.getViewCursor()
        view_cursor.gotoRange(next_para.getStart(), False)
        dispatcher.executeDispatch(frame, ".uno:InsertPagebreak", "", 0, ())


def _center_title_page(doc) -> None:
    """Center-align the title, subtitle, and author on the title page."""
    targets = [
        "Reading Solar Data",
        "A Telescope-by-Telescope Guide to Reading Ground-Based Solar Data with Python",
        "Edward Hartnett",
    ]
    enum = doc.getText().createEnumeration()
    target_idx = 0
    CENTER = 3  # com.sun.star.style.ParagraphAdjust.CENTER
    while enum.hasMoreElements() and target_idx < len(targets):
        para = enum.nextElement()
        if not para.supportsService("com.sun.star.text.Paragraph"):
            continue
        if para.getString().strip() == targets[target_idx]:
            para.setPropertyValue("ParaAdjust", CENTER)
            target_idx += 1


def _insert_toc(doc, text) -> None:
    """Insert a live, outline-based table of contents at TOC_PLACEHOLDER."""
    search = doc.createSearchDescriptor()
    search.SearchString = "TOC_PLACEHOLDER"
    found = doc.findFirst(search)

    if found is None:
        return

    tc = text.createTextCursorByRange(found.getStart())

    indexes = doc.getDocumentIndexes()
    found_toc = False
    for i in range(indexes.getCount()):
        if indexes.getByIndex(i).supportsService("com.sun.star.text.ContentIndex"):
            found_toc = True
            break

    if not found_toc:
        toc = doc.createInstance("com.sun.star.text.ContentIndex")
        toc.CreateFromOutline = True
        text.insertTextContent(tc, toc, False)
        toc.update()

    tc2 = text.createTextCursorByRange(found)
    tc2.setString("")


def _post_process_odt(
    odt_path: Path,
    *,
    insert_toc: bool = True,
    convert_pdf: bool = True,
    port: int = 2002,
) -> None:
    """Fix up the ODT via LibreOffice UNO and optionally export the PDF."""
    if not shutil.which("libreoffice"):
        print("LibreOffice not found; skipping ODT post-processing")
        return
    try:
        import uno  # noqa: F401
    except ModuleNotFoundError:
        print(
            "Python 'uno' module not found; skipping ODT post-processing. "
            "Install python3-uno to enable TOC insertion, page numbering, "
            "and PDF export."
        )
        return

    listener = _start_libreoffice_listener(port)
    try:
        import uno
        from com.sun.star.beans import PropertyValue

        old_timeout = socket.getdefaulttimeout()
        socket.setdefaulttimeout(15)
        try:
            localContext = uno.getComponentContext()
            resolver = localContext.ServiceManager.createInstanceWithContext(
                "com.sun.star.bridge.UnoUrlResolver", localContext
            )
            ctx = resolver.resolve(
                f"uno:socket,host=localhost,port={port};urp;StarOffice.ComponentContext"
            )
        finally:
            socket.setdefaulttimeout(old_timeout)
        smgr = ctx.ServiceManager
        desktop = smgr.createInstanceWithContext("com.sun.star.frame.Desktop", ctx)

        props = (PropertyValue("Hidden", 0, True, 0),)
        doc = desktop.loadComponentFromURL(odt_path.as_uri(), "_blank", 0, props)

        text = doc.getText()
        _ensure_page_styles(doc)
        _center_title_page(doc)
        _insert_page_breaks(doc, text, smgr, ctx)
        _apply_front_matter_heading_styles(doc)
        _enlarge_title_page_author(doc)
        _start_chapters_on_new_page(doc)
        _center_and_keep_figures(doc)
        _move_alt_text_to_images(doc, text)
        if insert_toc:
            _insert_toc(doc, text)

        doc.store()
        if convert_pdf:
            version = VERSION_FILE.read_text(encoding="utf-8").strip()
            pdf_path = odt_path.with_name(f"Reading_Solar_Data_{version}.pdf")
            _strip_external_hyperlinks(doc)
            _export_tagged_pdf(doc, pdf_path)
        doc.close(True)
    finally:
        listener.terminate()
        try:
            listener.wait(timeout=10)
        except subprocess.TimeoutExpired:
            listener.kill()


def _convert_to_odt(
    md_path: Path, *, insert_toc: bool = True, convert_pdf: bool = True
) -> None:
    """Convert the assembled Markdown to an ODT using pandoc."""
    if not shutil.which("pandoc"):
        print("pandoc not found in PATH; skipping ODT conversion")
        return
    odt_path = md_path.with_suffix(".odt")
    _warn_about_icc_profiles(md_path)
    subprocess.run(["pandoc", str(md_path), "-o", str(odt_path)], check=True)
    print(f"Converted {md_path} to {odt_path}")
    _post_process_odt(odt_path, insert_toc=insert_toc, convert_pdf=convert_pdf)


def main() -> None:
    parser = argparse.ArgumentParser(description="Assemble the book manuscript.")
    parser.add_argument(
        "--skip-toc",
        action="store_true",
        help="Skip the LibreOffice UNO step that inserts the table of contents.",
    )
    parser.add_argument(
        "--quick",
        action="store_true",
        help="Build only front matter and the first telescope chapter (DKIST) for layout checks.",
    )
    parser.add_argument(
        "--no-spellcheck",
        action="store_true",
        help="Skip the codespell check of Markdown source files.",
    )
    parser.add_argument(
        "--no-pdf",
        action="store_true",
        help="Skip converting the final ODT to PDF.",
    )
    args = parser.parse_args()
    assemble(
        insert_toc=not args.skip_toc,
        convert_pdf=not args.no_pdf,
        quick=args.quick,
        spellcheck=not args.no_spellcheck,
    )


if __name__ == "__main__":
    main()
