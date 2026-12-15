/* Probe of K3-EXECUTOR-R8-CHILD: the first thread the process creates is R0's parser lane (created in open). Its OS thread is replaced
 * by a thread that never ends: a child that stops ticking. Link with -Wl,--wrap=__imp_CreateThread. */
#include <windows.h>
#include <stdio.h>

extern void *__real___imp_CreateThread;

static DWORD WINAPI hang_forever(LPVOID argument)
{
    (void)argument;
    for (;;)
        Sleep(1000);
    return 0;
}

static unsigned int creations;

static HANDLE WINAPI wrap_create_thread(LPSECURITY_ATTRIBUTES attributes, SIZE_T stack, LPTHREAD_START_ROUTINE start, LPVOID argument, DWORD flags, LPDWORD id)
{
    ++creations;
    if (creations == 1) {
        fprintf(stderr, "PROBE lane thread replaced by a thread that never ends\n");
        fflush(stderr);
        start = hang_forever;
    }
    return ((HANDLE (WINAPI *)(LPSECURITY_ATTRIBUTES, SIZE_T, LPTHREAD_START_ROUTINE, LPVOID, DWORD, LPDWORD))__real___imp_CreateThread)(attributes, stack, start, argument, flags, id);
}

void *__wrap___imp_CreateThread = (void *)wrap_create_thread;
