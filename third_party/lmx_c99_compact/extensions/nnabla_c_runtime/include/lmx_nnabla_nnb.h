/* LMX checked entry for Sony NNabla C Runtime v1.38.0. */
#ifndef LMX_NNABLA_NNB_H
#define LMX_NNABLA_NNB_H
#include <stddef.h>
#include <nnablart/runtime.h>
#ifdef __cplusplus
extern "C" {
#endif
/* These checks cover the NNB container, records, storage and indices.
 * Operator-specific shape/parameter validity remains the model producer's
 * responsibility; this is not a sandbox for untrusted neural-network files.
 * The image must use the target's NNabla bitfield/float ABI and be 4-byte aligned.
 * Context borrows the entire writable image; retain it unchanged until free.
 * No allocation, copy or ownership transfer occurs in validate_nnb.
 * initialize_nnb first validates, then calls rt_initialize_context. On any
 * init failure the allocated context remains owned by caller and must be freed.
 * Allocator hooks are process-global; configure them before creating contexts.
 */
typedef enum {
 LMX_NNABLA_NNB_OK = 0,
 LMX_NNABLA_NNB_INVALID = -1200,
 LMX_NNABLA_NNB_ALIGNMENT = -1201,
 LMX_NNABLA_NNB_ABI = -1202,
 LMX_NNABLA_NNB_UNSUPPORTED_FUNCTION = -1203
} lmx_nnabla_nnb_status;
int lmx_nnabla_validate_nnb(const void *data, size_t size);
int lmx_nnabla_initialize_nnb(rt_context_pointer context, void *data, size_t size);
#ifdef __cplusplus
}
#endif
#endif
