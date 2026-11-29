#!/usr/bin/env python3
"""Hand the 29 November 2026 front page to the harness.

The page itself ships in this repository as entry.png (1024 by 1024,
8-bit palette). All this script does is carry it to the output
directory: it reads the file, makes sure it is the page it claims to
be (right size, right digest, every PNG chunk intact with a good
checksum, pixel data that decompresses to a whole frame), and writes
the identical bytes to $MAKEFUN_OUTPUT_DIR/entry.png. No drawing, no
network, nothing installed beyond the standard library.

Usage: MAKEFUN_OUTPUT_DIR=<dir> python3 main.py
"""

import hashlib, os, struct, sys, zlib

PAGE_NAME = "entry.png"
PAGE_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), PAGE_NAME)
WANT_DIGEST = "27217f7fcdbe941074a133ffb8426e58c442de434219595ade0a872ddf8c0342"
SIDE_PX = 1024
SIZE_LIMIT = 1024 * 1024
SIGNATURE = b"\x89PNG\r\n\x1a\n"


def die(message):
    sys.stderr.write("main.py: %s\n" % message)
    raise SystemExit(1)


def read_page():
    try:
        handle = open(PAGE_PATH, "rb")
    except OSError as exc:
        die("cannot open %s (%s)" % (PAGE_NAME, exc))
    with handle:
        blob = handle.read()
    if len(blob) > SIZE_LIMIT:
        die("%s is %d bytes, over the %d byte limit" % (PAGE_NAME, len(blob), SIZE_LIMIT))
    if len(blob) < 8:
        die("%s is too short to be a PNG" % PAGE_NAME)
    return blob


def check_digest(blob):
    got = hashlib.sha256(blob).hexdigest()
    if got != WANT_DIGEST:
        die("digest %s is not the page this program ships" % got)


def walk_chunks(blob):
    if blob[:8] != SIGNATURE:
        die("bad 8-byte PNG signature")
    kinds = []
    idat = []
    header = None
    palette_seen = False
    cursor = 8
    while cursor + 8 <= len(blob):
        size = int.from_bytes(blob[cursor:cursor + 4], "big")
        kind = blob[cursor + 4:cursor + 8]
        end = cursor + 12 + size
        if end > len(blob):
            die("chunk %r runs past the end of the file" % kind)
        stored = int.from_bytes(blob[cursor + 8 + size:end], "big")
        payload = blob[cursor + 8:cursor + 8 + size]
        if zlib.crc32(kind + payload) & 0xFFFFFFFF != stored:
            die("chunk %r fails its checksum" % kind)
        kinds.append(kind)
        if kind == b"IHDR":
            header = payload
        elif kind == b"PLTE":
            palette_seen = True
        elif kind == b"IDAT":
            idat.append(payload)
        cursor = end
        if kind == b"IEND":
            if size != 0:
                die("IEND chunk carries %d bytes, expected none" % size)
            break
    else:
        die("file ends with no IEND chunk")
    if cursor != len(blob):
        die("bytes trailing after the IEND chunk")
    return kinds, idat, header, palette_seen


def check_header(kinds, idat, header, palette_seen):
    if not kinds or kinds[0] != b"IHDR":
        die("first chunk is %r, expected IHDR" % (kinds[0] if kinds else None))
    if header is None or len(header) != 13:
        die("IHDR is missing or not 13 bytes")
    width, height, depth, colour = struct.unpack(">IIBB", header[:10])
    if width != SIDE_PX or height != SIDE_PX:
        die("page is %dx%d, expected %dx%d" % (width, height, SIDE_PX, SIDE_PX))
    if depth != 8:
        die("bit depth is %d, expected 8" % depth)
    if colour not in (2, 3):
        die("colour type %d is neither RGB nor palette" % colour)
    if not idat:
        die("no IDAT chunk: the page carries no pixels")
    if colour == 3 and not palette_seen:
        die("palette page without a PLTE chunk")
    if colour == 2 and palette_seen:
        die("RGB page must not carry a PLTE chunk")
    try:
        pixels = zlib.decompress(b"".join(idat))
    except zlib.error as exc:
        die("IDAT data does not decompress (%s)" % exc)
    row = 1 + SIDE_PX * (1 if colour == 3 else 3)
    if len(pixels) != SIDE_PX * row:
        die("pixel data is %d bytes, expected %d for a full frame"
            % (len(pixels), SIDE_PX * row))


def write_out(blob):
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "out"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, PAGE_NAME)
    with open(target, "wb") as handle:
        handle.write(blob)
    print("entry.png -> %s (%d bytes, sha256 %s...)"
          % (target, len(blob), hashlib.sha256(blob).hexdigest()[:16]))


def main():
    blob = read_page()
    check_digest(blob)
    kinds, idat, header, palette_seen = walk_chunks(blob)
    check_header(kinds, idat, header, palette_seen)
    write_out(blob)


if __name__ == "__main__":
    main()
