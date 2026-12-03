$env:PYTHONIOENCODING = 'utf-8'
Set-Location E:\History_Kannada_Book\work\eco
$need_st = @(); $need_mkau = @(); $au_pending = @(); $au_done = 0; $au_total = 0
foreach ($n in 1..15) {
    $c = "G{0:00}" -f $n
    if (-not (Test-Path "st\out_$c.txt")) { $need_st += $c; continue }
    if (-not (Test-Path "au\topics_$c.json")) { $need_mkau += $c; continue }
    $files = (Get-ChildItem "au\in_${c}_*.txt").Count
    for ($i = 1; $i -le $files; $i++) {
        $au_total++
        $o = "au\out_${c}_{0:00}.txt" -f $i
        if (Test-Path $o) { $au_done++ } else { $au_pending += ("{0}_{1:00}" -f $c, $i) }
    }
}
"st pending: " + ($need_st -join ',')
"mkau needed: " + ($need_mkau -join ',')
"au batches: done $au_done of $au_total; pending count " + $au_pending.Count
"pending list: " + (($au_pending | Select-Object -First 40) -join ' ')


