$env:PYTHONIOENCODING='utf-8'
Set-Location E:\History_Kannada_Book\work
foreach($c in $args){ Get-Process chrome -ErrorAction SilentlyContinue | Stop-Process -Force; python build3en.py $c *>> build_en.log }
'DONE' >> build_en.log
