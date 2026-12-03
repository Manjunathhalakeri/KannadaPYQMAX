$d = 'C:\Users\SCL\AppData\Local\Temp\claude\957de15588b1c4e4\dc0d8377-1b63-4e58-90a9-61cc4a396d19\scratchpad\hist\st'
$inp = Get-Content "$d\in_H11.txt" -Encoding UTF8 | Where-Object { $_.Trim() -ne '' } | ForEach-Object { ($_ -split '\|')[0].Trim() }
$spec = Get-Content "$d\h11_spec.txt" -Encoding UTF8 | Where-Object { $_.Trim() -ne '' }
$topics = @(
'TOPIC | 1 | ಸ್ತೂಪಗಳು, ಚೈತ್ಯಗಳು ಮತ್ತು ವಿಹಾರಗಳು | Stupas, chaityas and viharas',
'TOPIC | 2 | ಶಿಲಾ ಗುಹೆಗಳು ಮತ್ತು ಗುಹಾ ಚಿತ್ರಕಲೆ (ಅಜಂತಾ, ಎಲ್ಲೋರಾ, ಎಲಿಫೆಂಟಾ, ಬಾಘ್) | Rock-cut caves and cave paintings (Ajanta, Ellora, Elephanta, Bagh)',
'TOPIC | 3 | ಶಿಲ್ಪಕಲೆ, ಕಲಾ ಶೈಲಿಗಳು ಮತ್ತು ಬುದ್ಧ ಪ್ರತಿಮೆಗಳು | Sculpture, schools of art and Buddha images',
'TOPIC | 4 | ದೇವಾಲಯ ವಾಸ್ತುಶಿಲ್ಪ (ನಾಗರ, ದ್ರಾವಿಡ, ವೇಸರ) | Temple architecture (Nagara, Dravida, Vesara)',
'TOPIC | 5 | ಸಂಸ್ಕೃತ ಮತ್ತು ಬೌದ್ಧ ಕಾವ್ಯ, ನಾಟಕ ಮತ್ತು ಕಥಾ ಸಾಹಿತ್ಯ | Sanskrit and Buddhist poetry, drama and story literature',
'TOPIC | 6 | ಪುರಾಣಗಳು, ವ್ಯಾಕರಣ, ಕೋಶ, ಧರ್ಮ-ನೀತಿ ಮತ್ತು ಐತಿಹಾಸಿಕ ಕೃತಿಗಳು | Puranas, grammar, lexicons, law and polity texts and historical works',
'TOPIC | 7 | ವಿಜ್ಞಾನ, ಗಣಿತ, ಖಗೋಳಶಾಸ್ತ್ರ ಮತ್ತು ವೈದ್ಯಶಾಸ್ತ್ರ | Science, mathematics, astronomy and medicine',
'TOPIC | 8 | ವಿದೇಶಿ ಯಾತ್ರಿಕರು ಮತ್ತು ವಿದೇಶಿ ಬರಹಗಳು | Foreign travellers and foreign accounts',
'TOPIC | 9 | ಶಾಸನಗಳು, ನಾಣ್ಯಗಳು, ಶಕೆಗಳು ಮತ್ತು ಲಿಪಿಗಳು | Inscriptions, coins, eras and scripts',
'TOPIC | 10 | ಸಮಾಜ, ಆರ್ಥಿಕತೆ, ವ್ಯಾಪಾರ, ಪಾರಿಭಾಷಿಕ ಪದಗಳು ಮತ್ತು ಪ್ರಾಚೀನ ಭೂಗೋಳ | Society, economy, trade, terminology and ancient geography'
)
$dec = @(); $sub = @(); $seen = @{}; $kind = @{}; $kept = @{}; $err = @()
foreach ($l in $spec) {
  $g = $l.Substring(0,6); $r = $l.Substring(7)
  if ($seen.ContainsKey($g)) { $err += "dup $g" }; $seen[$g] = 1
  if ($r.StartsWith('R:')) { $p = $r.Substring(2) -split ':',2; $dec += "REMOVE | $g | $($p[0]) | $($p[1])"; $kind[$g]='R'; $kept[$g]=$p[0] }
  elseif ($r.StartsWith('M:')) { $p = $r.Substring(2) -split ':',2; $dec += "MOVE | $g | $($p[0]) | $($p[1])"; $kind[$g]='M' }
  elseif ($r.StartsWith('S:')) { $p = $r.Substring(2) -split ':',2; $i = $p[1].LastIndexOf(' '); $n = $p[1].Substring($i+1); $dec += "SEE | $g | $($p[0]) | $($p[1].Substring(0,$i))"; $sub += "SUB | $g | $n"; $kind[$g]='S'; $kept[$g]=$p[0] }
  else { $sub += "SUB | $g | $r"; $kind[$g]='U' }
}
foreach ($g in $inp) { if (-not $seen.ContainsKey($g)) { $err += "missing $g" } }
foreach ($g in $seen.Keys) { if ($inp -notcontains $g) { $err += "extra $g" } }
foreach ($g in $kept.Keys) { $k = $kept[$g]; if ($k -eq $g -or -not $kind.ContainsKey($k) -or $kind[$k] -eq 'R' -or $kind[$k] -eq 'M') { $err += "badkept $g -> $k" } }
foreach ($s in $sub) { $n = [int](($s -split '\|')[2].Trim()); if ($n -lt 1 -or $n -gt 10) { $err += "badn $s" } }
$out = $topics + $dec + $sub
$utf8 = New-Object System.Text.UTF8Encoding($false)
[System.IO.File]::WriteAllLines("$d\out_H11.txt", $out, $utf8)
"input=$($inp.Count) sub=$($sub.Count) R=$(($kind.Values | ? {$_ -eq 'R'}).Count) S=$(($kind.Values | ? {$_ -eq 'S'}).Count) M=$(($kind.Values | ? {$_ -eq 'M'}).Count)"
1..10 | % { $t=$_; "t$t=" + ($sub | ? { ($_ -split '\|')[2].Trim() -eq "$t" }).Count }
$err
