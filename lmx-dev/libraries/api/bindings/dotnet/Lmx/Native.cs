using System.Runtime.InteropServices;

namespace Lmx;

// UTF-8 buffers ending in NUL are used for C string parameters. Counted
// buffers keep their exact byte length, including any embedded zeros.
internal static class Native
{
    private const string Lib = "lmx";
    private const CallingConvention C = CallingConvention.Cdecl;

    static Native()
    {
        string? path = Environment.GetEnvironmentVariable("LMX_LIBRARY");
        if (string.IsNullOrEmpty(path) || !Path.IsPathFullyQualified(path))
            throw new InvalidOperationException("Set LMX_LIBRARY to the absolute path of the Embedded library");
        nint library = NativeLibrary.Load(path);
        NativeLibrary.SetDllImportResolver(typeof(Native).Assembly,
            (name, assembly, search) => name == Lib ? library : 0);
    }

    [DllImport(Lib, CallingConvention = C)] internal static extern CULong lmx_abi();
    [DllImport(Lib, CallingConvention = C)] internal static extern nint lmx_open(CULong abi);
    [DllImport(Lib, CallingConvention = C)] internal static extern int lmx_close(nint ctx);
    [DllImport(Lib, CallingConvention = C)] internal static extern int lmx_status(nint ctx);
    [DllImport(Lib, CallingConvention = C)] internal static extern nint lmx_error(nint ctx);
    [DllImport(Lib, CallingConvention = C)] internal static extern nint lmx_diagnostic(nint ctx);
    [DllImport(Lib, CallingConvention = C)] internal static extern void lmx_release(nint value);
    [DllImport(Lib, CallingConvention = C)] internal static extern nint lmx_message(nint ctx, byte[] data, nuint n);
    [DllImport(Lib, CallingConvention = C)] internal static extern nint lmx_read(nint ctx, byte[] data, nuint n);
    [DllImport(Lib, CallingConvention = C)] internal static extern nint lmx_write(nint value);
    [DllImport(Lib, CallingConvention = C)] internal static extern int lmx_kind(nint value, out int kind);
    [DllImport(Lib, CallingConvention = C)] internal static extern int lmx_count(nint value, out nuint n);
    [DllImport(Lib, CallingConvention = C)] internal static extern nint lmx_at(nint value, nuint index);
    [DllImport(Lib, CallingConvention = C)] internal static extern nint lmx_key(nint value, nuint index);
    [DllImport(Lib, CallingConvention = C)] internal static extern nint lmx_get(nint value, byte[] key);
    [DllImport(Lib, CallingConvention = C)] internal static extern nint lmx_nth(nint value, byte[] key, nuint bytes, nuint occurrence);
    [DllImport(Lib, CallingConvention = C)] internal static extern int lmx_as_long(nint value, out CLong n);
    [DllImport(Lib, CallingConvention = C)] internal static extern int lmx_as_double(nint value, out double n);
    [DllImport(Lib, CallingConvention = C)] internal static extern int lmx_view(nint value, out nint bytes, out nuint n);
    [DllImport(Lib, CallingConvention = C)] internal static extern nint lmx_new(nint ctx, int kind);
    [DllImport(Lib, CallingConvention = C)] internal static extern nint lmx_long(nint ctx, CLong n);
    [DllImport(Lib, CallingConvention = C)] internal static extern nint lmx_double(nint ctx, double n);
    [DllImport(Lib, CallingConvention = C)] internal static extern nint lmx_bool(nint ctx, int yes);
    [DllImport(Lib, CallingConvention = C)] internal static extern nint lmx_text(nint ctx, byte[] data, nuint n);
    [DllImport(Lib, CallingConvention = C)] internal static extern nint lmx_bytes(nint ctx, byte[] data, nuint n);
    [DllImport(Lib, CallingConvention = C)] internal static extern int lmx_put_long(nint value, byte[] key, CLong n);
    [DllImport(Lib, CallingConvention = C)] internal static extern int lmx_put(nint value, byte[] key, nint child);
    [DllImport(Lib, CallingConvention = C)] internal static extern int lmx_append(nint value, byte[]? key, nint child);
    [DllImport(Lib, CallingConvention = C)] internal static extern int lmx_erase(nint value, nuint index);
    [DllImport(Lib, CallingConvention = C)] internal static extern nint lmx_do(nint ctx, byte[] operation, nint input, nint options);
    [DllImport(Lib, CallingConvention = C)] internal static extern nint lmx_bind(nint owner, byte[] name);
    [DllImport(Lib, CallingConvention = C)] internal static extern nint lmx_invoke(nint method, nuint argc, nint[] argv, nint named);
    [DllImport(Lib, CallingConvention = C)] internal static extern int lmx_loader_check();
    [DllImport(Lib, CallingConvention = C)] internal static extern int lmx_loader_list(
        byte[]? folder, int online, int consent, [Out] byte[]? buffer, nuint capacity, out nuint required);
    [DllImport(Lib, CallingConvention = C)] internal static extern int lmx_loader_install(
        byte[] selection, byte[]? folder, int online, int consent, out nuint completed);
    [DllImport(Lib, CallingConvention = C)] internal static extern int lmx_loader_apply(
        byte[] action, byte[]? name, byte[]? version, byte[]? folder, int online, int consent);
}
