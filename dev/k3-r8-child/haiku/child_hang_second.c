/* Probe of K3-EXECUTOR-R8-CHILD, case (ii) with a finite-limit child: the SECOND OS thread the process creates is the probe child,
 * and its start routine never returns (a child that never ends). The first thread (the parser lane) is left alone.
 * Link with -Wl,--wrap=__imp_CreateThread. */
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
    if (creations == 2) {
        fprintf(stderr, "PROBE child lane (second thread) never ends\n");
        fflush(stderr);
        start = hang_forever;
    }
    return ((HANDLE (WINAPI *)(LPSECURITY_ATTRIBUTES, SIZE_T, LPTHREAD_START_ROUTINE, LPVOID, DWORD, LPDWORD))__real___imp_CreateThread)(attributes, stack, start, argument, flags, id);
}

void *__wrap___imp_CreateThread = (void *)wrap_create_thread;
