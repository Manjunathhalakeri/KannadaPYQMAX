param([int]$count = 10)
$env:PYTHONIOENCODING = 'utf-8'
Set-Location E:\History_Kannada_Book\work\eco
New-Item -ItemType Directory -Force au\launched | Out-Null
# run mkau for chapters whose structure is done and have no batches yet
foreach ($n in 1..15) {
    $c = "G{0:00}" -f $n
    if ((Test-Path "st\out_$c.txt") -and -not (Test-Path "au\topics_$c.json")) { python -I mkau.py $c | Out-Null }
}
$pairs = @()
foreach ($n in 1..15) {
    $c = "G{0:00}" -f $n
    if (-not (Test-Path "au\topics_$c.json")) { continue }
    $files = (Get-ChildItem "au\in_${c}_*.txt").Count
    $i = 1
    while ($i -le $files) {
        $a = "{0}_{1:00}" -f $c, $i
        $b = if ($i + 1 -le $files) { "{0}_{1:00}" -f $c, ($i + 1) } else { $null }
        $doneA = (Test-Path "au\out_$a.txt") -or (Test-Path "au\launched\$a")
        $doneB = if ($b) { (Test-Path "au\out_$b.txt") -or (Test-Path "au\launched\$b") } else { $true }
        if (-not $doneA -or -not $doneB) { $pairs += ,@($a, $b) }
        $i += 2
    }
}
$sel = @($pairs | Select-Object -First $count)
if ($sel.Count -gt 0 -and $sel[0] -is [string]) { $sel = @(,$sel) }
foreach ($p in $sel) {
    foreach ($x in $p) { if ($x) { New-Item -ItemType File -Force "au\launched\$x" | Out-Null } }
    if ($p[1]) { "PAIR " + $p[0] + " " + $p[1] } else { "SINGLE " + $p[0] }
}
"remaining pairs not yet launched: " + ($pairs.Count - $sel.Count)


