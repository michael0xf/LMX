/* Shared ABI 1 client, also used by JNI. */
#include "../../../lmx-dev/libraries/install/compact/client.c"

#ifndef LMX_COMPACT_JNI
int main(int argc, char **argv)
{
    return lmx_compact_run(argc, argv);
}
#endif
