unit Lmx;

{$mode objfpc}{$H+}
interface

uses ctypes;

const
  {$ifdef Windows}
  LmxLibrary = 'lmx.dll';
  {$else}
    {$ifdef Darwin}
    LmxLibrary = 'liblmx.dylib';
    {$else}
    LmxLibrary = 'liblmx.so';
    {$endif}
  {$endif}
  LMX_ABI_1 = 1;
  LMX_OK = 0;

type
  TLmxCtx = type Pointer;
  TLmxVal = type Pointer;
  PLmxVal = ^TLmxVal;

{ Use the target C widths, including long on Win64. Strings are UTF-8.
  Release each non-nil value once before closing its owning context. }
function lmx_abi: culong; cdecl; external LmxLibrary;
function lmx_open(abi: culong): TLmxCtx; cdecl; external LmxLibrary;
function lmx_close(c: TLmxCtx): cint; cdecl; external LmxLibrary;
function lmx_status(c: TLmxCtx): cint; cdecl; external LmxLibrary;
function lmx_error(c: TLmxCtx): PAnsiChar; cdecl; external LmxLibrary;
function lmx_diagnostic(c: TLmxCtx): TLmxVal; cdecl; external LmxLibrary;
procedure lmx_release(v: TLmxVal); cdecl; external LmxLibrary;
function lmx_message(c: TLmxCtx; p: Pointer; n: csize_t): TLmxVal; cdecl; external LmxLibrary;
function lmx_read(c: TLmxCtx; p: Pointer; n: csize_t): TLmxVal; cdecl; external LmxLibrary;
function lmx_write(v: TLmxVal): TLmxVal; cdecl; external LmxLibrary;
function lmx_kind(v: TLmxVal; out kind: cint): cint; cdecl; external LmxLibrary;
function lmx_count(v: TLmxVal; out n: csize_t): cint; cdecl; external LmxLibrary;
function lmx_at(v: TLmxVal; index: csize_t): TLmxVal; cdecl; external LmxLibrary;
function lmx_key(v: TLmxVal; index: csize_t): TLmxVal; cdecl; external LmxLibrary;
function lmx_get(v: TLmxVal; key: PAnsiChar): TLmxVal; cdecl; external LmxLibrary;
function lmx_nth(v: TLmxVal; key: PAnsiChar; bytes, occurrence: csize_t): TLmxVal; cdecl; external LmxLibrary;
function lmx_as_long(v: TLmxVal; out x: clong): cint; cdecl; external LmxLibrary;
function lmx_as_double(v: TLmxVal; out x: cdouble): cint; cdecl; external LmxLibrary;
function lmx_view(v: TLmxVal; out p: Pointer; out bytes: csize_t): cint; cdecl; external LmxLibrary;
function lmx_new(c: TLmxCtx; kind: cint): TLmxVal; cdecl; external LmxLibrary;
function lmx_long(c: TLmxCtx; x: clong): TLmxVal; cdecl; external LmxLibrary;
function lmx_double(c: TLmxCtx; x: cdouble): TLmxVal; cdecl; external LmxLibrary;
function lmx_bool(c: TLmxCtx; x: cint): TLmxVal; cdecl; external LmxLibrary;
function lmx_text(c: TLmxCtx; s: PAnsiChar; n: csize_t): TLmxVal; cdecl; external LmxLibrary;
function lmx_bytes(c: TLmxCtx; p: Pointer; n: csize_t): TLmxVal; cdecl; external LmxLibrary;
function lmx_put_long(v: TLmxVal; key: PAnsiChar; x: clong): cint; cdecl; external LmxLibrary;
function lmx_put(v: TLmxVal; key: PAnsiChar; value: TLmxVal): cint; cdecl; external LmxLibrary;
function lmx_append(v: TLmxVal; key: PAnsiChar; value: TLmxVal): cint; cdecl; external LmxLibrary;
function lmx_erase(v: TLmxVal; index: csize_t): cint; cdecl; external LmxLibrary;
function lmx_do(c: TLmxCtx; op: PAnsiChar; data, options: TLmxVal): TLmxVal; cdecl; external LmxLibrary;
function lmx_bind(owner: TLmxVal; name: PAnsiChar): TLmxVal; cdecl; external LmxLibrary;
function lmx_invoke(method: TLmxVal; argc: csize_t; argv: PLmxVal; named: TLmxVal): TLmxVal; cdecl; external LmxLibrary;
function lmx_loader_check: cint; cdecl; external LmxLibrary;
function lmx_loader_list(folder: PAnsiChar; online, consent: cint; buffer: Pointer; capacity: csize_t; out required: csize_t): cint; cdecl; external LmxLibrary;
function lmx_loader_install(selection, folder: PAnsiChar; online, consent: cint; out completed: csize_t): cint; cdecl; external LmxLibrary;
function lmx_loader_apply(action, name, version, folder: PAnsiChar; online, consent: cint): cint; cdecl; external LmxLibrary;

{ Copy a borrowed view before its owner is released. Preserve embedded NULs. }
function LmxCopy(v: TLmxVal; out data: RawByteString): Boolean;

implementation

function LmxCopy(v: TLmxVal; out data: RawByteString): Boolean;
var
  p: Pointer;
  n: csize_t;
begin
  data := '';
  Result := lmx_view(v, p, n) = LMX_OK;
  if not Result then Exit;
  if n > csize_t(High(SizeInt)) then Exit(False);
  if n <> 0 then SetString(data, PAnsiChar(p), SizeInt(n));
end;

end.
