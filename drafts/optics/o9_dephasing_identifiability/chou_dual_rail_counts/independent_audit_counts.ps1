param([switch]$CheckRaw)
# Independent audit of Kevin Chou's four public Fig.3 aggregate CSVs; no private/raw event access.
$ErrorActionPreference='Stop'
$local=Get-Content -LiteralPath (Join-Path $PSScriptRoot 'aggregate_result.json') -Raw -Encoding utf8|ConvertFrom-Json
$grand=0L;$kept=0L;$er=0L
foreach($sw in '20us','1ms'){
  $end=@{}
  foreach($j in 0,1){
    $correct=@('01_counts','10_counts')[$j];$wrong=@('10_counts','01_counts')[$j]
    if($CheckRaw){
      $name="Fig3_bit_flip_${j}L_${sw}.csv";$data=(curl.exe -fsSL --connect-timeout 12 --max-time 45 --retry 2 ("https://zenodo.org/records/11099521/files/"+$name+"?download=1")|Out-String)
      if($LASTEXITCODE -ne 0){throw "Download $name"}
      $rows=@($data|ConvertFrom-Csv)
      $ds=[double[]]@($rows|ForEach-Object{[double]$_.xs});[Array]::Sort($ds);$pair=@($ds[0],$ds[-1])
      $oth=@{}
      foreach($field in @('all_shots','FSP_counts','total_counts','00_counts','01_counts','10_counts','11_counts','A_counts')){$oth[$field]=0L}
      foreach($row in $rows){
        $n=[long]$row.total_counts; $nAttempt=[long]$row.all_shots; $ee=[long]$row.'00_counts'+[long]$row.'11_counts'+[long]$row.A_counts;$surv=[long]$row.'01_counts'+[long]$row.'10_counts'
        if($n -ne $surv+$ee -or $nAttempt -ne $n+[long]$row.FSP_counts){throw 'denom'}
        foreach($field in @($oth.Keys)){$oth[$field]+=[long]$row.$field}
        if($pair -contains [double]$row.xs){$time=$row.xs;$ts=$local.sweeps.$sw.endpoints.$time.counts_by_prep."$j";foreach($f in @($oth.Keys)){if([long]$row.$f -ne [long]$ts.$f){throw 'endpoint disagrees'}}}
      }
      foreach($key in $oth.Keys){if($oth[$key] -ne [long]$local.sweeps.$sw.totals_by_prep."$j".$key){throw 'sum disagrees'}}
      $grand+=$oth.all_shots; $kept+=$oth.total_counts;$er+=$oth.'00_counts'+$oth.'11_counts'+$oth.A_counts
      "verified raw $name rows=$($rows.Count) attempts=$($oth.all_shots)"
    }
    foreach($point in $local.sweeps.$sw.endpoints.psobject.Properties){
      $tt=$point.Name;$p=$point.Value;$c=$p.counts_by_prep."$j";$n=[long]$c.total_counts;$a=[long]$c.$correct;$b=[long]$c.$wrong
      $v=$a/$n;$u=$a/($a+$b);$w=[Math]::Sqrt([Math]::Log(640)/(2*$n))
      if(!$end.ContainsKey($tt)){$end[$tt]=@(1.0,1.0,1.0,1.0)}
      $end[$tt][0]*=$v;$end[$tt][1]*=$u;$end[$tt][2]*=[Math]::Max([double]0,[double]($v-$w));$end[$tt][3]*=[Math]::Min([double]1,[double]($v+$w))
    }
  }
  foreach($tt in $end.Keys){$row=$local.sweeps.$sw.endpoints.$tt;$summ=@($row.U,$row.U_survivor_only,$row.U_confidence_interval[0],$row.U_confidence_interval[1]);for($i=0;$i -lt 4;$i++){if([Math]::Abs([Math]::Sqrt($end[$tt][$i])-$summ[$i]) -gt 1e-12){throw 'derived mismatch'}};"$sw $tt U=$($summ[0]), conditional=$($summ[1]), 95%=[$($summ[2]),$($summ[3])]"}
}
if($CheckRaw -and ($grand -ne 6400000 -or $kept -ne 4748323 -or $er -ne 2080326)){throw 'grand totals'}
$n=[int][Math]::Ceiling([Math]::Log(80)/(.05*.05))
if($n -ne 1753 -or 8*$n -ne 14024 -or 4*[Math]::Exp(-$n*.05*.05) -gt .05 -or 4*[Math]::Exp(-($n-1)*.05*.05) -le .05){throw 'prospective bound'}
"PASS raw=$CheckRaw; prospective n per setting=$n, total=$($n*8)"
