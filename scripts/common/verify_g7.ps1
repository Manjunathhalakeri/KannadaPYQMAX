$SP = "C:\Users\SCL\AppData\Local\Temp\claude\957de15588b1c4e4\dc0d8377-1b63-4e58-90a9-61cc4a396d19\scratchpad"
$S = "$SP\parts15"; $M = "$SP\m15"
$cm=0;$cx=0;$cf=0;$cn=0;$cb=0
foreach ($stem in "154_a","154_b","154_c") {
  $src = Get-Content "$S\src_$stem.txt" -Encoding UTF8
  $entries = [ordered]@{}
  $cur = $null
  foreach ($l in $src) {
    if ($l -match '^=== (\S+) \|') { $cur = $Matches[1]; $entries[$cur] = New-Object System.Collections.ArrayList }
    elseif ($cur -and $l -match '^E: (.*)$') { [void]$entries[$cur].Add($Matches[1]) }
  }
  $tips = Get-Content "$M\tips_$stem.txt" -Encoding UTF8
  $seen=@{}
  foreach ($t in $tips) {
    $p = $t -split ' \| ', 3
    if ($p.Count -lt 2) { if ($t -match '^(\S+) \| N \|$') { $seen[$Matches[1]]=1; $cn++ } else { "BAD TIP LINE: $t" }; continue }
    $seen[$p[0]]=1
    switch ($p[1].Trim(' |')) { 'M' {$cm++} 'X' {$cx++} 'F' {$cf++} 'N' {$cn++} default {"BAD TYPE $t"} }
    if ($p.Count -ge 3) {
      $txt=$p[2]
      if ($txt -match '\|' -or $txt -match [char]0x2014 -or $txt -cmatch '\([A-Z]\)') { "FORMAT PROBLEM: $t" }
      $wc = ($txt -split '\s+').Count
      if ($wc -gt 40) { "LONG($wc): $($p[0]) $($p[1])" }
    }
  }
  foreach ($k in $entries.Keys) { if (-not $seen.ContainsKey($k)) { "MISSING TIP $k" } }
  foreach ($k in $seen.Keys) { if (-not $entries.Contains($k)) { "UNKNOWN TIP ID $k" } }
  $bold = Get-Content "$M\bold_$stem.txt" -Encoding UTF8
  foreach ($b in $bold) {
    $p = $b -split ' \| ', 2
    $id = $p[0]
    if (-not $entries.Contains($id)) { "UNKNOWN BOLD ID $id"; continue }
    $cb++
    $phr = $p[1] -split ' ;; '
    if ($phr.Count -gt 3) { "TOO MANY $id" }
    foreach ($ph in $phr) {
      $wc = ($ph.Trim() -split '\s+').Count
      if ($wc -lt 3 -or $wc -gt 14) { "WORDS($wc) $id : $ph" }
      $found=$false
      foreach ($e in $entries[$id]) {
        $idx = $e.IndexOf($ph, [StringComparison]::Ordinal)
        if ($idx -ge 0) {
          $pre = $e.Substring(0,$idx)
          $n = ([regex]::Matches($pre,'\*\*')).Count
          if ($n % 2 -eq 0) { $found=$true } else { "INSIDE BOLD $id : $ph" ; $found=$true }
        }
      }
      if (-not $found) { "NOT FOUND $id : $ph" }
    }
  }
}
"M=$cm X=$cx F=$cf N=$cn boldEntries=$cb"

