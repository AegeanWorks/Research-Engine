<#
  pmid.ps1 — kaynak kimliği doğrulama + GERİ ÇEKİLME taraması (K12 / K12b otomatik)
  T190 (2026-10-10) · Gerekçe: iddia 779

  NEDEN: T150-T189 arasında Europe PMC sorgularını her seferinde elle kurdum.
  Ölçülen maliyet: ~500-1000 token/doğrulama. Ama daha önemlisi KALİTE:
    · T150'de 32 kaynak kimliğinin %37,5'i yanlış çıktı (iddia 762)
    · T150'de İKİ GERİ ÇEKİLMİŞ kaynak bulundu (de Los Heros 2014, Zhang 2016)
    · K12b: "PMID taraması tek başına yetersizdir" (iddia 742)
  Bu betik geri-çekilme kontrolünü OTOMATİK yapar — elle yapıldığında atlanıyor.

  KULLANIM:
    .\08_ARACLAR\pmid.ps1 22959954,21663641
    .\08_ARACLAR\pmid.ps1 -Defter                # defterdeki TÜM PMID'leri tara
    .\08_ARACLAR\pmid.ps1 -Defter -YalnizGeriCekilme   # yalnız geri çekilmişleri göster
    .\08_ARACLAR\pmid.ps1 -Baslik "Lowering dietary linoleic acid"   # başlıktan PMID bul

  ⚠ K12 HATIRLATMASI: bu betik PMID'in NE OLDUĞUNU söyler, iddianın DOĞRU olduğunu
  söylemez. Başlık/dergi uyuyor diye içerik doğrulanmış sayılmaz — özeti okumak gerekir.
  (T150'de PMID doğru olup İÇERİĞİ yanlış okunan vakalar vardı: iddia 748.)
#>
param(
    [Parameter(Position=0)][string[]]$Pmid = @(),
    [switch]$Defter,
    [switch]$YalnizGeriCekilme,
    [string]$Baslik = ''
)

# ⚠ T207 DÜZELTMESİ: -File ile çağrıldığında "1,2,3" tek dizge olarak gelir (dizi değil).
# Virgül/boşluk içeren öğeleri ayır — yoksa tek bir uydurma PMID gibi davranır.
if ($Pmid.Count -gt 0) {
    $Pmid = @($Pmid | ForEach-Object { $_ -split '[,; ]+' } | Where-Object { $_ -match '^\d{5,9}$' })
}

$ErrorActionPreference = 'Stop'
$kok = Split-Path -Parent (Split-Path -Parent $MyInvocation.MyCommand.Path)
Set-Location $kok
$API = "https://www.ebi.ac.uk/europepmc/webservices/rest/search"

function Sorgula($query, $tip = 'lite') {
    $url = "$API`?query=$([uri]::EscapeDataString($query))&resultType=$tip&pageSize=100&format=json"
    try { return (Invoke-RestMethod -Uri $url -TimeoutSec 45) } catch { Write-Host "  ⛔ API hatası: $_" -ForegroundColor Red; return $null }
}

# ── Başlıktan arama ───────────────────────────────────────────────────────────
if ($Baslik) {
    Write-Host ""
    Write-Host "BAŞLIK ARAMASI: `"$Baslik`""
    $r = Sorgula "TITLE:`"$Baslik`""
    if ($r.resultList.result) {
        foreach ($k in $r.resultList.result) {
            Write-Host ("  {0,-10} {1,-22} {2,-32} {3}" -f $k.pmid, $k.authorString.Split(',')[0], $k.journalTitle, $k.pubYear)
            Write-Host "             $($k.title)"
        }
    } else { Write-Host "  (sonuç yok)" }
    exit 0
}

# ── Defterden tüm PMID'leri çıkar ─────────────────────────────────────────────
if ($Defter) {
    $ham = Get-Content "02_LITERATUR\iddia-defteri.md" -Encoding UTF8 -Raw
    $Pmid = [regex]::Matches($ham, 'pubmed\.ncbi\.nlm\.nih\.gov/(\d+)') | ForEach-Object { $_.Groups[1].Value } | Select-Object -Unique
    Write-Host ""
    Write-Host "DEFTERDEN ÇIKARILAN TEKİL PMID: $($Pmid.Count)"
}

if ($Pmid.Count -eq 0) { Write-Host "Kullanım: .\08_ARACLAR\pmid.ps1 <pmid,...> | -Defter | -Baslik `"...`""; exit 1 }

# ── 1. GERİ ÇEKİLME TARAMASI (K12b) — önce bu, çünkü en kritik ────────────────
Write-Host ""
Write-Host "═══ 1. GERİ ÇEKİLME TARAMASI (K12b) ═══"
$geriCekilmis = @()
for ($i = 0; $i -lt $Pmid.Count; $i += 30) {
    $parti = $Pmid[$i..([Math]::Min($i+29, $Pmid.Count-1))]
    $q = "(" + (($parti | ForEach-Object { "EXT_ID:$_" }) -join " OR ") + ") AND PUB_TYPE:`"Retracted Publication`""
    $r = Sorgula $q
    if ($r.hitCount -gt 0) { $geriCekilmis += $r.resultList.result }
}
if ($geriCekilmis.Count -eq 0) {
    Write-Host "  ✅ $($Pmid.Count) PMID'in hiçbiri geri çekilmemiş" -ForegroundColor Green
} else {
    foreach ($g in $geriCekilmis) {
        Write-Host "  ⛔⛆ GERİ ÇEKİLMİŞ: PMID $($g.pmid) — $($g.title)" -ForegroundColor Red
        Write-Host "       $($g.journalTitle) $($g.pubYear)"
    }
}
Write-Host ""
Write-Host "  ⚠ K12b: bu tarama YALNIZCA PMID alanını görür. Geri çekilmiş bir kaynak"
Write-Host "    metinde sadece 'Yazar YIL' olarak anılıyorsa BU TARAMA ONU GÖREMEZ."
Write-Host "    (T150'de tam böyle oldu: 97/97 temiz çıktı, ama iki geri çekilmiş kaynak vardı.)"

if ($YalnizGeriCekilme) { exit $(if ($geriCekilmis.Count) {1} else {0}) }

# ── 2. KİMLİK DÖKÜMÜ ─────────────────────────────────────────────────────────
Write-Host ""
Write-Host "═══ 2. KİMLİK DÖKÜMÜ ═══"
$bulunan = @{}
for ($i = 0; $i -lt $Pmid.Count; $i += 30) {
    $parti = $Pmid[$i..([Math]::Min($i+29, $Pmid.Count-1))]
    $q = "(" + (($parti | ForEach-Object { "EXT_ID:$_" }) -join " OR ") + ")"
    $r = Sorgula $q
    if ($r.resultList.result) { foreach ($k in $r.resultList.result) { $bulunan[$k.pmid] = $k } }
}
foreach ($p in $Pmid) {
    if ($bulunan.ContainsKey($p)) {
        $k = $bulunan[$p]
        $gc = if ($geriCekilmis.pmid -contains $p) { " ⛔GERİ ÇEKİLMİŞ" } else { "" }
        Write-Host ("  {0,-10} {1,-18} {2,-30} {3}{4}" -f $p, ($k.authorString -split ',')[0], ($k.journalTitle -replace '(.{28}).+','$1…'), $k.pubYear, $gc)
        Write-Host "             $($k.title)"
    } else {
        Write-Host "  $p  ⛔ BULUNAMADI (Europe PMC'de kayıt yok)" -ForegroundColor Red
    }
}

Write-Host ""
Write-Host "═══ ÖZET: $($Pmid.Count) sorgulandı · $($bulunan.Count) bulundu · $($geriCekilmis.Count) geri çekilmiş ═══"
Write-Host "⚠ Kimlik doğru olması İÇERİĞİN doğru okunduğunu göstermez (iddia 748). Özeti oku."
