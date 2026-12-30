param([Nullable[long]] $LimitMs = $null)
$ErrorActionPreference = 'Stop'
Add-Type -Path (Join-Path $PSScriptRoot 'Lmx/bin/Debug/net8.0/Lmx.Managed.dll')

$ctx = [Lmx.Context]::new()
try {
    $doc = $ctx.Read("count: 0" + [char]10)
    $count = $doc.Get('count')
    $doc.PutLong('count', $count.AsLong() + 1)
    if ($doc.Dumps().Trim() -ne 'count: 1') { throw 'Unexpected document' }

    $line = if ($null -ne $LimitMs) { "    limit: $LimitMs" + [char]10 } else { '' }
    $reply = $ctx.MessageText(@"
message:
    id: "ps1"
$($line)    expression:
        invoke:
            method: "tools/list"
"@)
    if (!$reply.Contains('ps1') -or !$reply.Contains('catalogue')) { throw 'Unexpected reply' }
} finally {
    $ctx.Dispose()
}
Write-Output 'PASS PowerShell document and message'
