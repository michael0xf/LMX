/* Probe of K3-EXECUTOR-R8-CHILD, case (i) with a finite-limit child: the SECOND OS thread the process creates is the probe child
 * (the first is the executor's parser lane, left alone). Its start routine runs after 3 s, then the real entry runs and sets the
 * thread-done flag. Link with -Wl,--wrap=__imp_CreateThread. */
#include <windows.h>
#include <stdio.h>
#include <stdlib.h>

extern void *__real___imp_CreateThread;

struct late_start {
    LPTHREAD_START_ROUTINE start;
    LPVOID argument;
};

static DWORD WINAPI late_thread(LPVOID argument)
{
    struct late_start *late = (struct late_start *)argument;
    DWORD result;
    Sleep(3000);
    result = late->start(late->argument);
    free(late);
    return result;
}

static unsigned int creations;

static HANDLE WINAPI wrap_create_thread(LPSECURITY_ATTRIBUTES attributes, SIZE_T stack, LPTHREAD_START_ROUTINE start, LPVOID argument, DWORD flags, LPDWORD id)
{
    ++creations;
    if (creations == 2) {
        struct late_start *late = (struct late_start *)malloc(sizeof *late);
        if (late == NULL)
            return NULL;
        late->start = start;
        late->argument = argument;
        fprintf(stderr, "PROBE child lane (second thread) finishes after 3 s\n");
        fflush(stderr);
        start = late_thread;
        argument = late;
    }
    return ((HANDLE (WINAPI *)(LPSECURITY_ATTRIBUTES, SIZE_T, LPTHREAD_START_ROUTINE, LPVOID, DWORD, LPDWORD))__real___imp_CreateThread)(attributes, stack, start, argument, flags, id);
}

void *__wrap___imp_CreateThread = (void *)wrap_create_thread;
