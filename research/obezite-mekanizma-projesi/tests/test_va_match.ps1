$ErrorActionPreference = 'Stop'
$projectRoot = Split-Path -Parent $PSScriptRoot
$tokens = $null
$errors = $null
$ast = [System.Management.Automation.Language.Parser]::ParseFile(
    (Join-Path $projectRoot '08_ARACLAR/kontrol.ps1'), [ref]$tokens, [ref]$errors)
if ($errors.Count -ne 0) { throw 'Could not parse kontrol.ps1' }
$function = $ast.Find({ param($node)
    $node -is [System.Management.Automation.Language.FunctionDefinitionAst] -and
        $node.Name -eq 'Get-VaMatchedFiles'
}, $true)
if (-not $function) { throw 'VA filename matcher is missing' }
Invoke-Expression $function.Extent.Text

$files = @('va30_model.py', 'VA30B_extra.py', 'va300_other.py', 'va301_other.py',
           'va02_analysis.py', 'va02C_extra.py', 'va020_other.py') |
    ForEach-Object { [pscustomobject]@{ Name = $_ } }
$matched30 = @(Get-VaMatchedFiles $files 'VA30' | ForEach-Object { $_.Name })
$matched02 = @(Get-VaMatchedFiles $files 'VA02' | ForEach-Object { $_.Name })
if (($matched30 -join ',') -ne 'va30_model.py,VA30B_extra.py') { throw 'VA30 matched the wrong files' }
if (($matched02 -join ',') -ne 'va02_analysis.py,va02C_extra.py') { throw 'VA02 matched the wrong files' }
Write-Host 'VA numeric boundaries and lettered variants: OK'
