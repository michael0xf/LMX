/* SQLite and Sobol only use exclusive, nonrecursive SRW operations.
 * InterlockedExchange and Sleep are available on NT 4.0 x86. */
#ifndef LMX_NT4_LOCK_H
#define LMX_NT4_LOCK_H
#define WIN32_LEAN_AND_MEAN
#include <windows.h>

static inline int lmx_nt4_try(volatile LONG *lock)
{
    return InterlockedExchange(lock, 1) == 0;
}

static inline void lmx_nt4_acquire(volatile LONG *lock)
{
    while (!lmx_nt4_try(lock))
        Sleep(1);
}

#undef SRWLOCK_INIT
#define SRWLOCK LONG
#define SRWLOCK_INIT 0
#define InitializeSRWLock(lock) ((void)(*(lock) = 0))
#define AcquireSRWLockExclusive(lock) lmx_nt4_acquire(lock)
#define TryAcquireSRWLockExclusive(lock) lmx_nt4_try(lock)
#define ReleaseSRWLockExclusive(lock) ((void)InterlockedExchange((lock), 0))

/* The SQLite VFS needs milliseconds, not Vista's GetTickCount64 import. */
static inline ULONGLONG WINAPI lmx_nt4_milliseconds(void)
{
    LARGE_INTEGER ticks, hz;
    if (!QueryPerformanceFrequency(&hz) || hz.QuadPart <= 0 ||
        !QueryPerformanceCounter(&ticks))
        return GetTickCount();
    return (ULONGLONG)(ticks.QuadPart / hz.QuadPart) * 1000u +
           (ULONGLONG)(ticks.QuadPart % hz.QuadPart) * 1000u / (ULONGLONG)hz.QuadPart;
}
#define GetTickCount64 lmx_nt4_milliseconds

/* Preserve the high half of 64-bit file lengths and offsets on NT4. */
static inline BOOL WINAPI lmx_nt4_file_size(HANDLE file, LARGE_INTEGER *size)
{
    SetLastError(NO_ERROR);
    size->LowPart = GetFileSize(file, (DWORD *)&size->HighPart);
    return size->LowPart != INVALID_FILE_SIZE || GetLastError() == NO_ERROR;
}

static inline BOOL WINAPI lmx_nt4_seek(HANDLE file, LARGE_INTEGER delta,
                                      LARGE_INTEGER *position, DWORD method)
{
    SetLastError(NO_ERROR);
    delta.LowPart = SetFilePointer(file, (LONG)delta.LowPart, &delta.HighPart, method);
    if (delta.LowPart == INVALID_SET_FILE_POINTER && GetLastError() != NO_ERROR)
        return FALSE;
    if (position)
        *position = delta;
    return TRUE;
}
#define GetFileSizeEx lmx_nt4_file_size
#define SetFilePointerEx lmx_nt4_seek
#endif
