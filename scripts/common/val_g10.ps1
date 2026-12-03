param($SP)
$stems="268_g","26Z_a","26Z_b"
$mc=0;$xc=0;$fc=0;$nc=0;$bc=0
foreach($s in $stems){
 $src=Get-Content "$SP\parts26\src_$s.txt" -Encoding UTF8
 $EE=@{};$ids=@();$cur=$null
 foreach($l in $src){ if($l -match '^=== (\S+) \|'){$cur=$Matches[1];$ids+=$cur;$EE[$cur]=@()} elseif($l -match '^E: (.*)$' -and $cur){$EE[$cur]+=$Matches[1]} }
 # bold
 $seen=@{}
 foreach($l in Get-Content "$SP\m26\bold_$s.txt" -Encoding UTF8){
  $id,$rest=$l -split ' \| ',2; $bc++
  if(-not $EE.ContainsKey($id)){"BAD ID bold $id"}
  foreach($p in ($rest -split ' ;; ')){
   $w=($p -split '\s+').Count
   if($w -lt 3 -or $w -gt 14){"WORDS $id [$w] $p"}
   if($p -match '\*\*'){"STAR $id"}
   $ok=$false
   foreach($ev in $EE[$id]){ $i=$ev.IndexOf($p,[StringComparison]::Ordinal); if($i -ge 0){
     $ok=$true; $end=$i+$p.Length
     foreach($m in [regex]::Matches($ev,'\*\*.+?\*\*')){ if($i -lt ($m.Index+$m.Length) -and $end -gt $m.Index){"OVERLAP $id $p"} } } }
   if(-not $ok){"NOTFOUND $id : $p"}
  }
 }
 foreach($l in Get-Content "$SP\m26\tips_$s.txt" -Encoding UTF8){
  $parts=$l -split ' \| ',3
  $seen[$parts[0]]=1
  switch($parts[1]){'M'{$mc++}'X'{$xc++}'F'{$fc++}'N'{$nc++}default{"BADTYPE $l"}}
  $t=$l.Substring($parts[0].Length+5)
  if($t -match '\||—|–'){"BADCHAR $l"}
  if($t -match '\([A-Z]\)'){"CAPBRACKET $l"}
  if(($t -split '\s+').Count -gt 40){"LONG $($parts[0]) $(($t -split '\s+').Count)"}
 }
 foreach($i in $ids){ if(-not $seen.ContainsKey($i)){"MISSING tip $i"} }
 "$s entries: $($ids.Count)"
}
"M=$mc X=$xc F=$fc N=$nc boldEntries=$bc"

