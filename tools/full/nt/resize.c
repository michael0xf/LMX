/* MinGW's generic ftruncate64 implementation imports post-NT4 volume
   enumeration APIs. PnetCDF needs only an ordinary seekable disk file. */
#include <windows.h>
#include <errno.h>

int lmx_nt_ftruncate(int fd, long long size) {
    if (size < 0) { errno = EINVAL; return -1; }
    long long position = _lseeki64(fd, 0, SEEK_CUR);
    if (position < 0 || _lseeki64(fd, size, SEEK_SET) < 0) return -1;
    BOOL ok = SetEndOfFile((HANDLE)_get_osfhandle(fd));
    DWORD error = ok ? 0 : GetLastError();
    if (_lseeki64(fd, position, SEEK_SET) < 0) return -1;
    if (ok) return 0;
    errno = error == ERROR_DISK_FULL ? ENOSPC : EIO;
    return -1;
}

int lmx_nt_truncate(const char *path, long long size) {
    int fd = _open(path, _O_WRONLY | _O_BINARY);
    if (fd < 0) return -1;
    int rc = lmx_nt_ftruncate(fd, size);
    int saved = errno;
    int close_rc = _close(fd);
    if (!rc) return close_rc;
    errno = saved;
    return rc;
}
