param([string]$html, [string]$out, [int]$maxwait = 60)
$sp = Split-Path -Parent $MyInvocation.MyCommand.Path
Remove-Item $out -ErrorAction SilentlyContinue
$ud = Join-Path $sp ("udp_" + (Get-Random))
$h = $html -replace '\\','/'
$p = Start-Process "C:\Program Files\Google\Chrome\Application\chrome.exe" -ArgumentList "--headless=new","--disable-gpu","--no-first-run","--disable-extensions","--user-data-dir=$ud","--no-pdf-header-footer","--print-to-pdf=$out","file:///$h" -PassThru -RedirectStandardError (Join-Path $sp "err_print.txt")
$t = 0
while (-not (Test-Path $out) -and $t -lt $maxwait) { Start-Sleep 2; $t += 2 }
Start-Sleep 2
if (-not (Test-Path $out)) { try { Stop-Process -Id $p.Id -Force -ErrorAction Stop } catch {} }
"{0} waited {1}s exists={2}" -f (Split-Path -Leaf $out), $t, (Test-Path $out)
