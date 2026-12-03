param($nn)
$d = "C:\Users\SCL\AppData\Local\Temp\claude\957de15588b1c4e4\dc0d8377-1b63-4e58-90a9-61cc4a396d19\scratchpad\hist\cls"
$map = @{}
foreach ($l in Get-Content "$d\s$nn.txt") {
  if ($l.Trim() -eq '') { continue }
  $p = $l.Trim() -split '\s+'
  $r = $p[0] -split '-'
  $a = [int]$r[0]; $b = [int]$r[-1]
  for ($i=$a; $i -le $b; $i++) { $map[$i] = $p[1] }
}
$out = @(); $miss = @()
foreach ($l in Get-Content "$d\in_$nn.txt" -Encoding UTF8) {
  if ($l.Trim() -eq '') { continue }
  $g = ($l -split '\s\|\s')[0].Trim()
  $n = [int]$g.Substring(1)
  if ($map.ContainsKey($n)) { $out += "$g | $($map[$n])" } else { $miss += $g; $out += "$g | ??" }
}
[IO.File]::WriteAllLines("$d\out_$nn.txt", $out, (New-Object Text.UTF8Encoding $false))
"lines=$($out.Count) missing=$($miss -join ',') X=$(($out | ? {$_ -match '\| X$'}).Count)"
