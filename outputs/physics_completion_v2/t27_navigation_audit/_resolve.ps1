
param([string]$NavDir, [string]$OutFile)
$ErrorActionPreference = 'Stop'
$sh = New-Object -ComObject WScript.Shell
$rows = @()
Get-ChildItem -LiteralPath $NavDir -Filter *.lnk -Recurse | ForEach-Object {
    $t = $null
    try { $t = $sh.CreateShortcut($_.FullName).TargetPath } catch { $t = $null }
    $exists = $false
    if ($t -and (Test-Path -LiteralPath $t)) { $exists = $true }
    $rows += [pscustomobject]@{ category=$_.Directory.Name; link=$_.Name; target=$t; exists=$exists }
}
$rows | ConvertTo-Json -Depth 3 | Set-Content -LiteralPath $OutFile -Encoding UTF8
