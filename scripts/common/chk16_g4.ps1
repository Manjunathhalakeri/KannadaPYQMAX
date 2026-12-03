param($SP)
foreach($stem in "164_a","164_b","169_a","169_b"){
 $src = Get-Content -Raw -Encoding UTF8 "$SP\parts16\src_$stem.txt"
 $ents=@{}; $order=@()
 foreach($blk in ($src -split "(?m)^=== ")[1..9999]){
   $id = ($blk -split "\s*\|")[0].Trim()
   $order += $id
   $es = ($blk -split "`n" | Where-Object { $_ -like "E:*" }) 
   $ents[$id] = $es
 }
 $bold = Get-Content -Encoding UTF8 "$SP\m16\bold_$stem.txt"
 foreach($l in $bold){
   $parts = $l -split " \| ",2
   $id=$parts[0]; 
   if(-not $ents.ContainsKey($id)){ "BAD ID $id"; continue }
   foreach($p in ($parts[1] -split " ;; ")){
     $n = ($p -split "\s+").Count
     if($n -lt 3 -or $n -gt 14){ "WORDS $n $id : $p" }
     $found=$false
     foreach($e in $ents[$id]){
        $idx = $e.IndexOf($p)
        if($idx -ge 0){ $found=$true
          # check bold crossing: count ** before idx in e
          $before = ([regex]::Matches($e.Substring(0,$idx),'\*\*')).Count
          if($before % 2 -eq 1){ "INBOLD $id : $p" }
          if($p -like '*`*`**'){ "HASBOLD $id : $p" }
        }
     }
     if(-not $found){ "NOTFOUND $id : $p" }
   }
 }
 # tips ids
 $tips = Get-Content -Encoding UTF8 "$SP\m16\tips_$stem.txt"
 $tid = $tips | ForEach-Object { ($_ -split " \| ")[0] } | Sort-Object -Unique
 foreach($o in $order){ if($tid -notcontains $o){ "MISSING TIP $o" } }
}
