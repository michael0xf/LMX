//! One actor per Context. Handles cannot escape their context or cross
//! threads. Separate threads may open their own independent contexts.
mod ffi;
use std::ffi::{c_char, c_int, c_long, c_ulong, CStr, CString};
use std::ptr::{null, null_mut};
use std::sync::Mutex;

pub const ABI_1: c_ulong = 1;

#[repr(i32)]
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum Kind {
    Null = 1,
    Bool,
    Integer,
    Real,
    Text,
    Bytes,
    Struct,
    Array,
    Link,
    Method,
    Resource,
    Other,
}

#[derive(Debug)]
pub struct Error {
    pub code: c_int,
    pub message: String,
}
impl Error {
    fn new(code: c_int, message: &str) -> Self {
        Self {
            code,
            message: message.into(),
        }
    }
}
impl std::fmt::Display for Error {
    fn fmt(&self, f: &mut std::fmt::Formatter<'_>) -> std::fmt::Result {
        write!(f, "LMX {}: {}", self.code, self.message)
    }
}
impl std::error::Error for Error {}
pub type Result<T> = std::result::Result<T, Error>;

fn name(s: &str) -> Result<CString> {
    CString::new(s).map_err(|_| Error::new(18, "embedded NUL in C string"))
}
fn optional(s: &Option<CString>) -> *const c_char {
    s.as_ref().map_or(null(), |text| text.as_ptr())
}
pub fn abi() -> c_ulong {
    unsafe { ffi::lmx_abi() }
}

#[derive(Debug)]
pub struct Context {
    ptr: ffi::Ctx,
}
#[derive(Debug)]
pub struct Value<'a> {
    ctx: &'a Context,
    ptr: ffi::Val,
}

impl Context {
    pub fn open() -> Result<Self> {
        if abi() != ABI_1 {
            return Err(Error::new(18, "ABI 1 required"));
        }
        let ptr = unsafe { ffi::lmx_open(ABI_1) };
        if ptr.is_null() {
            return Err(Error::new(9, "cannot open LMX context"));
        }
        Ok(Self { ptr })
    }
    /// An unfinished shutdown returns the still-owned context for a retry.
    pub fn try_close(mut self) -> std::result::Result<(), (Self, Error)> {
        let rc = unsafe { ffi::lmx_close(self.ptr) };
        if rc != 0 {
            let e = self.last_error();
            return Err((self, e));
        }
        self.ptr = null_mut();
        Ok(())
    }
    pub fn last_error(&self) -> Error {
        unsafe {
            let code = ffi::lmx_status(self.ptr);
            let p = ffi::lmx_error(self.ptr);
            let message = if p.is_null() {
                String::new()
            } else {
                CStr::from_ptr(p).to_string_lossy().into_owned()
            };
            Error { code, message }
        }
    }
    fn check(&self, rc: c_int) -> Result<()> {
        if rc == 0 {
            Ok(())
        } else {
            Err(self.last_error())
        }
    }
    fn own(&self, ptr: ffi::Val) -> Result<Value<'_>> {
        if ptr.is_null() {
            Err(self.last_error())
        } else {
            Ok(Value { ctx: self, ptr })
        }
    }
    fn borrow(&self, v: Option<&Value<'_>>) -> Result<ffi::Val> {
        match v {
            None => Ok(null_mut()),
            Some(v) if v.ctx.ptr == self.ptr => Ok(v.ptr),
            _ => Err(Error::new(15, "different context")),
        }
    }
    pub fn diagnostic(&self) -> Result<Value<'_>> {
        self.own(unsafe { ffi::lmx_diagnostic(self.ptr) })
    }
    pub fn read(&self, s: &str) -> Result<Value<'_>> {
        self.own(unsafe { ffi::lmx_read(self.ptr, s.as_ptr().cast(), s.len()) })
    }
    pub fn message(&self, s: &str) -> Result<Value<'_>> {
        self.own(unsafe { ffi::lmx_message(self.ptr, s.as_ptr().cast(), s.len()) })
    }
    pub fn request(&self, s: &str) -> Result<String> {
        self.message(s)?.dump()
    }
    pub fn new_value(&self, kind: Kind) -> Result<Value<'_>> {
        self.own(unsafe { ffi::lmx_new(self.ptr, kind as c_int) })
    }
    pub fn long(&self, x: c_long) -> Result<Value<'_>> {
        self.own(unsafe { ffi::lmx_long(self.ptr, x) })
    }
    pub fn double(&self, x: f64) -> Result<Value<'_>> {
        self.own(unsafe { ffi::lmx_double(self.ptr, x) })
    }
    pub fn boolean(&self, x: bool) -> Result<Value<'_>> {
        self.own(unsafe { ffi::lmx_bool(self.ptr, x.into()) })
    }
    pub fn text(&self, x: &str) -> Result<Value<'_>> {
        self.own(unsafe { ffi::lmx_text(self.ptr, x.as_ptr().cast(), x.len()) })
    }
    pub fn bytes(&self, x: &[u8]) -> Result<Value<'_>> {
        self.own(unsafe { ffi::lmx_bytes(self.ptr, x.as_ptr().cast(), x.len()) })
    }
    pub fn call(
        &self,
        op: &str,
        input: Option<&Value<'_>>,
        options: Option<&Value<'_>>,
    ) -> Result<Value<'_>> {
        let op = name(op)?;
        self.own(unsafe {
            ffi::lmx_do(
                self.ptr,
                op.as_ptr(),
                self.borrow(input)?,
                self.borrow(options)?,
            )
        })
    }
}
impl Drop for Context {
    fn drop(&mut self) {
        if !self.ptr.is_null() {
            unsafe {
                ffi::lmx_close(self.ptr);
            }
        }
    }
}
impl Drop for Value<'_> {
    fn drop(&mut self) {
        unsafe { ffi::lmx_release(self.ptr) }
    }
}

impl<'a> Value<'a> {
    pub fn write(&self) -> Result<Self> {
        self.ctx.own(unsafe { ffi::lmx_write(self.ptr) })
    }
    pub fn dump(&self) -> Result<String> {
        String::from_utf8(self.write()?.view()?).map_err(|_| Error::new(13, "invalid UTF-8"))
    }
    pub fn kind(&self) -> Result<Kind> {
        let mut n = 0;
        self.ctx.check(unsafe { ffi::lmx_kind(self.ptr, &mut n) })?;
        use Kind::*;
        Ok(match n {
            1 => Null,
            2 => Bool,
            3 => Integer,
            4 => Real,
            5 => Text,
            6 => Bytes,
            7 => Struct,
            8 => Array,
            9 => Link,
            10 => Method,
            11 => Resource,
            _ => Other,
        })
    }
    pub fn count(&self) -> Result<usize> {
        let mut n = 0;
        self.ctx
            .check(unsafe { ffi::lmx_count(self.ptr, &mut n) })?;
        Ok(n)
    }
    pub fn at(&self, i: usize) -> Result<Self> {
        self.ctx.own(unsafe { ffi::lmx_at(self.ptr, i) })
    }
    pub fn key(&self, i: usize) -> Result<Self> {
        self.ctx.own(unsafe { ffi::lmx_key(self.ptr, i) })
    }
    pub fn get(&self, key: &str) -> Result<Self> {
        let k = name(key)?;
        self.ctx.own(unsafe { ffi::lmx_get(self.ptr, k.as_ptr()) })
    }
    pub fn nth(&self, key: &str, index: usize) -> Result<Self> {
        self.ctx
            .own(unsafe { ffi::lmx_nth(self.ptr, key.as_ptr().cast(), key.len(), index) })
    }
    pub fn as_long(&self) -> Result<c_long> {
        let mut n = 0;
        self.ctx
            .check(unsafe { ffi::lmx_as_long(self.ptr, &mut n) })?;
        Ok(n)
    }
    pub fn as_double(&self) -> Result<f64> {
        let mut x = 0.;
        self.ctx
            .check(unsafe { ffi::lmx_as_double(self.ptr, &mut x) })?;
        Ok(x)
    }
    /// Copy before another field handle can invalidate a view by editing the document.
    pub fn view(&self) -> Result<Vec<u8>> {
        let mut p = null();
        let mut n = 0;
        self.ctx
            .check(unsafe { ffi::lmx_view(self.ptr, &mut p, &mut n) })?;
        if n == 0 {
            return Ok(vec![]);
        }
        if p.is_null() || n > isize::MAX as usize {
            return Err(Error::new(3, "invalid buffer"));
        }
        Ok(unsafe { std::slice::from_raw_parts(p.cast::<u8>(), n) }.to_vec())
    }
    pub fn put_long(&self, key: &str, x: c_long) -> Result<()> {
        let k = name(key)?;
        self.ctx
            .check(unsafe { ffi::lmx_put_long(self.ptr, k.as_ptr(), x) })
    }
    pub fn put(&self, key: &str, x: &Value<'_>) -> Result<()> {
        let k = name(key)?;
        self.ctx
            .check(unsafe { ffi::lmx_put(self.ptr, k.as_ptr(), self.ctx.borrow(Some(x))?) })
    }
    pub fn append(&self, key: Option<&str>, x: &Value<'_>) -> Result<()> {
        let k = key.map(name).transpose()?;
        self.ctx
            .check(unsafe { ffi::lmx_append(self.ptr, optional(&k), self.ctx.borrow(Some(x))?) })
    }
    pub fn erase(&self, index: usize) -> Result<()> {
        self.ctx.check(unsafe { ffi::lmx_erase(self.ptr, index) })
    }
    pub fn bind(&self, method: &str) -> Result<Self> {
        let m = name(method)?;
        self.ctx.own(unsafe { ffi::lmx_bind(self.ptr, m.as_ptr()) })
    }
    pub fn invoke(&self, args: &[&Value<'_>], named: Option<&Value<'_>>) -> Result<Self> {
        let a = args
            .iter()
            .map(|&v| self.ctx.borrow(Some(v)))
            .collect::<Result<Vec<_>>>()?;
        let ptr = if a.is_empty() { null() } else { a.as_ptr() };
        self.ctx
            .own(unsafe { ffi::lmx_invoke(self.ptr, a.len(), ptr, self.ctx.borrow(named)?) })
    }
}

static LOADER: Mutex<()> = Mutex::new(());
pub fn loader_check() -> c_int {
    let _guard = LOADER.lock().unwrap_or_else(|e| e.into_inner());
    unsafe { ffi::lmx_loader_check() }
}
/// Return the status and required bytes including NUL. Pass an empty slice to measure.
pub fn loader_list(
    buffer: &mut [u8],
    folder: Option<&str>,
    online: bool,
    consent: bool,
) -> Result<(c_int, usize)> {
    let f = folder.map(name).transpose()?;
    let ptr = if buffer.is_empty() {
        null_mut()
    } else {
        buffer.as_mut_ptr().cast()
    };
    let mut required = 0;
    let _guard = LOADER.lock().unwrap_or_else(|e| e.into_inner());
    let status = unsafe {
        ffi::lmx_loader_list(
            optional(&f),
            online.into(),
            consent.into(),
            ptr,
            buffer.len(),
            &mut required,
        )
    };
    Ok((status, required))
}
/// Return the status and completed count, including partial success on error.
pub fn loader_install(
    selection: &str,
    folder: Option<&str>,
    online: bool,
    consent: bool,
) -> Result<(c_int, usize)> {
    let s = name(selection)?;
    let f = folder.map(name).transpose()?;
    let mut completed = 0;
    let _guard = LOADER.lock().unwrap_or_else(|e| e.into_inner());
    let status = unsafe {
        ffi::lmx_loader_install(
            s.as_ptr(),
            optional(&f),
            online.into(),
            consent.into(),
            &mut completed,
        )
    };
    Ok((status, completed))
}
pub fn loader_apply(
    action: &str,
    package: Option<&str>,
    version: Option<&str>,
    folder: Option<&str>,
    online: bool,
    consent: bool,
) -> Result<c_int> {
    let a = name(action)?;
    let n = package.map(name).transpose()?;
    let v = version.map(name).transpose()?;
    let f = folder.map(name).transpose()?;
    let _guard = LOADER.lock().unwrap_or_else(|e| e.into_inner());
    Ok(unsafe {
        ffi::lmx_loader_apply(
            a.as_ptr(),
            optional(&n),
            optional(&v),
            optional(&f),
            online.into(),
            consent.into(),
        )
    })
}

#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn document_and_mail() -> Result<()> {
        let c = Context::open()?;
        {
            let d = c.read("count: 0\n")?;
            d.put_long("count", d.get("count")?.as_long()? + 1)?;
            assert_eq!(d.dump()?, "count: 1");
            d.append(Some("item"), &c.text("Привет")?)?;
            assert_eq!(d.nth("item", 0)?.view()?, "Привет".as_bytes());
            assert_eq!(d.at(1)?.kind()?, Kind::Struct);
            assert_eq!(d.key(1)?.view()?, b"item");
            d.erase(1)?;
            assert_eq!(d.count()?, 1);
            let o = c.new_value(Kind::Struct)?;
            o.put("enabled", &c.boolean(true)?)?;
            assert_eq!(c.double(1.25)?.as_double()?, 1.25);
            assert_eq!(c.bytes(b"a\0b")?.view()?, b"a\0b");
            assert!(o.bind("absent").is_err());
            assert!(o.invoke(&[&c.long(3)?], None).is_err());
            assert!(c.call("missing", Some(&o), None).is_err());
            assert_ne!(c.last_error().code, 0);
            assert!(c.diagnostic()?.dump()?.contains("code"));
            let reply = c.request(concat!(
                "message:\n    id: \"rust-1\"\n    limit: 7200000\n",
                "    expression:\n        invoke:\n            method: \"tools/list\"\n",
            ))?;
            assert!(reply.contains("rust-1") && reply.contains("catalogue"));
        }
        c.try_close().map_err(|(_, e)| e)?;
        assert_eq!(loader_check(), 0);
        Ok(())
    }
}
