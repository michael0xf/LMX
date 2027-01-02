using System.Runtime.InteropServices;
using System.Text;

namespace Lmx;

public enum Kind
{
    Null = 1, Bool, Integer, Real, Text, Bytes, Struct, Array, Link, Method, Resource, Other
}

public enum Status
{
    Ok, NotFound, Type, Range, Parse, Ambiguous, Stale, Busy, Limit, Memory, Context,
    Denied, Unavailable, Format, IO, Foreign, Cancelled, UnknownOutcome, Argument, Conflict
}

public sealed class LmxException : Exception
{
    public Status Code { get; }
    internal LmxException(int code, string message) : base(message) { Code = (Status)code; }
}

/// <summary>One serial, reusable actor context. Dispose releases all its remaining values.</summary>
public sealed class Context : IDisposable
{
    private static readonly UTF8Encoding Utf8 = new(false, true);
    private static readonly object Loader = new();
    private readonly HashSet<Value> owned = new();
    private nint context;

    public static ulong Abi => Native.lmx_abi().Value;

    public Context()
    {
        if (Abi != 1) throw new InvalidOperationException("LMX ABI 1 required");
        context = Native.lmx_open(new CULong(1u));
        if (context == 0) throw new InvalidOperationException("Cannot open LMX context");
    }

    private static byte[] CString(string s)
    {
        ArgumentNullException.ThrowIfNull(s);
        if (s.Contains('\0')) throw new ArgumentException("NUL in a C string", nameof(s));
        return Utf8.GetBytes(s + "\0");
    }

    private static byte[]? Optional(string? s) => s == null ? null : CString(s);
    private static CLong Long(long n) => new(checked((nint)n));

    private T Run<T>(Func<nint, T> call)
    {
        lock (owned)
        {
            ObjectDisposedException.ThrowIf(context == 0, this);
            return call(context);
        }
    }

    private void Check(int rc)
    {
        if (rc != 0) throw new LmxException(rc, Error);
    }

    private Value Take(nint pointer)
    {
        if (pointer == 0)
        {
            Check((int)Status);
            throw new InvalidOperationException("LMX returned no value");
        }
        try
        {
            Value value = new(this, pointer);
            owned.Add(value);
            return value;
        }
        catch
        {
            Native.lmx_release(pointer);
            throw;
        }
    }

    public Status Status => Run(ctx => (Status)Native.lmx_status(ctx));
    public string Error => Run(ctx => Marshal.PtrToStringUTF8(Native.lmx_error(ctx)) ?? "");
    public Value Diagnostic() => Run(ctx => Take(Native.lmx_diagnostic(ctx)));
    public Value Read(string source) => Read(Utf8.GetBytes(source));
    public Value Read(byte[] source) => Run(ctx => Take(Native.lmx_read(ctx, source, (nuint)source.Length)));

    /// <summary>Forward a complete LMX envelope, including its optional limit.</summary>
    public Value Message(string request) => Message(Utf8.GetBytes(request));
    public Value Message(byte[] data) => Run(ctx => Take(Native.lmx_message(ctx, data, (nuint)data.Length)));
    public string MessageText(string request)
    {
        lock (owned)
        {
            using Value reply = Message(request);
            return reply.Dumps();
        }
    }

    public Value Create(Kind kind) => Run(ctx => Take(Native.lmx_new(ctx, (int)kind)));
    public Value Integer(long n) => Run(ctx => Take(Native.lmx_long(ctx, Long(n))));
    public Value Real(double n) => Run(ctx => Take(Native.lmx_double(ctx, n)));
    public Value Bool(bool yes) => Run(ctx => Take(Native.lmx_bool(ctx, yes ? 1 : 0)));
    public Value Text(string text)
    {
        byte[] bytes = Utf8.GetBytes(text);
        return Run(ctx => Take(Native.lmx_text(ctx, bytes, (nuint)bytes.Length)));
    }
    public Value Bytes(byte[] data) => Run(ctx => Take(Native.lmx_bytes(ctx, data, (nuint)data.Length)));
    public Value Operate(string operation, Value? input = null, Value? options = null) =>
        Run(ctx => Take(Native.lmx_do(ctx, CString(operation), input?.Handle(this) ?? 0, options?.Handle(this) ?? 0)));

    public static int LoaderCheck()
    {
        lock (Loader) return Native.lmx_loader_check();
    }
    public static int LoaderList(byte[]? buffer, out nuint required, string? folder = null,
                                 bool online = false, bool consent = false)
    {
        lock (Loader)
            return Native.lmx_loader_list(Optional(folder), online ? 1 : 0, consent ? 1 : 0,
                buffer, (nuint)(buffer?.Length ?? 0), out required);
    }
    public static int LoaderInstall(string selection, out nuint completed, string? folder = null,
                                    bool online = false, bool consent = false)
    {
        lock (Loader)
            return Native.lmx_loader_install(CString(selection), Optional(folder),
                online ? 1 : 0, consent ? 1 : 0, out completed);
    }
    public static int LoaderApply(string action, string? name = null, string? version = null,
                                  string? folder = null, bool online = false, bool consent = false)
    {
        lock (Loader)
            return Native.lmx_loader_apply(CString(action), Optional(name), Optional(version),
                Optional(folder), online ? 1 : 0, consent ? 1 : 0);
    }

    public void Dispose()
    {
        lock (owned)
        {
            if (context == 0) return;
            foreach (Value v in owned.ToArray()) v.Dispose();
            Check(Native.lmx_close(context));
            context = 0;
        }
    }

    /// <summary>One owned reference, including the result of each lookup.</summary>
    public sealed class Value : IDisposable
    {
        private readonly Context owner;
        private nint pointer;

        internal Value(Context context, nint value) { owner = context; pointer = value; }

        internal nint Handle(Context context)
        {
            if (context != owner) throw new ArgumentException("Foreign LMX context");
            ObjectDisposedException.ThrowIf(pointer == 0, this);
            return pointer;
        }

        private T Run<T>(Func<nint, T> call) => owner.Run(_ => call(Handle(owner)));
        private void Edit(Func<nint, int> call) => Run(p => { owner.Check(call(p)); return 0; });

        public Kind Kind => Run(p =>
        {
            owner.Check(Native.lmx_kind(p, out int result));
            return (Kind)result;
        });
        public long Count => Run(p =>
        {
            owner.Check(Native.lmx_count(p, out nuint n));
            return checked((long)n);
        });
        public Value At(long index) => Run(p => owner.Take(Native.lmx_at(p, checked((nuint)index))));
        public Value Key(long index) => Run(p => owner.Take(Native.lmx_key(p, checked((nuint)index))));
        public Value Get(string key) => Run(p => owner.Take(Native.lmx_get(p, CString(key))));
        public Value Nth(string key, long occurrence)
        {
            byte[] bytes = Utf8.GetBytes(key);
            return Run(p => owner.Take(Native.lmx_nth(p, bytes, (nuint)bytes.Length, checked((nuint)occurrence))));
        }
        public long AsLong() => Run(p =>
        {
            owner.Check(Native.lmx_as_long(p, out CLong n));
            return (long)n.Value;
        });
        public double AsDouble() => Run(p =>
        {
            owner.Check(Native.lmx_as_double(p, out double n));
            return n;
        });
        public byte[] View() => Run(p =>
        {
            owner.Check(Native.lmx_view(p, out nint data, out nuint length));
            byte[] bytes = new byte[checked((int)length)];
            if (bytes.Length > 0) Marshal.Copy(data, bytes, 0, bytes.Length);
            return bytes;
        });
        public string AsText() => Utf8.GetString(View());
        public Value Write() => Run(p => owner.Take(Native.lmx_write(p)));
        public string Dumps()
        {
            using Value text = Write();
            return text.AsText();
        }
        public void PutLong(string key, long n) => Edit(p => Native.lmx_put_long(p, CString(key), Long(n)));
        public void Put(string key, Value child) => Edit(p => Native.lmx_put(p, CString(key), child.Handle(owner)));
        public void Append(string? key, Value child) => Edit(p => Native.lmx_append(p, Optional(key), child.Handle(owner)));
        public void Erase(long index) => Edit(p => Native.lmx_erase(p, checked((nuint)index)));
        public Value Bind(string name) => Run(p => owner.Take(Native.lmx_bind(p, CString(name))));
        public Value Invoke(Value[] args, Value? named = null) => Run(p =>
        {
            nint[] argv = Array.ConvertAll(args, arg => arg.Handle(owner));
            return owner.Take(Native.lmx_invoke(p, (nuint)argv.Length, argv, named?.Handle(owner) ?? 0));
        });

        public void Dispose()
        {
            lock (owner.owned)
            {
                if (pointer == 0) return;
                Native.lmx_release(pointer);
                pointer = 0;
                owner.owned.Remove(this);
            }
        }
    }
}
