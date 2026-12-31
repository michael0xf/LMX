program CheckPas;
{$mode objfpc}{$H+}
uses ctypes, Lmx;

function RoundTrip(ctx: TLmxCtx): Boolean;
const
  source: RawByteString = 'count: 41'#10;
  sample: RawByteString = #$D1#$91#0#$D0#$B6;
var
  doc, field, buf: TLmxVal;
  n: clong;
  copy: RawByteString;
begin
  Result := False;
  doc := lmx_read(ctx, Pointer(source), Length(source));
  if doc = nil then Exit;
  try
    field := lmx_get(doc, 'count');
    if field = nil then Exit;
    try
      if lmx_as_long(field, n) <> LMX_OK then Exit;
    finally
      lmx_release(field);
    end;
    if lmx_put_long(doc, 'count', n + 1) <> LMX_OK then Exit;
    buf := lmx_write(doc);
    if buf = nil then Exit;
    try
      if not LmxCopy(buf, copy) then Exit;
    finally
      lmx_release(buf);
    end;
    if Pos('count: 42', copy) <> 1 then Exit;
    buf := lmx_bytes(ctx, Pointer(sample), Length(sample));
    if buf = nil then Exit;
    try
      Result := LmxCopy(buf, copy) and (copy = sample);
    finally
      lmx_release(buf);
    end;
  finally
    lmx_release(doc);
  end;
end;

var
  ctx: TLmxCtx;
  success: Boolean;
begin
  if lmx_abi <> LMX_ABI_1 then Halt(1);
  ctx := lmx_open(LMX_ABI_1);
  if ctx = nil then Halt(2);
  success := RoundTrip(ctx);
  if not success then WriteLn(lmx_error(ctx));
  if lmx_close(ctx) <> LMX_OK then Halt(3);
  if not success then Halt(4);
  WriteLn('Free Pascal ABI 1 OK, count: 42');
end.
