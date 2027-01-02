//! ABI 1 declarations from lmx.h and lmx_loader.h. Keep C long distinct from size_t.
use std::ffi::{c_char, c_double, c_int, c_long, c_ulong, c_void};
pub type Ctx = *mut c_void;
pub type Val = *mut c_void;

#[link(name = "lmx")]
extern "C" {
    pub fn lmx_abi() -> c_ulong;
    pub fn lmx_open(abi: c_ulong) -> Ctx;
    pub fn lmx_close(c: Ctx) -> c_int;
    pub fn lmx_status(c: Ctx) -> c_int;
    pub fn lmx_error(c: Ctx) -> *const c_char;
    pub fn lmx_diagnostic(c: Ctx) -> Val;
    pub fn lmx_release(v: Val);
    pub fn lmx_message(c: Ctx, p: *const c_void, n: usize) -> Val;
    pub fn lmx_read(c: Ctx, p: *const c_void, n: usize) -> Val;
    pub fn lmx_write(v: Val) -> Val;
    pub fn lmx_kind(v: Val, kind: *mut c_int) -> c_int;
    pub fn lmx_count(v: Val, n: *mut usize) -> c_int;
    pub fn lmx_at(v: Val, i: usize) -> Val;
    pub fn lmx_key(v: Val, i: usize) -> Val;
    pub fn lmx_get(v: Val, k: *const c_char) -> Val;
    pub fn lmx_nth(v: Val, k: *const c_char, n: usize, i: usize) -> Val;
    pub fn lmx_as_long(v: Val, x: *mut c_long) -> c_int;
    pub fn lmx_as_double(v: Val, x: *mut c_double) -> c_int;
    pub fn lmx_view(v: Val, p: *mut *const c_void, n: *mut usize) -> c_int;
    pub fn lmx_new(c: Ctx, kind: c_int) -> Val;
    pub fn lmx_long(c: Ctx, x: c_long) -> Val;
    pub fn lmx_double(c: Ctx, x: c_double) -> Val;
    pub fn lmx_bool(c: Ctx, x: c_int) -> Val;
    pub fn lmx_text(c: Ctx, s: *const c_char, n: usize) -> Val;
    pub fn lmx_bytes(c: Ctx, p: *const c_void, n: usize) -> Val;
    pub fn lmx_put_long(v: Val, k: *const c_char, x: c_long) -> c_int;
    pub fn lmx_put(v: Val, k: *const c_char, x: Val) -> c_int;
    pub fn lmx_append(v: Val, k: *const c_char, x: Val) -> c_int;
    pub fn lmx_erase(v: Val, i: usize) -> c_int;
    pub fn lmx_do(c: Ctx, op: *const c_char, input: Val, options: Val) -> Val;
    pub fn lmx_bind(v: Val, name: *const c_char) -> Val;
    pub fn lmx_invoke(v: Val, argc: usize, argv: *const Val, named: Val) -> Val;
    pub fn lmx_loader_check() -> c_int;
    pub fn lmx_loader_list(
        folder: *const c_char,
        online: c_int,
        consent: c_int,
        buffer: *mut c_void,
        capacity: usize,
        required: *mut usize,
    ) -> c_int;
    pub fn lmx_loader_install(
        selection: *const c_char,
        folder: *const c_char,
        online: c_int,
        consent: c_int,
        completed: *mut usize,
    ) -> c_int;
    pub fn lmx_loader_apply(
        action: *const c_char,
        name: *const c_char,
        version: *const c_char,
        folder: *const c_char,
        online: c_int,
        consent: c_int,
    ) -> c_int;
}
