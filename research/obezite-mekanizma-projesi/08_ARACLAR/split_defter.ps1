$sourceFile = '02_LITERATUR\iddia-defteri.md'
$activeFile = '02_LITERATUR\iddia-defteri-AKTIF.md'
$quarantineFile = '02_LITERATUR\iddia-defteri-CURUTULMUS.md'

$lines = Get-Content -Path $sourceFile -Encoding UTF8

$activeLines = @()
$quarantineLines = @()

$quarantineKeywords = @('falsified', 'geri çekildi', 'geçersiz', 'çürütüldü', 'yanlýþlandý', 'replike edilemedi')

foreach ($line in $lines) {
    if ($line -match '^\|\s*\*\*\d+\*\*\s*\|') {
        $cols = $line -split '\|'
        if ($cols.Length -ge 7) {
            $hukum_col = $cols[6].ToLower()
            $yon_col = $cols[5].ToLower()
            
            $is_quarantined = $false
            foreach ($kw in $quarantineKeywords) {
                if ($hukum_col.Contains($kw) -or $yon_col.Contains($kw)) {
                    $is_quarantined = $true
                    break
                }
            }
            
            if ($is_quarantined) {
                $quarantineLines += $line
            } else {
                $activeLines += $line
            }
        } else {
            $activeLines += $line
        }
    } else {
        $activeLines += $line
        $quarantineLines += $line
    }
}

[IO.File]::WriteAllLines((Resolve-Path -Path '02_LITERATUR').Path + '\iddia-defteri-AKTIF.md', $activeLines, [Text.Encoding]::UTF8)
[IO.File]::WriteAllLines((Resolve-Path -Path '02_LITERATUR').Path + '\iddia-defteri-CURUTULMUS.md', $quarantineLines, [Text.Encoding]::UTF8)

Write-Host "Total lines: $($lines.Length)"
Write-Host "Active lines: $($activeLines.Length)"
Write-Host "Quarantine lines: $($quarantineLines.Length)"
