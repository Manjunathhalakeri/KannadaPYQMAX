$env:PYTHONIOENCODING='utf-8'
Set-Location E:\History_Kannada_Book\work
foreach($n in 1..12){ $c='G{0:D2}' -f $n
  Get-Process chrome -ErrorAction SilentlyContinue | Stop-Process -Force
  python build3ec.py $c *>> build_eco.log
}
'DONE' >> build_eco.log
