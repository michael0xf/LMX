"""Build the shared GUI for single-threaded WASI.

Keep the shared decoder, cache, completion events, ownership and lifecycle.
Only replace the two SDL worker launch/join sites and the semaphore loop.
Reject upstream changes to these sites instead of silently dropping work.
"""
from pathlib import Path
from shutil import copyfile
import sys

native, dest = map(Path, sys.argv[1:])
for name in ('port_sdl.c', 'app_icons.h'):
    copyfile(native / name, dest / name)


def adapt(name, edits):
    source = (native / name).read_text()
    for old, new in edits:
        if source.count(old) != 1:
            raise RuntimeError(f'Review WASI dispatch in {name}: {old}')
        source = source.replace(old, new)
    (dest / name).write_text(source)


adapt('picture.h', [
    ('    SDL_Thread *worker;', '    int *worker,decoded;'),
    ('''    photo.worker=SDL_CreateThread(nc_decode_task,"Commander image",&photo.running);
    if (!photo.worker) {
        if (photo.running.fd>=0) nc_drop_fd(photo.running.fd);
        nc_drop_gif(&photo.running);
        free(photo.running.memory);
        strcpy(photo.message,"Cannot start decoder");
    }''', '''    photo.decoded=nc_decode_task(&photo.running);
    photo.worker=&photo.decoded;'''),
    ('''    if (!photo.worker || SDL_GetThreadState(photo.worker)!=SDL_THREAD_COMPLETE) return 0;
    int ok=0;
    SDL_WaitThread(photo.worker,&ok);''', '''    if (!photo.worker) return 0;
    int ok=*photo.worker;'''),
])
adapt('item_previews.h', [
    ('''    SDL_Thread *thread;
    SDL_Semaphore *start;
    SDL_AtomicInt ready,stop;''', '    SDL_AtomicInt ready;'),
    ('''    for (;;) {
        SDL_WaitSemaphore(nc_preview.start);
        if (SDL_GetAtomicInt(&nc_preview.stop)) return 0;''', '    {'),
    ('''        SDL_PushEvent(&event);
    }''', '''        SDL_PushEvent(&event);
        return 0;
    }'''),
    ('''    if (nc_preview.thread) {
        SDL_SetAtomicInt(&nc_preview.stop,1);
        SDL_SignalSemaphore(nc_preview.start);
        SDL_WaitThread(nc_preview.thread,NULL);
    }
    if (nc_preview.start) SDL_DestroySemaphore(nc_preview.start);
''', ''),
    ('''        if (!nc_preview.thread) {
            nc_preview.wake=SDL_RegisterEvents(1);
            if (!nc_preview.wake) return;
            nc_preview.start=SDL_CreateSemaphore(0);
            if (!nc_preview.start) return;
            nc_preview.thread=SDL_CreateThread(nc_preview_worker,"item-icons",NULL);
            if (!nc_preview.thread) { nc_preview_close(); return; }
        }''', '''        if (!nc_preview.wake) {
            nc_preview.wake=SDL_RegisterEvents(1);
            if (!nc_preview.wake) return;
        }'''),
    ('SDL_SignalSemaphore(nc_preview.start);', 'nc_preview_worker(NULL);'),
])
