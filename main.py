#!/usr/bin/env python3
"""news-image-20261128 entry program.

Copies the entry image (entry.png, a JPEG) held in this repository to
``$MAKEFUN_OUTPUT_DIR/entry.png`` (default ``/output``).

The image is a 1024x1024 front-page infographic summarising the world news
of Saturday 28 November 2026: six verified stories (Kunar school blast,
Ukraine drone war, Saudi missile intercept, Gaza MSF staff killed,
Victoria election landslide, Taiwan elections + nuclear referendum), with the
date "Saturday, 28 November 2026" in the header. It was drawn from scratch
with Pillow (see gen_image.py in the build workspace) and is held here as a
single file, so this program is fully deterministic: two runs write the
same bytes, with no network access and no randomness.

Before copying, the program validates the image it ships:
  * JPEG magic bytes (FF D8 ... FF D9), whole file walked segment by segment
    to the EOI marker as its last two bytes;
  * at most 1 MiB (1,048,576 bytes) and at most 1024x1024 pixels (read from
    the SOF marker);
  * after writing, the output is read back and must be byte-identical to the
    source, and its sha256 fingerprint is printed.
Standard library only.
"""

import hashlib
import os
import sys

MAX_BYTES = 1_048_576
MAX_DIM = 1024
SOURCE_NAME = "entry.png"
OUTPUT_NAME = "entry.png"


def read_source() -> bytes:
    here = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(here, SOURCE_NAME)
    with open(path, "rb") as fh:
        return fh.read()


def parse_jpeg(data: bytes) -> tuple[int, int]:
    """Validate a whole JPEG and return (width, height).

    Walks every segment from SOI to the EOI marker, which must be the final
    two bytes; reads dimensions from the first SOF marker; walks the entropy
    coded scan data to EOI so trailing garbage is rejected.
    """
    if len(data) < 4 or data[0:2] != b"\xff\xd8":
        raise ValueError("not a JPEG: missing SOI marker")
    if data[-2:] != b"\xff\xd9":
        raise ValueError("not a whole JPEG: missing EOI as final bytes")
    pos = 2
    width = height = None
    while pos < len(data) - 1:
        if data[pos] != 0xFF:
            raise ValueError(f"bad marker prefix at offset {pos}")
        marker = data[pos + 1]
        if marker == 0xD9:  # EOI
            if pos != len(data) - 2:
                raise ValueError("EOI marker is not the last two bytes")
            break
        if marker == 0x01 or 0xD0 <= marker <= 0xD7:  # TEM / RSTn: standalone
            pos += 2
            continue
        if pos + 4 > len(data):
            raise ValueError("truncated segment header")
        seg_len = (data[pos + 2] << 8) | data[pos + 3]
        if seg_len < 2 or pos + 2 + seg_len > len(data):
            raise ValueError("segment length out of bounds")
        if marker in (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7,
                      0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF):  # SOF
            if seg_len < 7:
                raise ValueError("SOF segment too short")
            height = (data[pos + 5] << 8) | data[pos + 6]
            width = (data[pos + 7] << 8) | data[pos + 8]
        if marker == 0xDA:  # SOS: scan data runs to EOI, byte-stuffed
            scan = pos + 2 + seg_len
            i = scan
            while i < len(data) - 1:
                if data[i] == 0xFF:
                    nxt = data[i + 1]
                    if nxt == 0x00:  # stuffed byte, part of scan data
                        i += 2
                        continue
                    if nxt == 0xD9:  # EOI
                        if i != len(data) - 2:
                            raise ValueError("EOI inside scan data is not final")
                        return width, height
                    if 0xD0 <= nxt <= 0xD7:  # restart marker
                        i += 2
                        continue
                    raise ValueError(f"unexpected marker 0xFF{nxt:02X} in scan data")
                i += 1
            raise ValueError("scan data never reaches EOI")
        pos += 2 + seg_len
    if width is None or height is None:
        raise ValueError("no SOF marker found")
    if width <= 0 or height <= 0:
        raise ValueError(f"invalid SOF dimensions {width}x{height}")
    return width, height


def main() -> int:
    data = read_source()
    if len(data) > MAX_BYTES:
        raise ValueError(f"entry image {len(data)} bytes exceeds 1 MiB")
    width, height = parse_jpeg(data)
    if width > MAX_DIM or height > MAX_DIM:
        raise ValueError(f"entry image {width}x{height} exceeds 1024x1024")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, OUTPUT_NAME)
    with open(out_path, "wb") as fh:
        fh.write(data)
    with open(out_path, "rb") as fh:
        written = fh.read()
    if written != data:
        raise ValueError("written output differs from source image")
    digest = hashlib.sha256(data).hexdigest()
    print(f"wrote {out_path} ({width}x{height}, {len(data)} bytes)")
    print(f"sha256: {digest}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
