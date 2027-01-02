// This statically linked WASI reactor is both executable and module.
// Its loader supplies the absolute module path as argv[0].
#include <wasi/api.h>
#include <limits.h>
#include <string.h>

WAI_NOINLINE int WAI_PREFIX(getExecutablePath)(char *out, int capacity, int *dirname_length)
{
    __wasi_size_t count, size;
    if (__wasi_args_sizes_get(&count, &size) || !count || !size ||
        count > SIZE_MAX / sizeof(uint8_t *) || size > INT_MAX) return -1;
    uint8_t **args = WAI_MALLOC(count * sizeof(*args));
    uint8_t *data = WAI_MALLOC(size);
    int length = -1;
    if (args && data && !__wasi_args_get(args, data) && args[0][0]) {
        const char *path = (const char *)args[0];
        length = (int)strlen(path);
        if (out && length <= capacity) {
            int i = length;
            memcpy(out, path, length);
            while (i && path[i-1] != '/' && path[i-1] != '\\') --i;
            if (dirname_length) *dirname_length = i ? i - 1 : 0;
        }
    }
    WAI_FREE(data);
    WAI_FREE(args);
    return length;
}

WAI_NOINLINE int WAI_PREFIX(getModulePath)(char *out, int capacity, int *dirname_length)
{
    return WAI_PREFIX(getExecutablePath)(out, capacity, dirname_length);
}
