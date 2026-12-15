/* Probe of K3-EXECUTOR-R8-CHILD, case (i): the first thread the process creates is R0's parser lane (created in open). Its start routine
 * runs only after 3 s, then the real entry runs: the packet is run and its thread-done flag is set. Link with -Wl,--wrap=__imp_CreateThread.
 * Expected with the overdue gate: the child's own limit (1 s) refuses the first closes, and a retry after the child ends succeeds. */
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
    if (creations == 1) {
        struct late_start *late = (struct late_start *)malloc(sizeof *late);
        if (late == NULL)
            return NULL;
        late->start = start;
        late->argument = argument;
        fprintf(stderr, "PROBE lane thread finishes after 3 s\n");
        fflush(stderr);
        start = late_thread;
        argument = late;
    }
    return ((HANDLE (WINAPI *)(LPSECURITY_ATTRIBUTES, SIZE_T, LPTHREAD_START_ROUTINE, LPVOID, DWORD, LPDWORD))__real___imp_CreateThread)(attributes, stack, start, argument, flags, id);
}

void *__wrap___imp_CreateThread = (void *)wrap_create_thread;
