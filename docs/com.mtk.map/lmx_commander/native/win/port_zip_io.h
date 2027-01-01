/* Included in Commander’s build copy of the bundled miniz_zip.c.
   Only the pathname reader (MZ_ZIP_TYPE_FILE) is reopened for writing.
   miniz replaces its private stream and never closes a caller's CFILE. */
static FILE *mz_freopen(const char *path, const char *mode, FILE *owned)
{
    if (fclose(owned) != 0) return NULL;
    return mz_fopen(path, mode);
}

/* The two MZ_FILE_STAT users need existence and last modification only.
   Use the same wide-path metadata API as the file panel. */
#if defined(__MINGW32__)
static int mz_stat(const char *path, struct _stat *info)
#else
static int mz_stat64(const char *path, struct __stat64 *info)
#endif
{
    WIN32_FILE_ATTRIBUTE_DATA data;
    ULARGE_INTEGER ticks;
    WCHAR *name = mz_utf8z_to_widechar(path);
    int ok = name && GetFileAttributesExW(name, GetFileExInfoStandard, &data);
    free(name);
    if (!ok) return -1;
    ticks.HighPart = data.ftLastWriteTime.dwHighDateTime;
    ticks.LowPart = data.ftLastWriteTime.dwLowDateTime;
    info->st_mtime = (time_t)((long long)(ticks.QuadPart / 10000000ULL) - 11644473600LL);
    return 0;
}
