"""Test the shared decoder before loading it in Commander. Standard Python only."""
from argparse import ArgumentParser
from base64 import b64decode
import ctypes as c
from pathlib import Path
from struct import pack
import zlib


# Two synthetic pixels, red and green. The second frame, where present,
# is blue so showing the wrong frame cannot pass.
PNG = b64decode('iVBORw0KGgoAAAANSUhEUgAAAAIAAAABCAYAAAD0In+KAAAAEUlEQVR4nGP8z8D6n/eZbiMAEOQDpr0+080AAAAASUVORK5CYII=')
BMP = b64decode('Qk0+AAAAAAAAADYAAAAoAAAAAgAAAAEAAAABABgAAAAAAAgAAADEDgAAxA4AAAAAAAAAAAAABQD/MuYMAAA=')
GIF = b64decode('R0lGODlhAgABAIEAAAzmMv8ABQAAAAAAACH5BAAZAAAALAAAAAACAAEAAAgFAAMACAgAIfkEARkAAQAsAAAAAAIAAQCBAAD/AAAAAAAAAAAACAUAAQAICAA7')
WEBP = b64decode('UklGRiIAAABXRUJQVlA4TBYAAAAvAQAAEA8w5m/4f0HLA/9DCxWI6H8A')
ANIM = b64decode(
    'UklGRooAAABXRUJQVlA4WAoAAAASAAAAAQAAAAAAQU5JTQYAAAAAAAAAAABBTk1GLgAAAAAAAAAAAAEAAAAAAPoAAAJWUDhM'
    'FgAAAC8BAAAQD3AN8zPMX2b6f4CRhozofwBBTk1GKAAAAAAAAAAAAAEAAAAAAPoAAABWUDhMDwAAAC8BAAAABxDR//4HIqL/AQA=')
JPEG = b64decode(
    '/9j/4AAQSkZJRgABAQAAAQABAAD/2wBDAAEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQ'
    'EBAQEBAQEBAQEBAQEBAQEBAQEBAQH/2wBDAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEB'
    'AQEBAQEBAQEBAQEBAQEBAQEBAQEBAQH/wAARCAABAAIDAREAAhEBAxEB/8QAFAABAAAAAAAAAAAAAAAAAAAABv/EAB'
    'oQAAEFAQAAAAAAAAAAAAAAAAcABQY3d7b/xAAVAQEBAAAAAAAAAAAAAAAAAAAJCv/EACARAAADCQEAAAAAAAAAAAAA'
    'AAAECQIFBgg1OXR4s7f/2gAMAwEAAhEDEQA/AHoiqcYZ5CubbEMbxqB7MNd2xPYpnchUE3dmu94j0f/Z')
SOLID = b64decode('UklGRigAAABXRUJQVlA4TBsAAAAv/8E/EAdQhBZUoXsBAEX6/58i+p/63//+9x8A')


def grey_png(width, height):
    def chunk(kind, data):
        return pack('>I', len(data)) + kind + data + pack('>I', zlib.crc32(kind + data))
    header = pack('>IIBBBBB', width, height, 8, 0, 0, 0, 0)
    return (PNG[:8] + chunk(b'IHDR', header)
            + chunk(b'IDAT', zlib.compress((b'\0' + b'\x17' * width) * height))
            + chunk(b'IEND', b''))


def check(path, small, boundary):
    library = c.CDLL(str(path.resolve(strict=True)))
    pixel = c.POINTER(c.c_uint)
    integer = c.POINTER(c.c_int)
    decode, free = library.nc_image_decode, library.nc_image_free
    decode.argtypes = [c.c_char_p, c.c_int, c.POINTER(pixel), integer, integer]
    decode.restype = c.c_int
    free.argtypes = [pixel]
    free.restype = None

    def read(data, expected=None, n=None):
        # Failure must clear all three outputs, even on the earliest return.
        pixels = c.pointer(c.c_uint(42))
        w, h = c.c_int(-1), c.c_int(-1)
        ok = decode(data, len(data) if n is None else n, c.byref(pixels), c.byref(w), c.byref(h))
        if expected is None:
            assert ok == 0 and not pixels and w.value == h.value == 0, (data[:8], n, ok)
            return
        assert ok == 1 and pixels, (data[:8], len(data))
        try:
            assert (w.value, h.value) == expected[:2], (w.value, h.value)
            assert (pixels[0], pixels[w.value * h.value - 1]) == expected[2:], data[:8]
        finally:
            free(pixels)

    read(b'')
    read(b'bad format' * 5)
    read(PNG, n=-1)
    read(PNG, n=64 * 1024 * 1024 + 1)
    read(PNG[:-1] + b'\0')  # corrupt IEND CRC
    read(GIF[:6] + b'\xff' * 4 + GIF[10:])
    read(grey_png(65536, 1))
    for data in PNG, BMP, GIF, WEBP, ANIM, JPEG:
        for stop in range(len(data)):
            read(data[:stop])
        read(b'?' + data[1:])
    normal = (2, 1, 0xffff0005, 0x800ce632)
    for data in PNG, WEBP, ANIM:
        read(data, normal)
    for data in GIF, BMP:
        read(data, (2, 1, 0xffff0005, 0xff0ce632))
    read(JPEG, (2, 1, 0xffff0004, 0xff0ce532))
    top_down = bytearray(BMP + b'\xff\0\0' * 2 + b'\0\0')
    top_down[2:6] = pack('<I', len(top_down))
    top_down[22:26] = pack('<i', -2)
    top_down[34:38] = pack('<I', 16)
    read(bytes(top_down), (2, 2, 0xffff0005, 0xff0000ff))
    print('PASS PNG, BMP both row orders, JPEG, GIF, WebP, alpha, first frame, truncation and size limits')

    # A small heap must reject the very same compressed inputs without
    # affecting subsequent decodes. Test both allocator paths.
    for _ in range(3):
        read(grey_png(512, 256), None if small else (512, 256, 0xff171717, 0xff171717))
        read(SOLID, None if small else (512, 256, 0x7b05080a, 0x7b05080a))
        read(PNG, normal)
        read(WEBP, normal)
    print('PASS decoder heap and recovery', '(256 KiB)' if small else '(normal)')
    if boundary:
        read(grey_png(8192, 4096), (8192, 4096, 0xff171717, 0xff171717))
        read(grey_png(8192, 4097))
        read(grey_png(65535, 1), (65535, 1, 0xff171717, 0xff171717))
        print('PASS 128 MiB raster accepted, one row over refused, 65535 columns accepted')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('decoder', type=Path)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--small', action='store_true', help='library built with -DNC_IMAGE_WORK=262144')
    mode.add_argument('--boundary', action='store_true', help='also decode one 128 MiB output raster')
    args = parser.parse_args()
    check(args.decoder, args.small, args.boundary)
