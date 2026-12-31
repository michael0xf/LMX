using System;
using Lmx;

using var c = new Context();
using var doc = c.Read("pages: 41\n");
using (var pages = doc.Get("pages"))
    doc.PutLong("pages", pages.AsLong() + 1);
string output = doc.Dumps().Trim();
if (output != "pages: 42") throw new Exception(output);

try
{
    c.MessageText("message:\n    id: \"compact\"\n    expression:\n        invoke:\n            method: \"tools/list\"\n");
    throw new Exception("Unexpected tools/list reply");
}
catch (LmxException e) when (e.Code == Status.Unavailable) { }
Console.WriteLine(output);
