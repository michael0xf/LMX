-- LMX Embedded for LuaJIT. All indices and occurrences are zero-based.
local ffi = require("ffi")
ffi.cdef(require("lmx_abi"))

local M = { NULL=1, BOOL=2, INTEGER=3, REAL=4, TEXT=5, BYTES=6,
            STRUCT=7, ARRAY=8, LINK=9, METHOD=10, RESOURCE=11, OTHER=12 }
local Context, Value = {}, {}
Context.__index, Value.__index = Context, Value
local Error = { __tostring = function(e) return e.message end }

local function key(s)
    assert(type(s) == "string" and not s:find("\0", 1, true), "expected NUL-free string")
    return s
end
local function index(n)
    assert(type(n) == "number" and n == math.floor(n) and n >= 0
        and n <= (ffi.abi("64bit") and 9007199254740991 or 4294967295), "outside size_t range")
    return n
end
local function long(x)
    if type(x) == "number" then
        assert(x == math.floor(x) and math.abs(x) <= 9007199254740991,
               "expected exact integer, use int64_t for wider values")
    else
        assert(ffi.istype("int64_t", x) or ffi.istype("long", x), "expected C long")
    end
    if ffi.sizeof("long") == 4 then
        assert(x >= -2147483648 and x <= 2147483647, "outside C long range")
    end
    return x
end
local function ctx(c)
    return (assert(c.handle, "closed LMX context"))
end
local function ptr(c, v)
    assert(getmetatable(v) == Value and v.context == c, "expected value of this context")
    return (assert(c.live[v], "released LMX value"))
end
local function optional(c, v)
    if v ~= nil then return ptr(c, v) end
    return nil
end
local function check(c, code)
    if code ~= 0 then error(setmetatable({ code=code, message=c:error() }, Error), 2) end
end
local function owned(c, p)
    if p == nil then
        error(setmetatable({ code=c:status(), message=c:error() }, Error), 2)
    end
    local v = setmetatable({context=c}, Value)
    c.live[v] = p
    return v
end

-- A lexical owner avoids foreign calls from finalizers, including during VM shutdown.
function M.with_context(action, path)
    local lib = ffi.load((assert(path or os.getenv("LMX_LIBRARY"), "specify library path")))
    assert(lib.lmx_abi() == 1, "LMX ABI 1 required")
    local handle = lib.lmx_open(1)
    assert(handle ~= nil, "cannot open LMX")
    local c = setmetatable({ lib=lib, handle=handle, live={} }, Context)
    local ok, result = pcall(action, c)
    c:close()
    if not ok then error(result, 0) end
    return result
end

function Context:close()
    if self.handle == nil then return end
    for v, p in pairs(self.live) do
        self.lib.lmx_release(p)
        self.live[v] = nil
    end
    check(self, self.lib.lmx_close(self.handle))
    self.handle = nil
end
function Context:abi() return tonumber(self.lib.lmx_abi()) end
function Context:status() return self.lib.lmx_status(ctx(self)) end
function Context:error() return ffi.string(self.lib.lmx_error(ctx(self))) end
function Context:diagnostic() return owned(self, self.lib.lmx_diagnostic(ctx(self))) end
function Context:read(s) return owned(self, self.lib.lmx_read(ctx(self), s, #s)) end
function Context:message(s) return owned(self, self.lib.lmx_message(ctx(self), s, #s)) end
function Context:message_text(s)
    local reply = self:message(s)
    local ok, result = pcall(Value.dumps, reply)
    reply:release()
    if not ok then error(result, 0) end
    return result
end
function Context:create(kind) return owned(self, self.lib.lmx_new(ctx(self), kind)) end
function Context:integer(x) return owned(self, self.lib.lmx_long(ctx(self), long(x))) end
function Context:real(x) return owned(self, self.lib.lmx_double(ctx(self), x)) end
function Context:bool(x) return owned(self, self.lib.lmx_bool(ctx(self), x and 1 or 0)) end
function Context:text(s) return owned(self, self.lib.lmx_text(ctx(self), s, #s)) end
function Context:bytes(s) return owned(self, self.lib.lmx_bytes(ctx(self), s, #s)) end
function Context:operation(name, input, options)
    return owned(self, self.lib.lmx_do(ctx(self), key(name), optional(self, input), optional(self, options)))
end
function Context:loader_check() return self.lib.lmx_loader_check() end
function Context:loader_list(folder, online, consent)
    local path, n = folder and key(folder), ffi.new("size_t[1]")
    local rc = self.lib.lmx_loader_list(path, online == true and 1 or 0, consent == true and 1 or 0, nil, 0, n)
    assert(rc == 0 and n[0] > 0, "Cannot read module catalogue")
    local bytes = ffi.new("char[?]", tonumber(n[0]))
    assert(self.lib.lmx_loader_list(path, 0, 0, bytes, n[0], n) == 0, "Cannot retrieve module catalogue")
    return ffi.string(bytes, tonumber(n[0]) - 1)
end
function Context:loader_install(selection, folder, online, consent)
    local completed = ffi.new("size_t[1]")
    local rc = self.lib.lmx_loader_install(key(selection), folder and key(folder),
        online == true and 1 or 0, consent == true and 1 or 0, completed)
    return rc, tonumber(completed[0])
end
function Context:loader_apply(action, name, version, folder, online, consent)
    return self.lib.lmx_loader_apply(key(action), name and key(name), version and key(version),
        folder and key(folder), online == true and 1 or 0, consent == true and 1 or 0)
end

function Value:release()
    local c = self.context
    if c.live[self] ~= nil then
        c.lib.lmx_release(c.live[self])
        c.live[self] = nil
    end
end
function Value:write()
    local c = self.context
    return owned(c, c.lib.lmx_write(ptr(c, self)))
end
function Value:dumps()
    local text = self:write()
    local ok, result = pcall(Value.view, text)
    text:release()
    if not ok then error(result, 0) end
    return result
end
local function scalar(v, fn, typ)
    local c, out = v.context, ffi.new(typ)
    check(c, c.lib[fn](ptr(c, v), out))
    return out[0]
end
function Value:kind() return scalar(self, "lmx_kind", "int[1]") end
function Value:count() return tonumber(scalar(self, "lmx_count", "size_t[1]")) end
function Value:as_long() return scalar(self, "lmx_as_long", "long[1]") end
function Value:as_double() return scalar(self, "lmx_as_double", "double[1]") end
function Value:view()
    local c = self.context
    local data, n = ffi.new("const void *[1]"), ffi.new("size_t[1]")
    check(c, c.lib.lmx_view(ptr(c, self), data, n))
    return n[0] == 0 and "" or ffi.string(data[0], n[0])
end
function Value:at(i)
    local c = self.context
    return owned(c, c.lib.lmx_at(ptr(c, self), index(i)))
end
function Value:key(i)
    local c = self.context
    return owned(c, c.lib.lmx_key(ptr(c, self), index(i)))
end
function Value:get(k)
    local c = self.context
    return owned(c, c.lib.lmx_get(ptr(c, self), key(k)))
end
function Value:nth(k, i)
    local c = self.context
    return owned(c, c.lib.lmx_nth(ptr(c, self), key(k), #k, index(i)))
end
function Value:put_long(k, x)
    local c = self.context
    check(c, c.lib.lmx_put_long(ptr(c, self), key(k), long(x)))
end
function Value:put(k, x)
    local c = self.context
    check(c, c.lib.lmx_put(ptr(c, self), key(k), ptr(c, x)))
end
function Value:append(k, x)
    local c = self.context
    check(c, c.lib.lmx_append(ptr(c, self), k and key(k), ptr(c, x)))
end
function Value:erase(i)
    local c = self.context
    check(c, c.lib.lmx_erase(ptr(c, self), index(i)))
end
function Value:bind(name)
    local c = self.context
    return owned(c, c.lib.lmx_bind(ptr(c, self), key(name)))
end
function Value:invoke(args, named)
    local c, argv = self.context, nil
    local n = args and #args or 0
    if n > 0 then
        argv = ffi.new("lmx_val *[?]", n)
        for i=1,n do argv[i-1] = ptr(c, args[i]) end
    end
    return owned(c, c.lib.lmx_invoke(ptr(c, self), n, argv, optional(c, named)))
end
return M
