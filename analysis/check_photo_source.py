"""Reproduce the 2016 pilothouse photo lookup, using only Python's standard library.

Run python3 analysis/check_photo_source.py PATH_TO_ISSUE_9_PDF.
This check is specific to the cited public edition of The Lookout. It reads
only the fields needed to check the filename and time. AI analysis only.
"""
from hashlib import sha256
from pathlib import Path
import re
import struct
import sys
from xml.etree import ElementTree as ET

PDF_SHA = "ceb625886b82c0d5dcb4df54175cafcc9f6c9dfb085e16717772419a27fb10ea"
IMAGE_SHA = "cdc9c60735f13eb8f4cc3636442aa7bd33587d5283c921bd53c771c98c613e63"


def photo(pdf):
    if sha256(pdf).hexdigest() != PDF_SHA:
        raise ValueError("Different PDF. Use the linked edition of Issue 9.")
    # The horizontal photo on page 5 is object 63. Object 64 gives its length.
    header, data = pdf.split(b"\n63 0 obj\n", 1)[1].split(b"\nstream\n", 1)
    assert all(x in header for x in (b"/Width 1500", b"/Height 1000", b"/DCTDecode", b"/Length 64 0 R"))
    size = int(re.search(rb"\n64 0 obj\n([0-9]+)", pdf).group(1))
    jpeg = data[:size]
    assert sha256(jpeg).hexdigest() == IMAGE_SHA
    return jpeg


def camera_times(jpeg):
    # Little-endian TIFF directory in the EXIF application segment of this JPEG.
    data = jpeg.split(b"Exif\x00\x00", 1)[1]
    assert data[:4] == b"II*\x00"

    def entry(directory, tag):
        count = struct.unpack_from("<H", data, directory)[0]
        for i in range(count):
            number, kind, length, value = struct.unpack_from("<HHII", data, directory + 2 + i * 12)
            if number == tag:
                return kind, length, value
        raise ValueError("Expected EXIF field missing")

    def text(directory, tag):
        kind, length, offset = entry(directory, tag)
        assert (kind, length) == (2, 20)
        return data[offset:offset + length - 1].decode("ascii")

    first = struct.unpack_from("<I", data, 4)[0]
    exif = entry(first, 0x8769)[2]
    return text(exif, 0x9003), text(exif, 0x9004), text(first, 0x0132)


def check(filename):
    jpg = photo(filename.read_bytes())
    packet = re.search(rb"<x:xmpmeta\b.*?</x:xmpmeta>", jpg, re.S).group(0)
    root = ET.fromstring(packet)
    key = "{http://ns.adobe.com/camera-raw-settings/1.0/}RawFileName"
    names = [item.get(key) for item in root.iter() if key in item.attrib]
    original, digitized, modified = camera_times(jpg)
    assert names == ["DSC_2118.NEF"]
    assert original == digitized == "2016:06:11 12:03:00"
    assert modified == "2016:06:11 16:47:31"
    print("RawFileName", names[0])
    print("DateTimeOriginal and DateTimeDigitized", original, "(camera clock, zone unknown)")
    print("DateTime", modified, "(later processing)")
    print("Only the published JPEG was examined. The raw file and surrounding photographs remain unconfirmed.")


if __name__ == "__main__":
    if len(sys.argv) != 2 or not __debug__:
        raise SystemExit("Run python3 analysis/check_photo_source.py PATH_TO_ISSUE_9_PDF without -O")
    check(Path(sys.argv[1]))
