cd E:\History_Kannada_Book\work
$log = "build_se.log"
"start $(Get-Date)" | Out-File $log -Encoding utf8
foreach ($n in 1..16) {
  $c = "S{0:D2}" -f $n
  if (Test-Path ("chS{0:D2}_se_raw3.pdf" -f $n)) { "$c exists" | Out-File $log -Append -Encoding utf8; continue }
  $env:PYTHONIOENCODING = "utf-8"
  $r = python -I build3se.py $c 2>&1 | Select-Object -Last 2
  "$c : $($r -join ' | ')" | Out-File $log -Append -Encoding utf8
}
"done $(Get-Date)" | Out-File $log -Append -Encoding utf8
