$ErrorActionPreference = 'Stop'
$lmxDevRepo = [IO.Path]::GetFullPath((Join-Path $PSScriptRoot '../..'))
$lmxDevVenv = Join-Path $lmxDevRepo '.venv/lmx-dev'
$lmxDevPython = Join-Path $lmxDevVenv 'Scripts/python.exe'
if (-not (Test-Path -LiteralPath $lmxDevPython)) {
    python -m venv $lmxDevVenv
    if ($LASTEXITCODE -ne 0) { throw 'venv creation failed' }
}
& $lmxDevPython -m pip install -r (Join-Path $PSScriptRoot 'requirements.txt')
if ($LASTEXITCODE -ne 0) { throw 'dependency installation failed' }
Write-Host "Installed. MCP stdio: $lmxDevPython $PSScriptRoot/entry.py serve"
Write-Host 'MCP stdio is the FastMCP server (tools/lmx_dev/server.py). Syntax is checked by the native kernel-3 parser on WSL while its pin is fresh; static/translate use the partial bootstrap. Legacy native actions retain their permit.'
