"""Small WASI reactors compiled from the pinned upstream C sources."""
from pathlib import Path
import os
import shutil
import subprocess
import sys
import runpy
from concurrent.futures import ThreadPoolExecutor
import tempfile

HERE = Path(__file__).resolve().parent
V = HERE.parents[3]/'third_party/lmx_c99_compact/vendor'
CC = [os.environ.get('ZIG','zig'), 'cc','-target','wasm32-wasi','-Oz','-fno-lto',
      '-std=gnu11','-mexec-model=reactor','-I',V]


def module(out, name, exports, flags, sources, groups):
    """Compile once. Ship exactly the inputs used by the dynamic guest."""
    symbols = runpy.run_path(str(HERE.parent / 'build.py'))['symbols']
    with tempfile.TemporaryDirectory(prefix='wasi-abi-') as tmp:
        work = Path(tmp)
        archives = []
        for lib, units in groups.items():
            def compile_one(item):
                i, src = item
                obj = work / f'{i}-{src.stem}.o'
                subprocess.run([*CC, *flags, f'-ffile-prefix-map={V}=vendor',
                                f'-ffile-prefix-map={HERE}=system', f'-ffile-prefix-map={src.parent}=source',
                                '-c', src, '-o', obj], check=True)
                return obj

            with ThreadPoolExecutor(max_workers=4) as pool:
                objs = list(pool.map(compile_one, enumerate(units)))
            a = work / lib
            subprocess.run([CC[0], 'ar', 'rcs', a, *objs], check=True)
            shutil.copyfile(a, out.parent/lib)
            archives.append(a)
        names = {'malloc', 'free', *exports.split()}
        for a in archives:
            names.update(symbols(a))
        rsp = work/'exports.rsp'
        rsp.write_text(''.join(f'-Wl,--export={s}\n' for s in sorted(names)))
        subprocess.run([*CC, *flags, '@'+str(rsp), *sources, *archives, '-lm',
                        '-lwasi-emulated-signal', '-lwasi-emulated-mman', '-o', out/(name+'.wasm')], check=True)


def media(out, work):
    root = V/'sdl3'
    src = root/'src'
    units = [src/(unit+'.c') for unit in (
        'SDL_log SDL_hints SDL_utils SDL_guid SDL_error SDL_properties SDL_list SDL_hashtable '
        'audio/SDL_audiocvt audio/SDL_audioqueue audio/SDL_audioresample '
        'audio/SDL_audio audio/SDL_audiotypecvt audio/SDL_mixer audio/SDL_wave events/SDL_eventwatch '
        'events/SDL_quit joystick/controller_type '
        'video/SDL_stretch video/SDL_rotate video/SDL_bmp io/SDL_iostream '
        'video/SDL_surface video/SDL_pixels video/SDL_fillrect video/yuv2rgb/yuv_rgb_std '
        'cpuinfo/SDL_cpuinfo thread/SDL_thread timer/SDL_timer timer/unix/SDL_systimer').split()]
    for pattern in ['video/SDL_blit*.c','video/SDL_rect*.c','video/SDL_RLEaccel*.c',
                    'video/SDL_yuv*.c','video/SDL_stb*.c','stdlib/*.c','atomic/*.c',
                    'thread/generic/*.c','libm/*.c']:
        units.extend(sorted(src.glob(pattern)))
    def adapt(name, source):
        path = work / name
        path.write_text(source)
        units.append(path)
    units.append(HERE/'wasi_audio.c')
    # WASI has no native trays or asynchronous file driver.
    main = (src/'SDL.c').read_text().replace('SDL_CleanupTrays();','').replace('SDL_QuitAsyncIO();','')
    adapt('SDL.c', main)
    # Keep SDL's logging, environment hints, callbacks and default abort.
    assertion = (src/'SDL_assert.c').read_text()
    adapt('SDL_assert.c', assertion[:assertion.index('    // Leave fullscreen mode')] +
          assertion[assertion.index('    if (message != stack_buf)', assertion.index('// Re-enter fullscreen mode')):])
    fs = (src/'filesystem/SDL_filesystem.c').read_text()
    adapt('SDL_filesystem.c', '#include "filesystem/SDL_sysfilesystem.h"\n' +
          'static char *CachedBasePath; static char *CachedUserFolders[SDL_FOLDER_COUNT];\n' +
          fs[fs.index('static char *CachedExeName'):fs.index('char *SDL_GetPrefPath(')] + fs[fs.index('void SDL_InitFilesystem('):])
    joy = (src/'joystick/SDL_joystick.c').read_text()
    start = joy.index('SDL_GamepadType SDL_GetGamepadTypeFromVIDPID(')
    devices = joy[joy.index('static Uint32 initial_gamecube_devices[]'):joy.index('static SDL_vidpid_list gamecube_devices')]
    adapt('device.c', '#include "joystick/SDL_sysjoystick.h"\n' + devices + '''
bool SDL_IsJoystickGameCube(Uint16 vendor, Uint16 product) {
    for (unsigned i=0; i<SDL_arraysize(initial_gamecube_devices); ++i) {
        if (initial_gamecube_devices[i] == MAKE_VIDPID(vendor, product))
            return true;
    }
    return false;
}
''' + '#include "joystick/controller_type.h"\n#include "joystick/usb_ids.h"\n' +
          joy[start:joy.index('\n}',start)+2])
    events = (src/'events/SDL_events.c').read_text()
    # No native input or window system. Keep the queue, audio, and user events.
    for operation in ('QuitWindowEventWatch', 'InitWindowEventWatch', 'SendPendingPenProximity',
                      'UpdateCursorAnimation', 'UpdateTrays', 'ReleaseAutoReleaseKeys', 'ToggleDragAndDropSupport'):
        call = 'SDL_' + operation + '();'
        if events.count(call) != 1:
            raise ValueError(f'Review headless event hook {call}')
        events = events.replace(call, '')
    adapt('SDL_events.c', events.replace('SDL_GetVideoDevice()', 'NULL'))
    (work/'sdl_config.h').write_text('#include "SDL_internal.h"\n#undef SDL_AUDIO_DRIVER_DUMMY\n#include <errno.h>\n')
    flags = ['-D'+s for s in (
        'SDL_BUILDING_LIBRARY DYNAPI_NEEDS_DLOPEN SDL_DISABLE_ALLOCA _WASI_EMULATED_SIGNAL _WASI_EMULATED_MMAN '
        'SDL_TIMER_UNIX SDL_VIDEO_DISABLED SDL_CAMERA_DISABLED SDL_AUDIO_DRIVER_PRIVATE HAVE_NANOSLEEP HAVE_CLOCK_GETTIME HAVE_LIBC HAVE_MALLOC HAVE_STDLIB_H '
        'SDL_DISABLE_IMMINTRIN_H').split()]
    module(out,'media','surface SDL_CreateSurface SDL_DestroySurface SDL_MapSurfaceRGB SDL_FillSurfaceRect '
           'SDL_ReadSurfacePixel cs_read_mem_wav cs_get_sample_rate cs_get_channel_count '
           'cs_get_sample_count cs_free_audio_source',
           [*flags,'-I',root/'include','-I',root/'include/build_config','-I',src,
            '-I',src/'events','-I',V/'cute_headers','-include',work/'sdl_config.h'],
           [HERE/'surface.c'],{'libSDL3.a': units, 'liblmx_cute_sound.a': [
               V.parent/'extensions/bundles_extra/src/cute_sound.c']})


def text(out,work):
    # Only the portable translation units are used. WASI does not provide
    # APR process headers, X11 or a command interpreter for dialog programs.
    (work/'apr.h').write_text('typedef size_t apr_size_t;\n#define APR_HAVE_STDLIB_H 1\n')
    (work/'apu.h').write_text('#define APU_DECLARE(T) T\n')
    (work/'apr_general.h').write_text('#include <stddef.h>\n#include <string.h>\n')
    clock=(V/'apr/time/unix/time.c').read_text()
    (work/'now.c').write_text('#include <stddef.h>\n#include <sys/time.h>\n#include <stdint.h>\n'
             'typedef int64_t apr_time_t;\n#define APR_DECLARE(T) T\n#define APR_USEC_PER_SEC 1000000\n'
             +clock[clock.index('APR_DECLARE(apr_time_t) apr_time_now'):clock.index('static void explode_time')])
    tiny=(V/'tinyfiledialogs/tinyfiledialogs.c').read_text()
    (work/'dialogs.c').write_text('#include <string.h>\n#include <stdio.h>\n#include <stdlib.h>\n'
             +tiny[tiny.index('static void Hex2RGB('):tiny.index('void tfd_replaceSubStr(')].split('/*-------')[0]
             +tiny[tiny.index('static int filenameValid('):tiny.index('#ifndef _WIN32',tiny.index('static int filenameValid('))]
             +tiny[tiny.index('int tfd_quoteDetected('):tiny.index('char const * tinyfd_getGlobalChar(')]
             +'''\nint valid_name(const char *s) { return filenameValid(s); }
int color(const char *hex) {
    unsigned char rgb[3];
    if (strlen(hex)!=7 || hex[0]!='#' || strspn(hex+1,"0123456789abcdefABCDEF")!=6) return -1;
    Hex2RGB(hex,rgb);
    return (rgb[0]<<16)|(rgb[1]<<8)|rgb[2];
}
''')
    module(out,'text','apr_time_now apr_base64_encode_len apr_base64_encode_binary '
           'apr_base64_decode_binary apr_base64_decode_len valid_name tfd_quoteDetected color likelihood',
           ['-I',work,'-I',V/'apr-util/include','-D_GNU_SOURCE','-fno-strict-aliasing'],
           [HERE/'discrete.c'],{'libapr-1.a':[work/'now.c'], 'libaprutil-1.a':[V/'apr-util/encoding/apr_base64.c'],
             'liblmx_extras_tinyfiledialogs.a':[work/'dialogs.c'], 'liblmx_klib_posix.a':[V/'klib/khmm.c']})


def build(root):
    out=root/'system'
    out.mkdir(exist_ok=True,parents=True)
    with tempfile.TemporaryDirectory() as tmp:
        text(out,Path(tmp))
    sljit=V/'sljit/sljit_src'
    module(out,'jit','emit',['-I',sljit,'-include',HERE/'jit.h'],[HERE/'jit.c'], {'liblmx_sljit.a':[sljit/'sljitLir.c']})
    with tempfile.TemporaryDirectory() as temp:
        media(out, Path(temp))
    shutil.copyfile(HERE/'README.md', out/'README.md')
    for src in HERE.glob('*.mjs'):
        shutil.copyfile(src,out/src.name)


if __name__=='__main__':
    build(Path(sys.argv[1]).resolve())
