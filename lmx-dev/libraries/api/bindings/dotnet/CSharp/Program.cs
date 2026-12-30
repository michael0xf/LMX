using System;
using System.Globalization;
using System.Linq;
using Lmx;
using Value = Lmx.Context.Value;

static void Verify(bool ok)
{
    if (!ok) throw new Exception("Unexpected LMX result");
}

static void CheckModule(Context c, string path)
{
    using var file = c.Text(path);
    using var yes = c.Bool(true);
    using var options = c.Create(Kind.Struct);
    options.Put("consent", yes);
    using var owner = c.Operate("module.attach", file, options);
    using (var method = owner.Bind("test.answer"))
    using (var result = method.Invoke(Array.Empty<Value>()))
        Verify(result.AsLong() == 42);
    using var detached = c.Operate("module.detach", owner);
    Verify(detached.Kind == Kind.Null);
}

Value retained;
using (var c = new Context())
{
    Verify(Context.Abi == 1);
    using var doc = c.Read("count: 0\n");
    using (var count = doc.Get("count"))
    {
        doc.PutLong("count", count.AsLong() + 1);
        try
        {
            count.AsLong();
            throw new Exception("Stale value accepted");
        }
        catch (LmxException ex) { Verify(ex.Code == Status.Stale); }
    }
    string output = doc.Dumps();
    Verify(output.Trim() == "count: 1");
    using (var copy = c.Read(output))
    using (var first = copy.At(0))
    using (var key = copy.Key(0))
        Verify(first.AsLong() == 1 && key.AsText() == "count");

    var limit = args.Length == 0 ? "" : FormattableString.Invariant($"    limit: {long.Parse(args[0], CultureInfo.InvariantCulture)}\n");
    string request = "message:\n    id: \"dotnet-1\"\n" + limit +
        "    expression:\n        invoke:\n            method: \"tools/list\"\n";
    using (var response = c.Message(request))
    using (var message = response.Get("message"))
    using (var id = message.Get("correlation"))
        Verify(id.AsText() == "dotnet-1");
    string reply = c.MessageText(request);
    Verify(reply.Contains("dotnet-1") && reply.Contains("catalogue"));

    byte[] data = { 0, 1, 0, 255 };
    using var text = c.Text("Мир ☀");
    using var bytes = c.Bytes(data);
    using var number = c.Real(1.5);
    using var integer = c.Integer(-3);
    Verify(data.SequenceEqual(bytes.View()) && number.AsDouble() == 1.5);
    using var items = c.Create(Kind.Array);
    items.Append(null, integer);
    using (var item = items.At(0)) Verify(item.AsLong() == -3);
    using (var other = new Context())
    using (var foreign = other.Text("xxx"))
    {
        try
        {
            doc.Put("foreign", foreign);
            throw new Exception("Foreign value accepted");
        }
        catch (ArgumentException) { }
    }
    doc.Put("name", text);
    doc.Append("name", integer);
    using (var second = doc.Nth("name", 1)) Verify(second.AsLong() == -3);
    doc.Erase(2);
    using (var name = doc.Get("name")) Verify(doc.Count == 2 && name.AsText() == "Мир ☀");

    try
    {
        doc.Get("missing");
        throw new Exception("Missing key accepted");
    }
    catch (LmxException ex)
    {
        Verify(ex.Code == Status.NotFound && c.Status == ex.Code && c.Error.Length > 0);
        using var diagnostic = c.Diagnostic();
        using var code = diagnostic.Get("code");
        Verify(code.AsLong() == (int)ex.Code);
    }
    if (args.Length > 1) CheckModule(c, args[1]);
    retained = doc.Get("count");
}
retained.Dispose();
try
{
    retained.AsLong();
    throw new Exception("Released handle accepted");
}
catch (ObjectDisposedException)
{
    Console.WriteLine("PASS C# document, message and ownership");
}
