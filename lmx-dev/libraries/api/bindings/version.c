/* C90 client of the LMX embedding library. Give it the absolute path
 * of a trusted module. Loading native code requires the host's consent. */
#include "lmx.h"
#include <stdio.h>
#include <string.h>

int main(int argc, char **argv)
{
    static const char consent[] = "consent: true\n";
    lmx_ctx *ctx;
    lmx_val *path = NULL, *options = NULL, *owner = NULL;
    lmx_val *method = NULL, *result = NULL;
    long version;
    int rc = 1;

    if (argc != 2) {
        fputs("usage: version ABSOLUTE_PATH_TO_TRUSTED_SQLITE_MODULE\n", stderr);
        return 2;
    }
    if (lmx_abi() != LMX_ABI_1) return 2;
    ctx = lmx_open(LMX_ABI_1);
    if (!ctx) return 2;
    path = lmx_text(ctx, argv[1], strlen(argv[1]));
    if (!path) goto done;
    options = lmx_read(ctx, consent, sizeof consent - 1);
    if (!options) goto done;
    owner = lmx_do(ctx, "module.attach", path, options);
    if (!owner) goto done;
    method = lmx_bind(owner, "db.sql\\libversion_number");
    if (!method) goto done;
    result = lmx_invoke(method, 0, NULL, NULL);
    if (!result || lmx_as_long(result, &version) != LMX_OK) goto done;
    lmx_release(result);
    lmx_release(method);
    method = NULL;
    result = lmx_do(ctx, "module.detach", owner, NULL);
    if (!result) goto done;
    printf("%ld\n", version);
    rc = 0;

done:
    if (rc) fprintf(stderr, "%s\n", lmx_error(ctx));
    lmx_release(result);
    lmx_release(method);
    lmx_release(owner);
    lmx_release(options);
    lmx_release(path);
    if (lmx_close(ctx) != LMX_OK) return 3;
    return rc;
}
