$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Drawing
Add-Type -AssemblyName System.Windows.Forms
Add-Type @'
using System;
using System.Runtime.InteropServices;
public class CommanderWindow {
    [StructLayout(LayoutKind.Sequential)]
    public struct Rect { public int left, top, right, bottom; }
    [DllImport("user32.dll")] public static extern bool GetWindowRect(IntPtr h, out Rect rect);
    [DllImport("user32.dll")] public static extern bool SetForegroundWindow(IntPtr h);
    [DllImport("user32.dll")] public static extern IntPtr GetForegroundWindow();
}
'@

function Save-CommanderFrame([string]$Name) {
    $ui.Refresh()
    $h = $ui.MainWindowHandle
    $bounds = [CommanderWindow+Rect]::new()
    if (!$ui.Responding -or $h -eq 0 -or $h -ne [CommanderWindow]::GetForegroundWindow() -or
        ![CommanderWindow]::GetWindowRect($h, [ref]$bounds)) { throw 'Commander lost foreground' }
    $image = [Drawing.Bitmap]::new(($bounds.right - $bounds.left), ($bounds.bottom - $bounds.top))
    $graphics = [Drawing.Graphics]::FromImage($image)
    try {
        $graphics.CopyFromScreen($bounds.left, $bounds.top, 0, 0, $image.Size)
        $image.Save((Join-Path $env:GITHUB_WORKSPACE "evidence/$Name.png"), [Drawing.Imaging.ImageFormat]::Png)
    } finally { $graphics.Dispose() }
    return $image
}

$kit = (Resolve-Path kit/LMX).Path
$window = Join-Path $kit 'window/lmx.exe'
$launcher = Start-Process (Join-Path $kit 'lmx.exe') -WorkingDirectory $kit -PassThru
try {
    $deadline = [DateTime]::UtcNow.AddSeconds(60)
    do {
        Start-Sleep -Milliseconds 300
        $ui = Get-Process -Name lmx -ErrorAction SilentlyContinue |
            Where-Object { $_.Path -eq $window -and $_.MainWindowHandle -ne 0 }
        if ([DateTime]::UtcNow -gt $deadline) { throw 'No Commander window' }
    } until ($ui)
    [void][CommanderWindow]::SetForegroundWindow($ui.MainWindowHandle)
    Start-Sleep -Seconds 3
    $before = Save-CommanderFrame 'panels'
    [Windows.Forms.SendKeys]::SendWait('{TAB}')
    Start-Sleep -Seconds 2
    $after = Save-CommanderFrame 'tab'
    $changed = 0
    $blue = 0
    for ($x = 8; $x -lt $before.Width - 8; $x += 4) {
        for ($y = 36; $y -lt $before.Height - 8; $y += 4) {
            $color = $before.GetPixel($x, $y)
            if ($color.B -gt 80 -and $color.B -gt 2*$color.R -and $color.B -gt 2*$color.G) { $blue++ }
            if ($color.ToArgb() -ne $after.GetPixel($x, $y).ToArgb()) { $changed++ }
        }
    }
    Write-Host "Commander PID $($ui.Id), $blue blue samples, Tab changed $changed samples"
    if ($blue -lt 500 -or $changed -lt 10) { throw 'Expected blue panels and visible navigation' }
} finally {
    if ($ui -and !$ui.HasExited) {
        if (!$ui.CloseMainWindow() -or !$ui.WaitForExit(4000)) { $ui.Kill() }
    }
    if (!$launcher.HasExited) { $launcher.Kill() }
}
