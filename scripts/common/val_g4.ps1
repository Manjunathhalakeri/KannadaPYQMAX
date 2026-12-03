param($SP)
$stems='203_b','204_a','204_b'
$cm=0;$cx=0;$cf=0;$cn=0;$cb=0
foreach($s in $stems){
 $src=Get-Content "$SP\parts20\src_$s.txt" -Encoding UTF8
 $ids=@();$EX=@{};$cur=$null
 foreach($l in $src){ if($l -match '^=== (\S+) \|'){$cur=$Matches[1];$ids+=$cur;$EX[$cur]=@()} elseif($l -like 'E: *'){$EX[$cur]+=$l.Substring(3)} }
 $tp=Get-Content "$SP\m20\tips_$s.txt" -Encoding UTF8
 $seen=@{}
 foreach($l in $tp){ $p=$l -split ' \| ',3; if($p.Count -lt 2){Write-Host "BAD $l";continue}
  $seen[$p[0]]=1
  $t=$l.Substring($p[0].Length)
  switch -regex ($l){ '^\S+ \| M \|'{$cm++} '^\S+ \| X \|'{$cx++} '^\S+ \| F \|'{$cf++} '^\S+ \| N \|'{$cn++} }
  if($l -cmatch '\(\p{Lu}\)'){Write-Host "CAPPAREN $l"}
  if($l -match [char]0x2014){Write-Host "EMDASH $l"}
  $body = if($p.Count -ge 3){$p[2]}else{''}
  if($body -match '\|'){Write-Host "PIPE $l"}
 }
 foreach($i in $ids){ if(-not $seen[$i]){Write-Host "MISSING tip $i"} }
 $bl=Get-Content "$SP\m20\bold_$s.txt" -Encoding UTF8
 foreach($l in $bl){ $p=$l -split ' \| ',2; $id=$p[0]; if(-not $EX.ContainsKey($id)){Write-Host "BAD ID $id";continue}; $cb++
  $ph=$p[1] -split ' ;; '
  if($ph.Count -gt 3){Write-Host "TOO MANY $id"}
  foreach($x in $ph){ $w=($x -split '\s+').Count; if($w -lt 3 -or $w -gt 14){Write-Host "WORDS $w $id : $x"}
   $found=$false
   foreach($ee in $EX[$id]){ $idx=$ee.IndexOf($x,[StringComparison]::Ordinal); if($idx -ge 0){ $found=$true
     # check not within bold
     $pre=$ee.Substring(0,$idx); $n=([regex]::Matches($pre,'\*\*')).Count; if($n%2 -eq 1){Write-Host "INBOLD $id : $x"}
     if($x -match '\*\*'){Write-Host "STAR $id"} } }
   if(-not $found){Write-Host "NOTFOUND $id : $x"} } }
}
"M=$cm X=$cx F=$cf N=$cn boldEntries=$cb"

