// Package lmx embeds an LMX actor. Close each returned Value, then its Context.
// Copies of Context or Value share one handle and closing any copy closes it.
package lmx

/*
#cgo LDFLAGS: -llmx
#include <stdlib.h>
#include <lmx.h>
#include <lmx_loader.h>
*/
import "C"
import (
	"errors"
	"fmt"
	"strings"
	"sync"
	"unsafe"
)

type Kind int32

const (
	Null     Kind = C.LMX_NULL
	Boolean  Kind = C.LMX_BOOL
	Integer  Kind = C.LMX_INTEGER
	Real     Kind = C.LMX_REAL
	Text     Kind = C.LMX_TEXT
	Bytes    Kind = C.LMX_BYTES
	Struct   Kind = C.LMX_STRUCT
	Array    Kind = C.LMX_ARRAY
	Link     Kind = C.LMX_LINK
	Method   Kind = C.LMX_METHOD
	Resource Kind = C.LMX_RESOURCE
	Other    Kind = C.LMX_OTHER
)

type Error struct {
	Code    int
	Message string
}

func (e *Error) Error() string { return fmt.Sprintf("lmx (%d): %s", e.Code, e.Message) }

var ErrClosed = errors.New("lmx: closed handle")
var ErrForeign = errors.New("lmx: different context")
var ErrArgument = errors.New("lmx: invalid argument")
var ErrRange = errors.New("lmx: outside C long range")

type session struct {
	mu  sync.Mutex
	raw *C.lmx_ctx
}
type handle struct {
	s   *session
	raw *C.lmx_val
}
type Context struct{ s *session }
type Value struct{ h *handle }

func ABI() uint64 { return uint64(C.lmx_abi()) }
func Open() (*Context, error) {
	if ABI() != C.LMX_ABI_1 {
		return nil, errors.New("lmx: ABI 1 required")
	}
	raw := C.lmx_open(C.LMX_ABI_1)
	if raw == nil {
		return nil, errors.New("lmx: cannot open context")
	}
	return &Context{&session{raw: raw}}, nil
}
func (s *session) failure() *Error {
	return &Error{int(C.lmx_status(s.raw)), C.GoString(C.lmx_error(s.raw))}
}
func (s *session) check(rc C.int) error {
	if rc != C.LMX_OK {
		return s.failure()
	}
	return nil
}
func (s *session) own(p *C.lmx_val) (*Value, error) {
	if p == nil {
		return nil, s.failure()
	}
	return &Value{&handle{s, p}}, nil
}
func (c *Context) Close() error {
	if c == nil || c.s == nil {
		return nil
	}
	s := c.s
	s.mu.Lock()
	defer s.mu.Unlock()
	if s.raw == nil {
		return nil
	}
	if err := s.check(C.lmx_close(s.raw)); err != nil {
		return err
	}
	s.raw = nil
	return nil
}
func (v *Value) Close() error {
	if v == nil || v.h == nil {
		return nil
	}
	h := v.h
	h.s.mu.Lock()
	defer h.s.mu.Unlock()
	if h.raw != nil {
		C.lmx_release(h.raw)
		h.raw = nil
	}
	return nil
}

// Serialize a complete operation, including reading diagnostics or copying a view.
func locked[T any](s *session, f func(*session) (T, error)) (T, error) {
	var zero T
	if s == nil {
		return zero, ErrClosed
	}
	s.mu.Lock()
	defer s.mu.Unlock()
	if s.raw == nil {
		return zero, ErrClosed
	}
	return f(s)
}
func use[T any](v *Value, f func(*session, *C.lmx_val) (T, error)) (T, error) {
	var zero T
	if v == nil || v.h == nil {
		return zero, ErrClosed
	}
	return locked(v.h.s, func(s *session) (T, error) {
		if v.h.raw == nil {
			return zero, ErrClosed
		}
		return f(s, v.h.raw)
	})
}

// Call only under the owning session lock. No access to another session's raw pointer.
func (s *session) borrow(v *Value, optional bool) (*C.lmx_val, error) {
	if v == nil && optional {
		return nil, nil
	}
	if v == nil || v.h == nil {
		return nil, ErrArgument
	}
	if v.h.s != s {
		return nil, ErrForeign
	}
	if v.h.raw == nil {
		return nil, ErrClosed
	}
	return v.h.raw, nil
}
func (c *Context) LastError() error {
	_, err := locked(c.s, func(s *session) (int, error) {
		e := s.failure()
		if e.Code != 0 {
			return 0, e
		}
		return 0, nil
	})
	return err
}
func (c *Context) Diagnostic() (*Value, error) {
	return locked(c.s, func(s *session) (*Value, error) { return s.own(C.lmx_diagnostic(s.raw)) })
}
func (c *Context) Read(src string) (*Value, error) {
	return locked(c.s, func(s *session) (*Value, error) {
		p := C.CString(src)
		defer C.free(unsafe.Pointer(p))
		return s.own(C.lmx_read(s.raw, unsafe.Pointer(p), C.size_t(len(src))))
	})
}
func (c *Context) Message(src string) (*Value, error) {
	return locked(c.s, func(s *session) (*Value, error) {
		p := C.CString(src)
		defer C.free(unsafe.Pointer(p))
		return s.own(C.lmx_message(s.raw, unsafe.Pointer(p), C.size_t(len(src))))
	})
}

// Request copies the reply into a Go string and releases both native values.
func (c *Context) Request(src string) (string, error) {
	v, err := c.Message(src)
	if err != nil {
		return "", err
	}
	defer v.Close()
	return v.Dump()
}
func (c *Context) New(kind Kind) (*Value, error) {
	return locked(c.s, func(s *session) (*Value, error) { return s.own(C.lmx_new(s.raw, C.int(kind))) })
}
func (c *Context) Long(x int64) (*Value, error) {
	if int64(C.long(x)) != x {
		return nil, ErrRange
	}
	return locked(c.s, func(s *session) (*Value, error) { return s.own(C.lmx_long(s.raw, C.long(x))) })
}
func (c *Context) Double(x float64) (*Value, error) {
	return locked(c.s, func(s *session) (*Value, error) { return s.own(C.lmx_double(s.raw, C.double(x))) })
}
func flag(x bool) C.int {
	if x {
		return 1
	}
	return 0
}
func (c *Context) Bool(x bool) (*Value, error) {
	return locked(c.s, func(s *session) (*Value, error) { return s.own(C.lmx_bool(s.raw, flag(x))) })
}
func (c *Context) Text(x string) (*Value, error) {
	return locked(c.s, func(s *session) (*Value, error) {
		p := C.CString(x)
		defer C.free(unsafe.Pointer(p))
		return s.own(C.lmx_text(s.raw, p, C.size_t(len(x))))
	})
}
func (c *Context) Bytes(x []byte) (*Value, error) {
	return locked(c.s, func(s *session) (*Value, error) {
		p := C.CBytes(x)
		defer C.free(p)
		return s.own(C.lmx_bytes(s.raw, p, C.size_t(len(x))))
	})
}

func (v *Value) Write() (*Value, error) {
	return use(v, func(s *session, p *C.lmx_val) (*Value, error) { return s.own(C.lmx_write(p)) })
}
func (v *Value) Dump() (string, error) {
	w, err := v.Write()
	if err != nil {
		return "", err
	}
	defer w.Close()
	b, err := w.View()
	return string(b), err
}
func (v *Value) Kind() (Kind, error) {
	return use(v, func(s *session, p *C.lmx_val) (Kind, error) {
		var x C.int
		err := s.check(C.lmx_kind(p, &x))
		return Kind(x), err
	})
}
func (v *Value) Count() (uint, error) {
	return use(v, func(s *session, p *C.lmx_val) (uint, error) {
		var x C.size_t
		err := s.check(C.lmx_count(p, &x))
		return uint(x), err
	})
}
func (v *Value) At(i uint) (*Value, error) {
	return use(v, func(s *session, p *C.lmx_val) (*Value, error) { return s.own(C.lmx_at(p, C.size_t(i))) })
}
func (v *Value) Key(i uint) (*Value, error) {
	return use(v, func(s *session, p *C.lmx_val) (*Value, error) { return s.own(C.lmx_key(p, C.size_t(i))) })
}
func cstr(name string) (*C.char, error) {
	if strings.IndexByte(name, 0) >= 0 {
		return nil, ErrArgument
	}
	return C.CString(name), nil
}
func (v *Value) Get(key string) (*Value, error) {
	k, err := cstr(key)
	if err != nil {
		return nil, err
	}
	defer C.free(unsafe.Pointer(k))
	return use(v, func(s *session, p *C.lmx_val) (*Value, error) { return s.own(C.lmx_get(p, k)) })
}
func (v *Value) Nth(key string, occurrence uint) (*Value, error) {
	k := C.CString(key)
	defer C.free(unsafe.Pointer(k))
	return use(v, func(s *session, p *C.lmx_val) (*Value, error) {
		return s.own(C.lmx_nth(p, k, C.size_t(len(key)), C.size_t(occurrence)))
	})
}
func (v *Value) AsLong() (int64, error) {
	return use(v, func(s *session, p *C.lmx_val) (int64, error) {
		var x C.long
		err := s.check(C.lmx_as_long(p, &x))
		return int64(x), err
	})
}
func (v *Value) AsDouble() (float64, error) {
	return use(v, func(s *session, p *C.lmx_val) (float64, error) {
		var x C.double
		err := s.check(C.lmx_as_double(p, &x))
		return float64(x), err
	})
}

// View returns an independent copy, valid after edits or Close.
func (v *Value) View() ([]byte, error) {
	return use(v, func(s *session, p *C.lmx_val) ([]byte, error) {
		var bytes unsafe.Pointer
		var n C.size_t
		if err := s.check(C.lmx_view(p, &bytes, &n)); err != nil {
			return nil, err
		}
		if n > C.size_t(^uint(0)>>1) {
			return nil, errors.New("lmx: value too large for a Go slice")
		}
		return append([]byte{}, unsafe.Slice((*byte)(bytes), int(n))...), nil
	})
}
func (v *Value) PutLong(key string, x int64) error {
	if int64(C.long(x)) != x {
		return ErrRange
	}
	k, err := cstr(key)
	if err != nil {
		return err
	}
	defer C.free(unsafe.Pointer(k))
	_, err = use(v, func(s *session, p *C.lmx_val) (int, error) { return 0, s.check(C.lmx_put_long(p, k, C.long(x))) })
	return err
}
func (v *Value) Put(key string, x *Value) error { return v.edit(&key, x, false) }

// Append takes a nil key for an unnamed element.
func (v *Value) Append(key *string, x *Value) error { return v.edit(key, x, true) }
func (v *Value) edit(key *string, x *Value, add bool) error {
	var k *C.char
	var err error
	if key != nil {
		k, err = cstr(*key)
		if err != nil {
			return err
		}
		defer C.free(unsafe.Pointer(k))
	}
	_, err = use(v, func(s *session, p *C.lmx_val) (int, error) {
		a, err := s.borrow(x, false)
		if err != nil {
			return 0, err
		}
		if add {
			return 0, s.check(C.lmx_append(p, k, a))
		}
		return 0, s.check(C.lmx_put(p, k, a))
	})
	return err
}
func (v *Value) Erase(i uint) error {
	_, err := use(v, func(s *session, p *C.lmx_val) (int, error) { return 0, s.check(C.lmx_erase(p, C.size_t(i))) })
	return err
}
func (c *Context) Do(operation string, input, options *Value) (*Value, error) {
	op, err := cstr(operation)
	if err != nil {
		return nil, err
	}
	defer C.free(unsafe.Pointer(op))
	return locked(c.s, func(s *session) (*Value, error) {
		x, err := s.borrow(input, true)
		if err != nil {
			return nil, err
		}
		y, err := s.borrow(options, true)
		if err != nil {
			return nil, err
		}
		return s.own(C.lmx_do(s.raw, op, x, y))
	})
}
func (v *Value) Bind(name string) (*Value, error) {
	k, err := cstr(name)
	if err != nil {
		return nil, err
	}
	defer C.free(unsafe.Pointer(k))
	return use(v, func(s *session, p *C.lmx_val) (*Value, error) { return s.own(C.lmx_bind(p, k)) })
}
func (v *Value) Invoke(args []*Value, named *Value) (*Value, error) {
	return use(v, func(s *session, p *C.lmx_val) (*Value, error) {
		vals := make([]*C.lmx_val, len(args))
		var err error
		for i, x := range args {
			vals[i], err = s.borrow(x, false)
			if err != nil {
				return nil, err
			}
		}
		n, err := s.borrow(named, true)
		if err != nil {
			return nil, err
		}
		return s.own(C.lmx_invoke(p, C.size_t(len(vals)), unsafe.SliceData(vals), n))
	})
}

var loader sync.Mutex

func LoaderCheck() int { loader.Lock(); defer loader.Unlock(); return int(C.lmx_loader_check()) }

// LoaderList returns the required byte count including NUL and the loader status.
// Pass nil to measure, then read the local catalogue with online set to false.
func LoaderList(buffer []byte, folder *string, online, consent bool) (uint, int, error) {
	var path *C.char
	if folder != nil {
		p, err := cstr(*folder)
		if err != nil {
			return 0, 0, err
		}
		path = p
		defer C.free(unsafe.Pointer(path))
	}
	var data unsafe.Pointer
	if len(buffer) > 0 {
		data = unsafe.Pointer(unsafe.SliceData(buffer))
	}
	var required C.size_t
	loader.Lock()
	defer loader.Unlock()
	status := C.lmx_loader_list(path, flag(online), flag(consent), data, C.size_t(len(buffer)), &required)
	return uint(required), int(status), nil
}

// LoaderInstall returns the number of completed entries and the loader status.
func LoaderInstall(selection string, folder *string, online, consent bool) (uint, int, error) {
	s, err := cstr(selection)
	if err != nil {
		return 0, 0, err
	}
	defer C.free(unsafe.Pointer(s))
	var path *C.char
	if folder != nil {
		path, err = cstr(*folder)
		if err != nil {
			return 0, 0, err
		}
		defer C.free(unsafe.Pointer(path))
	}
	var completed C.size_t
	loader.Lock()
	defer loader.Unlock()
	status := C.lmx_loader_install(s, path, flag(online), flag(consent), &completed)
	return uint(completed), int(status), nil
}

func LoaderApply(action string, name, version, folder *string, online, consent bool) (int, error) {
	loader.Lock()
	defer loader.Unlock()
	var args [4]*C.char
	for i, arg := range []*string{&action, name, version, folder} {
		if arg != nil {
			p, err := cstr(*arg)
			if err != nil {
				return 0, err
			}
			args[i] = p
			defer C.free(unsafe.Pointer(p))
		}
	}
	return int(C.lmx_loader_apply(args[0], args[1], args[2], args[3], flag(online), flag(consent))), nil
}
