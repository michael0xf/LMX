$ErrorActionPreference = 'Stop'
Add-Type -Path (Join-Path $PSScriptRoot 'Lmx/bin/Debug/net8.0/Lmx.Managed.dll')
$ctx = [Lmx.Context]::new()
try {
    $doc = $ctx.Read("pages: 41" + [char]10)
    $doc.PutLong('pages', $doc.Get('pages').AsLong() + 1)
    $output = $doc.Dumps().Trim()
    if ($output -cne 'pages: 42') { throw $output }
    $request = @'
message:
    id: "compact"
    expression:
        invoke:
            method: "tools/list"
'@
    try {
        $null = $ctx.MessageText($request)
        throw 'Unexpected tools/list reply'
    } catch [Lmx.LmxException] {
        if ($_.Exception.Code -ne [Lmx.Status]::Unavailable) { throw }
    }
    Write-Output $output
} finally {
    $ctx.Dispose()
}
