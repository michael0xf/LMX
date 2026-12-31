/* MicroPython embed port. Call lmx_register after mp_embed_init. */
#include "py/runtime.h"
#include "py/objstr.h"
#include "PYABI.H"
#include <string.h>

static mp_obj_t run(mp_obj_t document, mp_obj_t key, const long *replacement)
{
    size_t bytes, key_bytes;
    const char *src = mp_obj_str_get_data(document, &bytes);
    const char *name = mp_obj_str_get_data(key, &key_bytes);
    lmx_py_result r = {0};
    if (memchr(name, 0, key_bytes) ||
        !lmx_py_run(&r, src, bytes, name, replacement)) {
        lmx_py_clear(&r);
        mp_raise_ValueError(MP_ERROR_TEXT("invalid LMX document, key or integer"));
    }
    /* The VM may raise while copying the result into the GC heap. */
    nlr_buf_t nlr;
    if (nlr_push(&nlr) == 0) {
        mp_obj_t result = replacement ? mp_obj_new_str(r.data, r.size)
                                      : mp_obj_new_int(r.number);
        nlr_pop();
        lmx_py_clear(&r);
        return result;
    }
    lmx_py_clear(&r);
    nlr_raise(nlr.ret_val);
}

static mp_obj_t read_number(mp_obj_t doc, mp_obj_t key)
{
    return run(doc, key, NULL);
}
static MP_DEFINE_CONST_FUN_OBJ_2(read_obj, read_number);

static mp_obj_t write_number(mp_obj_t doc, mp_obj_t key, mp_obj_t number)
{
    long value = mp_obj_get_int(number);
    return run(doc, key, &value);
}
static MP_DEFINE_CONST_FUN_OBJ_3(write_obj, write_number);

void lmx_register(void)
{
    qstr name = qstr_from_str("lmx");
    mp_obj_t mod = mp_obj_new_module(name);
    mp_store_attr(mod, qstr_from_str("get_long"), MP_OBJ_FROM_PTR(&read_obj));
    mp_store_attr(mod, qstr_from_str("put_long"), MP_OBJ_FROM_PTR(&write_obj));
    mp_store_global(name, mod);
}
