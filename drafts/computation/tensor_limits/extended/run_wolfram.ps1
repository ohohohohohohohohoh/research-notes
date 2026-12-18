[CmdletBinding()]
param(
    [string]$WolframScript = 'C:\Program Files\Wolfram Research\WolframScript\wolframscript.exe'
)
$ErrorActionPreference = 'Stop'
$cases = @(
    [PSCustomObject]@{File = 'verify_batch';        Log = 'batch_validation';    Count = 22},
    [PSCustomObject]@{File = 'verify_recurrence';   Log = 'rnn_validation';      Count = 32},
    [PSCustomObject]@{File = 'verify_circuits';     Log = 'circuits_validation'; Count = 14},
    [PSCustomObject]@{File = 'verify_scalar_exact'; Log = 'scalar_validation';   Count = 33},
    [PSCustomObject]@{File = 'verify_extended';     Log = 'validation';          Count = 38},
    [PSCustomObject]@{File = 'verify_metrics';      Log = 'metrics_validation'; Count = 19},
    [PSCustomObject]@{File = 'verify_common';       Log = 'common_validation';  Count = 26}
)
$exe = (Get-Command -Name $WolframScript -CommandType Application -ErrorAction Stop).Source
$dest = Join-Path -Path $PSScriptRoot -ChildPath 'recheck'
New-Item -ItemType Directory -Path $dest -Force | Out-Null
$passed = 0
foreach ($item in $cases) {
    $src = Join-Path -Path $PSScriptRoot -ChildPath ('code/' + $item.File + '.wl')
    $ref = Join-Path -Path $PSScriptRoot -ChildPath ('data/' + $item.Log + '.txt')
    $out = Join-Path -Path $dest -ChildPath ($item.Log + '.txt')
    Write-Output ('Running ' + $item.File + '.wl')
    $lines = @(& $exe -file $src)
    $status = $LASTEXITCODE
    Set-Content -LiteralPath $out -Value $lines -Encoding UTF8
    $checks = @($lines | Where-Object { $_ -match '^PASS ' })
    $want = @(Get-Content -LiteralPath $ref -Encoding UTF8 | Where-Object { $_ -match '^PASS ' })
    $done = @($lines | Where-Object { $_ -match ('^DONE ' + $item.Count + ' ') })
    if (($status -ne 0) -or ($checks.Count -ne $item.Count) -or ($done.Count -ne 1) -or
        ($lines -match 'FAIL|::') -or (($checks -join '|') -cne ($want -join '|'))) {
        throw ('Wolfram check failed. See ' + $out)
    }
    Write-Output $done
    $passed += $checks.Count
}
if ($passed -ne 184) { throw 'Unexpected number of passing checks.' }
Write-Output ("All $passed checks passed. New logs in " + $dest)
