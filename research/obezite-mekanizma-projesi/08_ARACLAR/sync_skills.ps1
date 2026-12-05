<#
  sync_skills.ps1 — Ajanlar Arası Şizofreni (Uyumsuzluk) Önleyici
  T203 (2026-10-10)
  
  NEDEN: Antigravity (.agents), Claude Code (.claude) ve Cursor (.cursor) gibi 
  farklı yapay zeka araçları kendi "skills" (yetenek) klasörlerini kullanıyor.
  Bir kuralı birinde güncelleyip diğerini unutursak, ajanlar arasında kural uyumsuzluğu çıkar.
  
  ÇÖZÜM (DRY):
  Sistem yalnızca `.agents/skills/` dizinini "Source of Truth" (Gerçeğin Tek Kaynağı) kabul eder.
  Bu script, .agents içindeki her şeyi .claude ve diğer bilinen klasörlere kopyalayarak EZER.
#>

$ErrorActionPreference = 'Stop'
$kok = Split-Path -Parent (Split-Path -Parent $MyInvocation.MyCommand.Path)
Set-Location $kok

$sourceDir = ".agents\skills"
$targetDirs = @(".claude\skills", ".cursor\skills")

if (-not (Test-Path $sourceDir)) {
    Write-Host "  ⚠ $sourceDir bulunamadı, senkronizasyon atlandı."
    exit 0
}

$degisiklikYapildi = $false

foreach ($target in $targetDirs) {
    # Eğer hedef ajan klasörünün kök dizini (örn: .claude) projemizde varsa:
    $targetRoot = Split-Path -Parent $target
    if (Test-Path $targetRoot) {
        if (-not (Test-Path $target)) {
            New-Item -ItemType Directory -Path $target -Force | Out-Null
        }
        
        # Mirror: Kopyalama (Mirror) - Fazlalıkları siler, yeni/değişenleri kopyalar
        $robocopyArgs = @($sourceDir, $target, "/MIR", "/NJH", "/NJS", "/NDL", "/NC", "/NS", "/NP")
        $p = Start-Process robocopy -ArgumentList $robocopyArgs -Wait -NoNewWindow -PassThru
        
        # Robocopy exit codes: 1 = One or more files were copied successfully, 2 = Extra files deleted, etc.
        # 0 = No change
        if ($p.ExitCode -gt 0 -and $p.ExitCode -lt 8) {
            Write-Host "  ✅ $target senkronize edildi (DRY kuralı uygulandı)."
            $degisiklikYapildi = $true
        }
    }
}

if (-not $degisiklikYapildi) {
    Write-Host "  ✅ Skill'ler zaten senkronize (.agents = SoT)."
}
