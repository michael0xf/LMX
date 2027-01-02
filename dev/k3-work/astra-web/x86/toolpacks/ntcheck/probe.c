/* Compile inside each new installation with the compiler delivered by Compact.
   Use only NT 4.0 APIs. Network disconnection is enforced by the VM configuration. */
#define WIN32_LEAN_AND_MEAN
#ifndef _WIN32_WINNT
#define _WIN32_WINNT 0x0400
#endif
#include <windows.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define REQUIRE(test) do { if (!(test)) { \
    fprintf(stderr, "FAIL line %d: %s\n", __LINE__, #test); fflush(NULL); return 1; \
} } while (0)

static int guest(void)
{
    OSVERSIONINFOA os;
    SYSTEM_INFO cpu;
    HKEY key;
    DWORD type = 0, value = 0, length = sizeof value;
    LONG status;
    memset(&os, 0, sizeof os);
    os.dwOSVersionInfoSize = sizeof os;
    REQUIRE(GetVersionExA(&os));
    GetSystemInfo(&cpu);
    printf("Windows %lu.%lu build %lu %s, architecture %u\n",
           os.dwMajorVersion, os.dwMinorVersion, os.dwBuildNumber,
           os.szCSDVersion, (unsigned)cpu.wProcessorArchitecture);
    REQUIRE(os.dwPlatformId == VER_PLATFORM_WIN32_NT && os.dwMajorVersion == 4 &&
            os.dwMinorVersion == 0 && os.dwBuildNumber == 1381);
    REQUIRE(sizeof(void *) == 4 && cpu.wProcessorArchitecture == PROCESSOR_ARCHITECTURE_INTEL);
    /* GetVersionEx reports Service Pack 6 for SP6 and SP6a alike. */
    REQUIRE(RegOpenKeyExA(HKEY_LOCAL_MACHINE,
            "SOFTWARE\\Microsoft\\Windows NT\\CurrentVersion\\Hotfix\\Q246009",
            0, KEY_QUERY_VALUE, &key) == ERROR_SUCCESS);
    status = RegQueryValueExA(key, "Installed", NULL, &type, (BYTE *)&value, &length);
    RegCloseKey(key);
    REQUIRE(status == ERROR_SUCCESS && type == REG_DWORD &&
            length == sizeof value && value == 1);
    puts("NT 4.0 SP6a x86 Q246009 Installed=1");
    return 0;
}

static int same_catalogue(const char *mirror)
{
    /* The loader may fall back to its built-in list. Require the accepted,
       signed bytes on the guest disk to equal the supplied offline list. */
    FILE *left = fopen(mirror, "rb");
    FILE *right = fopen("data\\modules\\modules.v2.lmx", "rb");
    unsigned long bytes = 0;
    int a, b;
    REQUIRE(left && right);
    do {
        a = getc(left);
        b = getc(right);
        REQUIRE(a == b);
        if (a != EOF) ++bytes;
    } while (a != EOF);
    REQUIRE(bytes && !ferror(left) && !ferror(right));
    fclose(left);
    fclose(right);
    printf("Signed catalogue matches %s (%lu bytes)\n", mirror, bytes);
    return 0;
}

static int tools(const char *root, const char *version)
{
    static const char *const names[] = {
        "cc1.exe", "collect2.exe", "as.exe", "ld.exe", "crt2.o",
        "dllcrt2.o", "libgcc.a", "libwinpthread.a", "libatomic.a"
    };
    static const char *const overrides[] = {
        "COMPILER_PATH", "GCC_EXEC_PREFIX", "LIBRARY_PATH", "CPATH",
        "C_INCLUDE_PATH", "CPLUS_INCLUDE_PATH", "OBJC_INCLUDE_PATH",
        "INCLUDE", "LIB", "LIBPATH", "LMX_APP_DIR"
    };
    char directory[MAX_PATH], windows[MAX_PATH], expected[MAX_PATH * 3 + 32];
    char line[MAX_PATH * 2], file[MAX_PATH], *leaf;
    unsigned i, major, minor, patch;
    DWORD n;
    FILE *paths;
    printf("Compiler %s, installed at %s\n", __VERSION__, root);
    REQUIRE(sscanf(version, "%u.%u.%u", &major, &minor, &patch) == 3);
    REQUIRE(major == __GNUC__ && minor == __GNUC_MINOR__ && patch == __GNUC_PATCHLEVEL__);
    n = GetFullPathNameA(root, sizeof directory, directory, NULL);
    REQUIRE(n && n < sizeof directory && !_stricmp(directory, root));
    n = GetWindowsDirectoryA(windows, sizeof windows);
    REQUIRE(n && n < sizeof windows);
    sprintf(expected, "%s\\bin;%s\\system32;%s", directory, windows, windows);
    REQUIRE(getenv("PATH") && !_stricmp(getenv("PATH"), expected));
    for (i = 0; i < sizeof overrides / sizeof overrides[0]; ++i)
        REQUIRE(!getenv(overrides[i]));
    paths = fopen("paths.txt", "r");
    REQUIRE(paths);
    for (i = 0; i < sizeof names / sizeof names[0]; ++i) {
        DWORD attr;
        REQUIRE(fgets(line, sizeof line, paths));
        line[strcspn(line, "\r\n")] = 0;
        printf("%s -> %s\n", names[i], line);
        /* GCC 4.7.2 reports bare as and ld names. Only the installed bin
           may supply them, including when Windows searches cwd before PATH. */
        if (i < 4 && !strpbrk(line, "\\/:")) {
            char candidate[MAX_PATH + 32];
            const char *system[] = {"", "\\system", "\\system32"};
            unsigned j;
            REQUIRE(strlen(line) < 16);
            if (!strchr(line, '.')) strcat(line, ".exe");
            REQUIRE(!_stricmp(line, names[i]));
            REQUIRE(GetFileAttributesA(line) == INVALID_FILE_ATTRIBUTES);
            for (j = 0; j < sizeof system / sizeof system[0]; ++j) {
                sprintf(candidate, "%s%s\\%s", windows, system[j], line);
                REQUIRE(GetFileAttributesA(candidate) == INVALID_FILE_ATTRIBUTES);
            }
            sprintf(candidate, "%s\\bin\\%s", directory, line);
            strcpy(line, candidate);
        }
        n = GetFullPathNameA(line, sizeof file, file, &leaf);
        REQUIRE(n && n < sizeof file && leaf && !_stricmp(leaf, names[i]));
        REQUIRE(!_strnicmp(file, directory, strlen(directory)) && file[strlen(directory)] == '\\');
        attr = GetFileAttributesA(file);
        REQUIRE(attr != INVALID_FILE_ATTRIBUTES && !(attr & FILE_ATTRIBUTE_DIRECTORY));
    }
    REQUIRE(getc(paths) == EOF && !ferror(paths));
    fclose(paths);
    return 0;
}

int main(int argc, char **argv)
{
    REQUIRE(argc == 4);
    REQUIRE(!guest());
    REQUIRE(!same_catalogue(argv[2]));
    REQUIRE(!tools(argv[1], argv[3]));
    puts("PASS NT4 SP6a, catalogue, compiler and library paths");
    fflush(NULL);
    return 0;
}
