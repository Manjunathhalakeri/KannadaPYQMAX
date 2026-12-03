$env:PYTHONIOENCODING='utf-8'
Set-Location E:\History_Kannada_Book\work
while(-not (Select-String -Path build_eco.log -Pattern 'DONE' -Quiet)){ Start-Sleep 20 }
foreach($n in 13..15){ $c='G{0:D2}' -f $n
  Get-Process chrome -ErrorAction SilentlyContinue | Stop-Process -Force
  python build3ec.py $c *>> build_eco.log
}
'DONE2' >> build_eco.log
