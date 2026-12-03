param([string]$html, [string]$out, [int]$tries = 3, [int]$maxwait = 22)
$sp = Split-Path -Parent $MyInvocation.MyCommand.Path
Remove-Item $out -ErrorAction SilentlyContinue
for ($k = 1; $k -le $tries; $k++) {
    Get-Process chrome -ErrorAction SilentlyContinue | Stop-Process -Force -ErrorAction SilentlyContinue
    Start-Sleep 1
    $ud = Join-Path $env:TEMP "udp_t2"
    $h = $html -replace '\\','/'
    $p = Start-Process "C:\Program Files\Google\Chrome\Application\chrome.exe" -ArgumentList "--headless=new","--disable-gpu","--no-first-run","--disable-extensions","--user-data-dir=$ud","--no-pdf-header-footer","--print-to-pdf=$out","file:///$h" -PassThru -RedirectStandardError (Join-Path $sp "err_print.txt")
    $t = 0
    while (-not (Test-Path $out) -and $t -lt $maxwait) { Start-Sleep 2; $t += 2 }
    Start-Sleep 2
    if (Test-Path $out) { Write-Output ("try $k ok after ${t}s"); break }
    Write-Output ("try $k failed after ${t}s")
}


