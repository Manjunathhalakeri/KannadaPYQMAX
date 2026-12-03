cd E:\History_Kannada_Book\work
$log = "build_vc.log"
"start $(Get-Date)" | Out-File $log -Encoding utf8
foreach ($n in 1..9) {
  $c = "V{0:D2}" -f $n
  if (Test-Path ("chV{0:D2}_vc_raw3.pdf" -f $n)) { "$c exists" | Out-File $log -Append -Encoding utf8; continue }
  $env:PYTHONIOENCODING = "utf-8"
  $r = python -I build3vc.py $c 2>&1 | Select-Object -Last 2
  "$c : $($r -join ' | ')" | Out-File $log -Append -Encoding utf8
}
"done $(Get-Date)" | Out-File $log -Append -Encoding utf8
