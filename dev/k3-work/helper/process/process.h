/* lmx-dev/libraries/process/process.h (helper, 26 December 2026): the prototypes of the C core (process.c) that the LMX package process.lm2 calls.
   The package's folder is on the include path of the compile (process.defines: default.include=./), so the generated C includes this file. */
#ifndef LMX_PROCESS_H
#define LMX_PROCESS_H
#include <stddef.h>

int lmx_command_call(size_t argc, const char *argv, size_t argv_len,
                     size_t envc, const char *env, size_t env_len,
                     size_t unsetc, const char *unset, size_t unset_len,
                     const char *folder, const char *input, size_t input_len, int has_input,
                     size_t timeout_ms, size_t limit,
                     int *status, int *code, char **out, size_t *out_len, char **err, size_t *err_len,
                     char *reason, size_t reason_cap);
void lmx_share_guard(const char *lock, const char *tmp);
int lmx_process_id(void);

#endif
