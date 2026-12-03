param([int]$from = 0, [int]$to = 440, [int]$step = 60)
$env:PYTHONIOENCODING = 'utf-8'; $env:INLINE = '1'; $env:MNEM = ''
Set-Location E:\History_Kannada_Book\work
for ($s = $from; $s -lt $to; $s += $step) {
    $e = $s + $step
    python -I -c "
import io,re,os,shutil
t=io.open('geo/book/G01/src_G01.txt',encoding='utf-8').read()
b=re.split(r'\n(?====\s)',t)
io.open('geo/book/T01/src_T01.txt','w',encoding='utf-8').write('### 1.1 test\n\n'+'\n'.join(b[$s+1:$e+1])+'\n')
" | Out-Null
    python -I conv.py geo/book/T01 | Out-Null
    $env:DEDUP = (Resolve-Path geo\book\T01\dd.txt)
    python -I build_book_c.py geo/book/T01 t01.html | Out-Null
    Remove-Item t01.pdf -ErrorAction SilentlyContinue
    $sw = [Diagnostics.Stopwatch]::StartNew()
    powershell -NoProfile -File printretry.ps1 -html "E:\History_Kannada_Book\work\t01.html" -out "E:\History_Kannada_Book\work\t01.pdf" -tries 1 -maxwait 40 | Out-Null
    "range $s-$e : " + (Test-Path t01.pdf) + " " + [int]$sw.Elapsed.TotalSeconds + "s"
}
