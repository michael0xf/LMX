"""Check the installed SDL3 libraries on the target machine. No network or profile."""
import argparse
import ctypes as c
from pathlib import Path
import sys


PLATFORMS = {
    'linux': ('libSDL3.so.0', 'libncfont.so', 'libnc_image.so', {'x11', 'wayland'}),
    'darwin': ('libSDL3.0.dylib', 'libncfont.dylib', 'libnc_image.dylib', {'cocoa'}),
    'win32': ('SDL3.dll', 'ncfont.dll', 'nc_image.dll', {'windows'}),
}


def open_window(sdl, desktop):
    sdl.SDL_GetError.restype = c.c_char_p
    sdl.SDL_GetCurrentVideoDriver.restype = c.c_char_p
    sdl.SDL_Init.restype = c.c_bool
    sdl.SDL_CreateWindow.restype = c.c_void_p
    sdl.SDL_CreateWindow.argtypes = c.c_char_p, c.c_int, c.c_int, c.c_uint64
    sdl.SDL_GetWindowSurface.restype = c.c_void_p
    sdl.SDL_UpdateWindowSurface.restype = c.c_bool
    sdl.SDL_SetMainReady()
    try:
        if not sdl.SDL_Init(0x20):  # SDL_INIT_VIDEO
            raise OSError(sdl.SDL_GetError().decode())
        driver = sdl.SDL_GetCurrentVideoDriver().decode()
        if driver not in desktop:
            raise OSError(f'Expected desktop driver, got {driver}')
        window = c.c_void_p(sdl.SDL_CreateWindow(b'LMX Commander', 480, 240, 0))
        if not window:
            raise OSError(sdl.SDL_GetError().decode())
        try:
            if not sdl.SDL_GetWindowSurface(window) or not sdl.SDL_UpdateWindowSurface(window):
                raise OSError(sdl.SDL_GetError().decode())
            sdl.SDL_Delay(500)
            print('PASS window surface via', driver)
        finally:
            sdl.SDL_DestroyWindow(window)
    finally:
        sdl.SDL_Quit()


def check(folder, runtime=False, show=False):
    if sys.platform not in PLATFORMS:
        raise OSError('Use native Python for Linux, Windows or macOS')
    if (folder / 'ld-musl-x86_64.so.1').is_file():
        raise OSError('For the bundled musl runtime use check_window.sh with MUSL_CC=musl-gcc.')
    lib, font, image, desktop = PLATFORMS[sys.platform]
    if not runtime:
        # Standalone builds and older archives keep the original executable name.
        suffix = '.exe' if sys.platform == 'win32' else ''
        stem = 'lmx' if (folder / ('lmx' + suffix)).is_file() else 'lmx_commander'
        exe = stem + suffix
        if not (folder / (stem + '.lmx')).stat().st_size:
            raise OSError(f'Empty {stem}.lmx')
        if b'SDL_CreateWindow' not in (folder / exe).read_bytes():
            raise OSError(f'{exe} is missing the SDL window entry point')
    for name, symbols in ((font, ('nc_font_open', 'nc_font_draw', 'nc_font_close')),
                          (image, ('nc_image_decode', 'nc_image_decode_page', 'nc_image_free',
                                   'nc_image_encode', 'nc_image_release',
                                   'nc_image_decode_source', 'nc_image_encode_source'))):
        module = c.CDLL(str(folder / name))
        for symbol in symbols:
            getattr(module, symbol)
    sdl = c.CDLL(str(folder / lib))
    for symbol in ('SDL_CreateWindow', 'SDL_GetWindowSurface', 'SDL_StepUTF8',
                   'SDL_GetThreadState', 'SDL_CreateThreadRuntime'):
        getattr(sdl, symbol)
    version = sdl.SDL_GetVersion()
    if version // 1000000 != 3:
        raise OSError(f'Expected SDL3, got {version}')
    sdl.SDL_GetVideoDriver.restype = c.c_char_p
    drivers = [sdl.SDL_GetVideoDriver(i).decode() for i in range(sdl.SDL_GetNumVideoDrivers())]
    if not desktop.intersection(drivers):
        raise OSError(f'No desktop video driver in {lib} (found {drivers})')
    print(f'PASS ncfont, nc_image, SDL 3.{version // 1000 % 1000}.{version % 1000},', *drivers)
    if show:
        open_window(sdl, desktop)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('folder', type=Path, help='window or runtime directory')
    parser.add_argument('--runtime', action='store_true', help='check libraries only')
    parser.add_argument('--open', action='store_true', help='open a desktop window for 0.5 s')
    args = parser.parse_args()
    try:
        check(args.folder.resolve(), args.runtime, args.open)
    except (OSError, AttributeError) as error:
        sys.exit(str(error))
