param([int]$count = 10)
Set-Location E:\History_Kannada_Book\work\eco
$jobs = @()
function Add-Chunks($kind, $lo, $hi, $step) {
    for ($a = $lo; $a -le $hi; $a += $step) {
        $b = [Math]::Min($a + $step - 1, $hi)
        $script:jobs += ,@($kind, $a, $b)
    }
}
Add-Chunks 'HI' 1 2 5
Add-Chunks 'HI' 6 60 5
Add-Chunks 'KN' 1 117 8
Add-Chunks 'KN' 121 401 8
$sel = @()
foreach ($j in $jobs) {
    $kind = $j[0]; $a = $j[1]; $b = $j[2]
    if ($kind -eq 'HI') { $name = "gd_{0:000}_{1:000}" -f $a, $b; $out = "hi_out\$name.jsonl" } else { $name = "br_{0:000}_{1:000}" -f $a, $b; $out = "kn_out\$name.jsonl" }
    if ((Test-Path $out) -or (Test-Path "vlaunched\$name")) { continue }
    $sel += ,@($kind, $a, $b, $name)
}
$take = @($sel | Select-Object -First $count)
foreach ($t in $take) { New-Item -ItemType File -Force "vlaunched\$($t[3])" | Out-Null; "{0} {1} {2}" -f $t[0], $t[1], $t[2] }
"remaining not yet launched: " + ($sel.Count - $take.Count)
