/* Test an installed CPython runtime from a C host without a system Python SDK. */
#ifndef _WIN32
#define _POSIX_C_SOURCE 200809L
#endif
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifdef _WIN32
#include <windows.h>
#define ENV(k, v) _putenv_s(k, v)
#define SYM(k) GetProcAddress(lib, k)
#else
#include <dlfcn.h>
#define ENV(k, v) setenv(k, v, 1)
#define SYM(k) dlsym(lib, k)
#endif

int main(int argc, char **argv)
{
    const char *(*version)(void);
    void (*start)(void);
    int (*run)(const char *, void *);
    int (*finish)(void);
    int rc;
    if (argc != 5) return 2;
    if (ENV("PYTHONHOME", argv[2]) || ENV("LMX_EXPECTED_HOME", argv[2]) ||
        ENV("LMX_TEST_KIT", argv[4]) || ENV("PYTHONPATH", "") || ENV("PYTHONNOUSERSITE", "1") ||
        ENV("PYTHONDONTWRITEBYTECODE", "1")) return 3;
#ifdef _WIN32
    HMODULE lib = LoadLibraryExA(argv[1], NULL, LOAD_WITH_ALTERED_SEARCH_PATH);
    if (!lib) {
        fprintf(stderr, "LoadLibraryEx failed for %s (%lu)\n", argv[1], GetLastError());
        return 4;
    }
#else
    unsetenv("__PYVENV_LAUNCHER__");
    unsetenv("PYTHONEXECUTABLE");
    void *lib = dlopen(argv[1], RTLD_NOW | RTLD_GLOBAL);
    if (!lib) {
        fprintf(stderr, "%s\n", dlerror());
        return 4;
    }
#endif
    version = (const char *(*)(void))SYM("Py_GetVersion");
    start = (void (*)(void))SYM("Py_Initialize");
    run = (int (*)(const char *, void *))SYM("PyRun_SimpleStringFlags");
    finish = (int (*)(void))SYM("Py_FinalizeEx");
    if (!version || !start || !run || !finish) return 5;
    if (strncmp(version(), argv[3], strlen(argv[3])) || version()[strlen(argv[3])] != '.') {
        fprintf(stderr, "Unexpected embedded Python %s\n", version());
        return 6;
    }
    start();
    rc = run("import sys, os, math, json, ctypes\n"
             "from pathlib import Path\n"
             "home = Path(os.environ['LMX_EXPECTED_HOME']).resolve()\n"
             "assert home == Path(sys.base_prefix).resolve(), (sys.base_prefix, home)\n"
             "assert Path(json.__file__).resolve().is_relative_to(home), json.__file__\n"
             "assert json.loads('{\"n\":41}')['n'] + int(math.sqrt(1)) == 42\n"
             "kit = Path(os.environ['LMX_TEST_KIT']).resolve()\n"
             "sys.path.insert(0, str(kit))\n"
             "import lmx\n"
             "assert Path(lmx.__file__).resolve().parent == kit / 'lmx'\n"
             "with lmx.Context(os.environ['LMX_LIBRARY']) as ctx:\n"
             "    with ctx.read('pages: 41\\n') as doc:\n"
             "        doc['pages'] = doc['pages'] + 1\n"
             "        assert doc.dumps().strip() == 'pages: 42'\n"
             "        print('Embedded LMX', doc.dumps().strip())\n"
             "print('Embedded CPython', sys.version.split()[0], home, 'OK')\n", NULL);
    if (finish() != 0) return 7;
    return rc == 0 ? 0 : 8;
}
