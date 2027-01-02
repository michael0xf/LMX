module LMX

using Libdl: dlopen, dlsym, dlclose
include("abi.jl")

@enum Kind::Int32 NULL=1 BOOL INTEGER REAL TEXT BYTES STRUCT ARRAY LINK METHOD RESOURCE OTHER

struct LmxError <: Exception
    code::Cint
    description::String
end
Base.showerror(io::IO, e::LmxError) = print(io, "LMX ", e.code, " ", e.description)

mutable struct Context
    lib::Ptr{Cvoid}
    handle::Ptr{Cvoid}
    live::IdDict{Any, Ptr{Cvoid}}
end
mutable struct Value
    context::Context
end

function handle(c::Context)
    c.handle == C_NULL && throw(ArgumentError("closed LMX context"))
    return c.handle
end
function ref(c::Context, v::Value)
    return get(c.live, v) do
        throw(ArgumentError("released or foreign LMX value"))
    end
end
ref(v::Value) = ref(v.context, v)
optional(c::Context, ::Nothing) = C_NULL
optional(c::Context, v::Value) = ref(c, v)

"""Call f with a private context and release all outstanding values on return."""
function with_context(f, path::AbstractString=ENV["LMX_LIBRARY"])
    lib = dlopen(path)
    context = try
        lmx_abi(lib) == 1 || throw(ArgumentError("LMX ABI 1 required"))
        live = IdDict{Any, Ptr{Cvoid}}()
        p = lmx_open(lib, 1)
        p == C_NULL && throw(LmxError(9, "Cannot open LMX"))
        Context(lib, p, live)
    catch
        dlclose(lib)
        rethrow()
    end
    try
        return f(context)
    finally
        close(context)
    end
end

function close(c::Context)
    c.handle == C_NULL && return
    for p in values(c.live)
        lmx_release(c.lib, p)
    end
    empty!(c.live)
    check(c, lmx_close(c.lib, c.handle))
    c.handle = C_NULL
    dlclose(c.lib)
    c.lib = C_NULL
    return nothing
end

function release(v::Value)
    p = pop!(v.context.live, v, C_NULL)
    p != C_NULL && lmx_release(v.context.lib, p)
    return nothing
end

abi(c::Context) = (handle(c); lmx_abi(c.lib))
status(c::Context) = lmx_status(c.lib, handle(c))
error_text(c::Context) = unsafe_string(lmx_error(c.lib, handle(c)))
function check(c::Context, rc)
    !iszero(rc) && throw(LmxError(rc, error_text(c)))
    return nothing
end
function own(c::Context, p::Ptr{Cvoid})
    p == C_NULL && throw(LmxError(status(c), error_text(c)))
    v = Value(c)
    c.live[v] = p
    return v
end

diagnostic(c::Context) = own(c, lmx_diagnostic(c.lib, handle(c)))
read(c::Context, s::String) = own(c, lmx_read(c.lib, handle(c), s, sizeof(s)))
message(c::Context, s::String) = own(c, lmx_message(c.lib, handle(c), s, sizeof(s)))
function message_text(c::Context, s::String)
    reply = message(c, s)
    try
        return dumps(reply)
    finally
        release(reply)
    end
end
create(c::Context, k::Kind) = own(c, lmx_new(c.lib, handle(c), Cint(k)))
integer(c::Context, n::Integer) = own(c, lmx_long(c.lib, handle(c), Clong(n)))
real(c::Context, x::Real) = own(c, lmx_double(c.lib, handle(c), Cdouble(x)))
bool(c::Context, b::Bool) = own(c, lmx_bool(c.lib, handle(c), Cint(b)))
text(c::Context, s::String) = own(c, lmx_text(c.lib, handle(c), s, sizeof(s)))
bytes(c::Context, data::Vector{UInt8}) = own(c, lmx_bytes(c.lib, handle(c), data, length(data)))
operation(c::Context, name::String, input=nothing, options=nothing) =
    own(c, lmx_do(c.lib, handle(c), name, optional(c, input), optional(c, options)))

function scalar(v::Value, f, ::Type{T}) where T
    out = Ref{T}()
    check(v.context, f(v.context.lib, ref(v), out))
    return out[]
end
kind(v::Value) = Kind(scalar(v, lmx_kind, Cint))
count(v::Value) = Int(scalar(v, lmx_count, Csize_t))
as_long(v::Value) = scalar(v, lmx_as_long, Clong)
as_double(v::Value) = scalar(v, lmx_as_double, Cdouble)
function view(v::Value)
    p, n = Ref{Ptr{UInt8}}(), Ref{Csize_t}()
    check(v.context, lmx_view(v.context.lib, ref(v), p, n))
    iszero(n[]) && return UInt8[]
    return copy(unsafe_wrap(Vector{UInt8}, p[], Int(n[]); own=false))
end
write(v::Value) = own(v.context, lmx_write(v.context.lib, ref(v)))
function dumps(v::Value)
    s = write(v)
    try
        return String(view(s))
    finally
        release(s)
    end
end

# Positions and occurrence numbers follow the C ABI, starting at zero.
at(v::Value, i::Integer) = own(v.context, lmx_at(v.context.lib, ref(v), Csize_t(i)))
key(v::Value, i::Integer) = own(v.context, lmx_key(v.context.lib, ref(v), Csize_t(i)))
lookup(v::Value, k::String) = own(v.context, lmx_get(v.context.lib, ref(v), k))
nth(v::Value, k::String, i::Integer) =
    own(v.context, lmx_nth(v.context.lib, ref(v), k, sizeof(k), Csize_t(i)))
put_long!(v::Value, k::String, n::Integer) =
    check(v.context, lmx_put_long(v.context.lib, ref(v), k, Clong(n)))
put!(v::Value, k::String, x::Value) =
    check(v.context, lmx_put(v.context.lib, ref(v), k, ref(v.context, x)))
cstr(s::String) = s
cstr(::Nothing) = C_NULL
append!(v::Value, k, x::Value) =
    check(v.context, lmx_append(v.context.lib, ref(v), cstr(k), ref(v.context, x)))
erase!(v::Value, i::Integer) = check(v.context, lmx_erase(v.context.lib, ref(v), Csize_t(i)))
bind(v::Value, name::String) = own(v.context, lmx_bind(v.context.lib, ref(v), name))
function invoke(v::Value, args::AbstractVector{Value}=Value[], named=nothing)
    c = v.context
    argv = Ptr{Cvoid}[ref(c, a) for a in args]
    return own(c, lmx_invoke(c.lib, ref(v), length(argv), isempty(argv) ? C_NULL : argv, optional(c, named)))
end

loader_check(c::Context) = (handle(c); lmx_loader_check(c.lib))
function loader_list(c::Context; folder=nothing, online::Bool=false, consent::Bool=false)
    handle(c)
    n = Ref{Csize_t}(0)
    rc = lmx_loader_list(c.lib, cstr(folder), Cint(online), Cint(consent), C_NULL, 0, n)
    iszero(rc) && n[] > 0 || throw(LmxError(14, "Cannot read module catalogue"))
    buffer = Vector{UInt8}(undef, n[])
    rc = lmx_loader_list(c.lib, cstr(folder), 0, 0, buffer, length(buffer), n)
    iszero(rc) || throw(LmxError(14, "Cannot retrieve module catalogue"))
    return String(resize!(buffer, Int(n[]) - 1))
end
function loader_install(c::Context, selection::String; folder=nothing, online::Bool=false, consent::Bool=false)
    handle(c)
    completed = Ref{Csize_t}(0)
    rc = lmx_loader_install(c.lib, selection, cstr(folder), Cint(online), Cint(consent), completed)
    return (status=rc, completed=Int(completed[]))
end
function loader_apply(c::Context, action::String; name=nothing, version=nothing,
                      folder=nothing, online::Bool=false, consent::Bool=false)
    handle(c)
    return lmx_loader_apply(c.lib, action, cstr(name), cstr(version), cstr(folder), Cint(online), Cint(consent))
end

end # module
