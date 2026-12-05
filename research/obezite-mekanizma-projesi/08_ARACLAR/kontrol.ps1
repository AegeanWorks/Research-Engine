<#
  kontrol.ps1 — tur sonu bütünlük denetimi (tek komut)
  T190 (2026-10-10) · Gerekçe: iddia 779

  NEDEN: T150-T189 arasında her turda aynı ~25 satırlık PowerShell bloğunu
  elle yazdım (satır sayısı, max ID, mükerrer, kırık bağlantı, boyut, git).
  Ölçülen maliyet: ~1-1,5K token/tur, saf NAKİL (hiçbir akıl yürütme eklemiyor).

  ONEMLI: yeni bir PowerShell surecinden (orn. Bash'ten) cagirirken:
    powershell -NoProfile -ExecutionPolicy Bypass -File .\08_ARACLAR\kontrol.ps1
    (execution policy varsayilan olarak betikleri engeller -- T193'te bu duvara carpildi)

  KULLANIM:
    .\08_ARACLAR\kontrol.ps1                 # tam denetim
    .\08_ARACLAR\kontrol.ps1 -Yeni 779,783   # ayrıca bu iddiaların varlığını doğrula
    .\08_ARACLAR\kontrol.ps1 -Sessiz         # yalnız SORUN satırlarını yaz

  ÇIKIŞ KODU: 0 = her şey temiz · 1 = en az bir sorun var
#>
param(
    # T207: -File ile cagrildiginda "1,2,3" tek dizge gelir -> string kabul et, sonra ayir
    [string[]]$Yeni = @(),
    [switch]$Sessiz
)

$ErrorActionPreference = 'Stop'
$kok = Split-Path -Parent (Split-Path -Parent $MyInvocation.MyCommand.Path)
Set-Location $kok

$Yeni = @($Yeni | ForEach-Object { $_ -split '[,; ]+' } | Where-Object { $_ -match '^\d+$' } | ForEach-Object { [int]$_ })

$sorun = 0
function Yaz($metin, [switch]$Hep) { if (-not $Sessiz -or $Hep) { Write-Host $metin } }
function Sorun($metin) { $script:sorun++; Write-Host "  ⛔ $metin" -ForegroundColor Red }
function Tamam($metin) { Yaz "  ✅ $metin" }
function Get-VaMatchedFiles($files, [string]$vaNumber) {
    $pattern = '^' + [regex]::Escape($vaNumber) + '(?!\d)'
    @($files | Where-Object { $_.Name -match $pattern })
}

Yaz ""
Yaz "═══ TUR SONU BÜTÜNLÜK DENETİMİ ═══"

# ── 1. DEFTER ─────────────────────────────────────────────────────────────────
Yaz ""
Yaz "1. İDDİA DEFTERİ"
# Chunk dosyalarını birleştir (token tasarrufu için 500'erli parçalar; T381: glob-keşif — 1501-2000 chunk'ı hardcoded-listede-yoktu)
$chunkDosyalar = @(Get-ChildItem "02_LITERATUR\iddia-defteri-[0-9]*.md" -ErrorAction SilentlyContinue | Sort-Object Name | ForEach-Object { $_.FullName })
$defter = @()
foreach ($c in $chunkDosyalar) { if (Test-Path $c) { $defter += Get-Content $c -Encoding UTF8 } }
$curutulmusYol = "02_LITERATUR\iddia-defteri-CURUTULMUS.md"
if (Test-Path $curutulmusYol) { $defter += Get-Content $curutulmusYol -Encoding UTF8 }
$ids = @()
foreach ($satir in $defter) { if ($satir -match '^\| \*\*(\d+)\*\*') { $ids += [int]$matches[1] } }
$max = ($ids | Measure-Object -Maximum).Maximum
$boyutToplam = 0
foreach ($c in $chunkDosyalar) { if (Test-Path $c) { $boyutToplam += (Get-Item $c).Length } }
$boyutToplam = [math]::Round($boyutToplam/1KB,1)
$boyutCurutulmus = if (Test-Path $curutulmusYol) { [math]::Round((Get-Item $curutulmusYol).Length/1KB,1) } else { 0 }
Yaz "  satır: $($ids.Count) · max iddia: $max · boyut: $boyutToplam KB (Chunk'lar) + $boyutCurutulmus KB (Çürütülmüş)"

$mukerrer = $ids | Group-Object | Where-Object { $_.Count -gt 1 }
if ($mukerrer) { Sorun ("MÜKERRER İDDİA: " + (($mukerrer | ForEach-Object { "$($_.Name) ($($_.Count)×)" }) -join ', ')) }
else { Tamam "mükerrer yok" }

if ($Yeni.Count -gt 0) {
    $eksik = $Yeni | Where-Object { $ids -notcontains $_ }
    if ($eksik) { Sorun ("BEKLENEN İDDİA YOK: " + ($eksik -join ', ')) } else { Tamam "beklenen iddialar yerinde ($($Yeni -join ', '))" }
}

# ── 1.5. TABLO LINTER (Markdown Kırılma Kontrolü) ─────────────────────────────
$linterHata = 0
$satirNo = 0
foreach ($satir in $defter) {
    $satirNo++
    if ($satir -match '^\| \*\*\d+\*\*') {
        $temiz = $satir -replace '\\\|', '' -replace '&#124;', '' -replace '\`[^\`]+\`', ''
        $count = ([regex]::Matches($temiz, '\|')).Count
        if ($count -ne 9) {
            $idMatch = [regex]::Match($satir, '\| \*\*(\d+)\*\*')
            $idStr = if ($idMatch.Success) { $idMatch.Groups[1].Value } else { "?" }
            Sorun "TABLO KIRILMASI (Satır $satirNo, ID $idStr): Beklenen 9 '|', bulunan $count."
            $linterHata++
        }
    }
}
if ($linterHata -eq 0) { Tamam "iddia satırlarının tümü 9 boru (pipe) içeriyor (tablo sağlam)" }

# ── 1b. ANA DEFTER ↔ CHUNK UZLAŞMASI (T207'de eklendi, iddia 797) ────────────
# ⛔⛆ NEDEN: T207'de chunk bölme hatası bulundu — iddia 600-608 chunk'lardan DÜŞMÜŞ,
# ve bu betik YALNIZ chunk'ları okuduğu için "✅ mükerrer yok / 785 satır" diyerek
# hatayı GÖRMEDİ. Düşen 9 iddia projenin en yük taşıyanlarıydı: 600 (SGLT2i %72
# silinme) · 606 (Z1'i geçen tek maruziyet: LA) · 607 (akı ≠ stok) · 608 (potasyum
# mimarisi). Bir denetim aracının kendi körlüğü, denetlediği hatadan daha tehlikelidir.
# → Bundan sonra ana defter ile chunk'lar HER TUR karşılaştırılır.
Yaz ""
Yaz "1b. ANA DEFTER ↔ CHUNK UZLAŞMASI"
$anaYol = "02_LITERATUR\iddia-defteri.md"
if (-not (Test-Path $anaYol)) {
    Yaz "  ⚠ ana defter yok → chunk'lar tek kaynak (uzlaşma denetlenemedi)"
} else {
    $anaIds = @(); foreach ($x in (Get-Content $anaYol -Encoding UTF8)) { if ($x -match '^\| \*\*(\d+)\*\*') { $anaIds += [int]$matches[1] } }
    $anaSet = $anaIds | Sort-Object -Unique
    $chunkSet = $ids | Sort-Object -Unique
    $eksik = @($anaSet | Where-Object { $chunkSet -notcontains $_ })
    $fazla = @($chunkSet | Where-Object { $anaSet -notcontains $_ })
    Yaz "  ana defter: $($anaSet.Count) tekil · chunk'lar: $($chunkSet.Count) tekil"
    if ($eksik.Count -gt 0) { Sorun "CHUNK'LARDA EKSİK $($eksik.Count) İDDİA: $($eksik -join ', ') → chunk okuyan AI bunları KAÇIRIR" }
    if ($fazla.Count -gt 0) { Sorun "ANA DEFTERDE EKSİK $($fazla.Count) İDDİA: $($fazla -join ', ')" }
    if ($eksik.Count -eq 0 -and $fazla.Count -eq 0) { Tamam "iki kaynak birebir uzlaşıyor (K-T1 tek ev korundu)" }
}

# ── 2. TUR BAĞLANTILARI ───────────────────────────────────────────────────────
Yaz ""
Yaz "2. TUR BAĞLANTILARI (defterden)"
$ham = ($chunkDosyalar | Where-Object { Test-Path $_ } | ForEach-Object { Get-Content $_ -Encoding UTF8 -Raw }) -join "`n"
$baglar = [regex]::Matches($ham, '\.\./01_SORULAR/(tur-[^\)]+\.md)') | ForEach-Object { $_.Groups[1].Value } | Select-Object -Unique
$kirik = @(); foreach ($b in $baglar) { if (-not (Test-Path (Join-Path "01_SORULAR" $b))) { $kirik += $b } }
Yaz "  bağlantı: $($baglar.Count)"
if ($kirik.Count -gt 0) {
    # VA-61: önceden bilinen tek kırık bağlantı — sorun sayılmaz ama hatırlatılır
    $bilinen = @('tur-85-lac-phe-agrp-katp-ve-egzersiz-metaboliti.md')
    $yeniKirik = $kirik | Where-Object { $bilinen -notcontains $_ }
    foreach ($k in ($kirik | Where-Object { $bilinen -contains $_ })) { Yaz "  ⚠ bilinen kırık (VA-61): $k" }
    if ($yeniKirik) { Sorun ("YENİ KIRIK BAĞLANTI: " + ($yeniKirik -join ', ')) } else { Tamam "yeni kırık bağlantı yok" }
} else { Tamam "kırık bağlantı yok" }

# ── 3. TUR NUMARA ÇAKIŞMASI (K-T4) ────────────────────────────────────────────
Yaz ""
Yaz "3. TUR NUMARA ÇAKIŞMASI (K-T4)"
$turDosyalari = Get-ChildItem "01_SORULAR" -Filter "tur-*.md"
$harita = @{}
foreach ($d in $turDosyalari) {
    if ($d.Name -match '^tur-(\d+)') {
        $n = [int]$matches[1]
        if (-not $harita.ContainsKey($n)) { $harita[$n] = @() }
        $harita[$n] += $d.Name
    }
}
# 00_ARSIV'den taşınan KARANTINA turları hariç tut
$karantinaArsiv = Get-ChildItem "00_ARSIV\KARANTINA-tur-159-183" -Filter "tur-*.md" -ErrorAction SilentlyContinue
if ($karantinaArsiv) {
    $karantinaNames = $karantinaArsiv.Name
    $keys = @($harita.Keys)
    foreach ($key in $keys) {
        $harita[$key] = $harita[$key] | Where-Object { $karantinaNames -notcontains $_ }
    }
    Yaz "  ⚠ 00_ARSIV/KARANTINA-tur-159-183/ turları denetlenmeden atlandı: $($karantinaArsiv.Count) dosya"
}
$cakisma = @($harita.GetEnumerator() | Where-Object { $_.Value.Count -gt 1 })
$maxTur = ($harita.Keys | Measure-Object -Maximum).Maximum
Yaz "  tur dosyası: $($turDosyalari.Count) · max tur: $maxTur"
# TUR 19 önceden var olan çakışma (bu ajanlardan değil)
$yeniCakisma = $cakisma | Where-Object { $_.Name -ne 19 }
foreach ($c in ($cakisma | Where-Object { $_.Name -eq 19 })) { Yaz "  ⚠ bilinen çakışma (önceden): TUR 19" }
if ($yeniCakisma) { foreach ($c in $yeniCakisma) { Sorun "YENİ ÇAKIŞMA TUR $($c.Name): $($c.Value -join ' | ')" } }
else { Tamam "yeni çakışma yok" }

# ── 4. K0 BOYUT TAVANI ────────────────────────────────────────────────────────
Yaz ""
Yaz "4. K0 BOYUT TAVANI (INDEX her oturum tam okunur)"
$ixKB = [math]::Round((Get-Item "INDEX.md").Length/1KB,1)
$tavan = 36
Yaz "  INDEX.md: $ixKB KB (~$([math]::Round($ixKB*1024/4/1000,1))K token) · tavan: $tavan KB"
if ($ixKB -gt $tavan) { Sorun "INDEX TAVANI AŞTI: $ixKB > $tavan KB → DURUM bloğunu ÜZERİNE YAZ (eklemeyin!), tur anlatılarını 00_ARSIV'e taşı" }
else { Tamam "tavan içinde" }

# ── 4.5. K-T7 TEK YAZIM: DURUM BLOĞU SADECE TABLO OLMALI ─────────────────────
Yaz ""
Yaz "4.5. K-T7 TEK YAZIM: DURUM BLOĞU KONTROLÜ"
$indexIcerik = Get-Content "INDEX.md" -Encoding UTF8 -Raw
# DURUM bloğunu bul: "## 📊 DURUM" başlığından "### ⛔⛆ TUZAKLAR" veya sonraki ana başlığa kadar
$baslangic = $indexIcerik.IndexOf("## 📊 DURUM")
if ($baslangic -ge 0) {
    $sonrasi = $indexIcerik.Substring($baslangic)
    # Sonraki ana başlığı bul (TUZAKLAR veya BÖLÜM A)
    $bitis = $sonrasi.IndexOf("### ⛔⛆ TUZAKLAR")
    if ($bitis -lt 0) { $bitis = $sonrasi.IndexOf("# 🔒 BÖLÜM A") }
    if ($bitis -lt 0) { $bitis = $sonrasi.Length }
    $durumBlok = $sonrasi.Substring(0, $bitis)
    $durumSatirlar = ($durumBlok -split "`r?`n").Count
    # Tablo satırlarını say (| ile başlayan satırlar - markdown tablo formatı)
    $tabloSatirlar = [regex]::Matches($durumBlok, '^\s*\|.*\|\s*$', 'Multiline').Count
    # Anlatı satırları = toplam - tablo - başlık/boşluk/ayırıcı
        $anlatiSatirlar = $durumSatirlar - $tabloSatirlar - 4  # başlık, durum satırı, tablo başlığı, ayırıcı payı
    Yaz "  DURUM bloğu: $durumSatirlar satır · tablo: $tabloSatirlar satır · anlatı tahmini: $anlatiSatirlar satır"
        if ($anlatiSatirlar -gt 4) {
        Sorun "K-T7 İHLALİ: DURUM bloğunda $anlatiSatirlar anlatı satırı var (maks 3 izin verilir). Sadece tablo tutun, anlatıları 00_ARSIV/INDEX-durum-ARSIV.md'ye taşı."
    } else { Tamam "DURUM bloğu K-T7 uygun (sadece tablo + az başlık)" }
} else {
    Sorun "DURUM bloğu bulunamadı — INDEX yapısı bozulmuş olabilir"
}
# ── 5. GIT ────────────────────────────────────────────────────────────────────
Yaz ""
Yaz "5. SÜRÜM KONTROLÜ"
$git = Get-Command git -ErrorAction SilentlyContinue
if (-not $git) {
    $aday = "C:\Program Files\Git\cmd\git.exe"
    if (Test-Path $aday) { $git = $aday }
}
if ($git) {
    $gitExe = if ($git -is [string]) { $git } else { $git.Source }
    $durum = & $gitExe status --porcelain 2>&1
    $sonCommit = & $gitExe log -1 --format='%h %s' 2>&1
    Yaz "  son commit: $sonCommit"
    if ($durum) {
        Yaz "  ⚠ işlenmemiş değişiklik: $(($durum | Measure-Object).Count) dosya → commit et"
    } else { Tamam "çalışma ağacı temiz" }
} else { Yaz "  ⚠ git bulunamadı" }

    # ── 6. VA RAPOR DOĞRULAMA ────────────────────────────────────────────────────
    Yaz ""
    Yaz "6. VA RAPOR DOĞRULAMA"
    $vaRaporlar = Get-ChildItem "07_ANALIZ" -Filter "VA*-RAPOR.md" | Sort-Object Name
    $vaSorun = 0
    foreach ($rapor in $vaRaporlar) {
        # VA numarasını çıkar (VA02, VA03, etc.)
        if ($rapor.BaseName -match '^(VA\d+[A-Z]?)') {
            $vaNo = $matches[1]
            $vaNoShort = $vaNo -replace '[A-Z]$', ''  # VA02C -> VA02
        
            # 1. Betik dosyası var mı?
            $betikler = @(Get-VaMatchedFiles @(Get-ChildItem "07_ANALIZ\betik" -Filter "$vaNoShort*.py" -ErrorAction SilentlyContinue) $vaNoShort)
            if (-not $betikler) {
                Sorun "VA RAPOR: $($rapor.Name) → eşleşen betik yok ($vaNoShort*.py)"
                $vaSorun++
                continue
            }
        
            # 2. Betiklerde "BİRİNCİL SONLANIM" veya "ÖNCEDEN BELİRLENMİŞ" var mı?
            $docstringVar = $false
            foreach ($b in $betikler) {
                $icerik = Get-Content $b.FullName -Encoding UTF8 -Raw
                if ($icerik -match 'BİRİNCİL SONLANIM|ÖNCEDEN BELİRLENMİŞ|PRIMARY OUTCOME|PRE-DECLARED') {
                    $docstringVar = $true
                    break
                }
            }
            if (-not $docstringVar) {
                Sorun "VA RAPOR: $($rapor.Name) → betiklerde önceden belirlenmiş birincil sonuç yok ($($betikler.Name -join ', '))"
                $vaSorun++
            }
        
            # 3. Çıktı dosyası var mı?
            $ciktilar = @(Get-VaMatchedFiles @(Get-ChildItem "07_ANALIZ\cikti" -Filter "$vaNoShort*.csv" -ErrorAction SilentlyContinue) $vaNoShort)
            if (-not $ciktilar) {
                Sorun "VA RAPOR: $($rapor.Name) → cikti/ klasöründe çıktı yok ($vaNoShort*.csv)"
                $vaSorun++
            }
        
            # 4. Rapor betikten eski mi (stale)?
            $raporTarih = $rapor.LastWriteTime
            $enYeniBetik = ($betikler | Sort-Object LastWriteTime -Descending)[0]
            if ($raporTarih -lt $enYeniBetik.LastWriteTime) {
                Yaz "  ⚠ STALE: $($rapor.Name) ($raporTarih) < $($enYeniBetik.Name) ($($enYeniBetik.LastWriteTime))"
            }
        }
    }
    if ($vaSorun -eq 0) { Tamam "VA raporları: betik, docstring, çıktı ve tazelik OK" }

    # ── 7. UZAK DEPO GÜVENLİĞİ (T193'te eklendi, iddia 786) ──────────────────────
$ghExe = $null
foreach ($c in @("gh", "C:\Program Files\GitHub CLI\gh.exe")) {
    $f = Get-Command $c -ErrorAction SilentlyContinue
    if ($f) { $ghExe = $f.Source; break }
    if (Test-Path $c) { $ghExe = $c; break }
}
$uzak = (& git remote get-url origin 2>$null)
if (-not $uzak) {
    Sorun "UZAK DEPO YOK — proje tek diskte; disk arızası her şeyi götürür (iddia 785)"
} elseif (-not $ghExe) {
    Yaz "  ⚠ gh bulunamadı → gizlilik denetlenemedi. Kur: winget install GitHub.cli"
    Yaz "    uzak: $uzak"
} else {
    $repo = ($uzak -replace '^https://github\.com/','' -replace '\.git$','')
    $j = & $ghExe api "repos/$repo" 2>$null | ConvertFrom-Json
    if (-not $j) {
        Yaz "  ⚠ API'ye erişilemedi (auth? ağ?) → gizlilik DENETLENEMEDİ, varsayma"
    } else {
        if ($j.private -eq $true) { Tamam "private: true · visibility: $($j.visibility)" }
        else { Sorun "⛔⛆ DEPO PUBLIC! Bu depoda 22 kişisel sağlık dosyası var — DERHAL private yap" }

        $kolab = (& $ghExe api "repos/$repo/collaborators" --jq 'length' 2>$null)
        if ($kolab -and [int]$kolab -gt 1) { Sorun "işbirlikçi sayısı $kolab (>1) — kimin eklendiğini doğrula" }
        else { Tamam "işbirlikçi: yalnız sahip" }

        $dk = (& $ghExe api "repos/$repo/keys" --jq 'length' 2>$null)
        $wh = (& $ghExe api "repos/$repo/hooks" --jq 'length' 2>$null)
        if (($dk -and [int]$dk -gt 0) -or ($wh -and [int]$wh -gt 0)) { Sorun "yan kanal: deploy key=$dk webhook=$wh" }
        else { Tamam "deploy key 0 · webhook 0" }

        # 2FA: token kapsami yetmiyorsa null doner -- "kapali" DEMEK DEGILDIR
        $u = & $ghExe api user 2>$null | ConvertFrom-Json
        if ($u.two_factor_authentication -eq $true) { Tamam "hesap 2FA: açık" }
        elseif ($u.two_factor_authentication -eq $false) { Sorun "hesap 2FA KAPALI → github.com/settings/security" }
        else { Yaz "  ⚠ 2FA okunamadı (token 'user' kapsamı yok) — KAPALI SAYMA, tarayıcıdan bak: github.com/settings/security" }
    }
    # push edilmemis commit
    & git fetch -q origin 2>$null
    $yerel = (& git rev-parse HEAD 2>$null)
    $uzakH = (& git rev-parse origin/main 2>$null)
    if ($yerel -and $uzakH -and $yerel -ne $uzakH) { Yaz "  ⚠ yerel HEAD uzaktan farklı → git push" }
    elseif ($yerel) { Tamam "yerel ↔ uzak eşleşiyor" }
}

    # ── 8. ENVANTERİ SYNC CHECK (K-T5) ────────────────────────────────────────────
    Yaz ""
    Yaz "8. ENVANTERİ SYNC CHECK (K-T5)"
    $envanteri = Get-Content "03_HIPOTEZLER\aday-mekanizma-envanteri.md" -Encoding UTF8
        # Tablonun veri satırlarını bul (| H## | ile başlayan satırlar)
    $tabloSatirlar = @()
    for ($i = 1; $i -lt $envanteri.Count; $i++) {
        $l = $envanteri[$i]
            if ($l -match '^\| H\d+') {
            $tabloSatirlar += $l
        }
    }
    # Eşsiz H ID'lerini çıkar
        $hIds = @()
        foreach ($s in $tabloSatirlar) {
            # Satırdan ID'yi çıkar: | H## | içinden H## kısmı
            $id = $s -replace '^\| |\|$', '' | ForEach-Object { $_.Trim() }
            # Sadece H ile başlayan ID'leri al
            if ($id -match '^H\d+$') {
                $hIds += $id
            }
        }
        $hIds = $hIds | Select-Object -Unique
        # Kartlar klasöründeki dosyalar
        $kartlar = Get-ChildItem "03_HIPOTEZLER\kartlar" -Filter "H*.md"
        $syncSorun = 0
        foreach ($hId in $hIds) {
            # Kart dosyası var mı?
            $kartDosyasi = $kartlar | Where-Object { $_.Name -match "^$hId" }
            if (-not $kartDosyasi) {
                Sorun "ENVANTER: $hId → kartlar/ klasöründe $hId-*.md yok"
                $syncSorun++
                continue
            }
        }
        if ($syncSorun -eq 0) { Tamam "Envanter: tüm H##'lar kartla senkronized" }

        # ── 9. SKILL SENKRONİZASYONU (T203) ──────────────────────────────────────────
    Yaz ""
    Yaz "9. SKILL SENKRONİZASYONU (DRY)"
$syncScript = "08_ARACLAR\sync_skills.ps1"
if (Test-Path $syncScript) {
    & powershell -NoProfile -ExecutionPolicy Bypass -File $syncScript
} else {
    Yaz "  ⚠ $syncScript bulunamadı."
}

# ── 10. K12d UYGULAMASI — kaynaksız D1/E1 (T208, iddia 801) ──────────────
# ★ NEDEN KODDA: K12d T151'de yazıldı ve ÜÇ ajan boyunca (751, 755, 798) ihlal edildi
# — çünkü kural INDEX §A.1'de duruyordu ama **hiçbir araç onu denetlemiyordu.**
# Ders (iddia 800): "her protokol kuralı, denetlenebilir hâle gelene kadar yalnızca bir niyettir."
#
# ⚠ TASARIM: ilk kaba sürüm 6 bulgunun 3'ünde YANLIŞ POZİTİF verdi (%50). Üç kimlik
# sınıfı ayrılınca 0'a indi. Nöbetçiyi sahaya sürmeden önce test et — 797'nin dersi.
#   (1) Literatür : PMID / DOI / PMC / NCT
#   (2) Kendi hesabımız : betik yolu, cikti/*.csv, "CSV ile doğrulandı", "yeniden çalıştır"
#   (3) Yöntem satırı : derece "yöntem/sentez/çıkarım/doğrudan ölçüm/..." ise literatür iddiası değil
# ⚠ GRANDFATHER: K12d iddia 751'de doğdu. <751 eski borçtur → UYARI (alarm yorgunluğu
# olmasın). >=751 → SORUN. Eski borç kapandıkça eşik yükseltilebilir.
Yaz ""
Yaz "10. K12d UYGULAMASI (kaynaksız D1/E1)"
$ESIK = 751
$lit    = 'PMID[:\s]*\d{5,9}|pubmed\.ncbi|doi\.org/10\.|PMC\d{5,}|NCT\d{8}'
$hesap  = '07_ANALIZ/|\.py|cikti/|\.csv|betik|CSV ile|yeniden çalıştır'
$yontem = '\*\*(yöntem|sentez|çıkarım|doğrudan ölçüm|kaynak doğrulama|geri çekilme|protokol|literatür taraması|farmakolojik tarama|öz-düzeltme)'
$k12dYeni = @(); $k12dEski = @()
foreach ($satir in $defter) {
    if ($satir -notmatch '^\| \*\*(\d+)\*\*') { continue }
    $no = [int]$matches[1]
    $alan = $satir -split '\|'
    if ($alan.Count -lt 6) { continue }
    $d = $alan[4]
    # ★ T208 RAFİNASYONU: Kural 7 gereği **aşılmış** dereceler metinde KALIR (~~D1/E1~~ → D3/E3).
    # Üstü çizili alanlar temizlenmezse her Kural-7 düzeltmesi sonsuza kadar alarm verir.
    # (Bu kusuru aracın kendisi, benim 790 tamirimde yakaladı — nöbetçi de denetlenmeli.)
    $d = [regex]::Replace($d, '~~.*?~~', '')
    if ($d -notmatch '\*\*D[1-5]/E[1-3]\*\*') { continue }
    if ($d -notmatch '\*\*D1/|/E1\*\*') { continue }
    if ($satir -match $lit) { continue }
    if ($d -match $hesap)   { continue }
    if ($d -match $yontem)  { continue }
    if ($no -ge $ESIK) { $k12dYeni += $no } else { $k12dEski += $no }
}
if ($k12dEski.Count -gt 0) { Yaz ("  ⚠ eski borç (<$ESIK): $($k12dEski.Count) satır kaynaksız D1/E1 — grandfather, kapandıkça eşiği yükselt") }
if ($k12dYeni.Count -gt 0) { Sorun ("K12d İHLALİ ($($k12dYeni.Count) satır >= $ESIK): $($k12dYeni -join ', ') — D1/E1 derecesi en az bir çözümlenebilir kimlik gerektirir (PMID/DOI/PMC/NCT) ya da derece D3/E3'e düşer") }
else { Tamam "eşik üstünde ($ESIK+) kaynaksız D1/E1 yok" }

# ── 11. AI-START-HERE TAZELİĞİ (T208, iddia 802) ─────────────────────
# ★ NEDEN: AI-START-HERE.md soğuk başlayan her AI'ın **ilk** okuduğu dosya. T208'de
# eskimiş bulundu (T190 diyordu, gerçek T207; 660 iddia diyordu, gerçek 798). T192'nin
# dersi: "kalıcılık dosya sistemi özelliği, bulunabilirlik giriş noktası özelliği" —
# ve **güncellik de öyle.** Elle senkron tutulan bir giriş noktası kesin eskiyecektir.
Yaz ""
Yaz "11. AI-START-HERE TAZELİĞİ"
$ashYol = "AI-START-HERE.md"
if (-not (Test-Path $ashYol)) { Yaz "  ⚠ AI-START-HERE.md yok" }
else {
    $ash = Get-Content $ashYol -Encoding UTF8 -Raw
    $gercekMax = $max
    $gercekTur = $maxTur
    if ($ash -match 'Son tur\**\s*\|\s*\**T?(\d+)') {
        $yaziliTur = [int]$matches[1]
        if ($yaziliTur -lt $gercekTur) { Sorun "AI-START-HERE eskimis: 'Son tur T$yaziliTur' yazıyor, gerçek T$gercekTur" }
        else { Tamam "son tur güncel (T$yaziliTur)" }
    } else { Yaz "  ⚠ 'Son tur' satırı ayrıştırılamadı" }
    # T209 iki duzeltme:
    # (a) onceki surum +-5 tolerans taniyordu -> AI-START-HERE 5 iddia geride kalabiliyor,
    #     798 vs 803 (fark TAM 5) SESSIZCE geciyordu. kontrol.ps1 bir TUR SONU denetimi;
    #     tur sonunda giris noktasi guncel OLMALI -> tolerans 0.
    # (b) ★ Ve tolerans kaldirilinca kendi BIRIM HATASI ortaya cikti: denetim dosyadan
    #     SAYIyi okuyup gercek MAX ile karsilastiriyordu. Defterde bosluk var (805 iddia,
    #     max 807) -> ikisi ayri buyukluk. Tolerans bu uyusmazligi MASKELIYORDU.
    #     Artik her iki sayi kendi karsiligiyla kiyaslanir.
    if ($ash -match 'Aktif iddia\**\s*\|\s*\**(\d+)\**\s*\(max\s*\**(\d+)') {
        $yaziliSayi = [int]$matches[1]
        $yaziliMax  = [int]$matches[2]
        $gercekSayi = $ids.Count
        if ($yaziliSayi -ne $gercekSayi -or $yaziliMax -ne $gercekMax) {
            Sorun "AI-START-HERE eskimis: '$yaziliSayi (max $yaziliMax)' yazıyor, gerçek $gercekSayi (max $gercekMax)"
        } else { Tamam "iddia sayısı güncel ($yaziliSayi, max $yaziliMax)" }
    } elseif ($ash -match 'Aktif iddia\**\s*\|\s*\**(\d+)') {
        Sorun "AI-START-HERE 'Aktif iddia' satırı '(max N)' taşımıyor — biçim bozulmuş, denetlenemiyor"
    }
    if ($ash -match '01_SORULAR/\**\s*\|?\s*$' -or $ash -match 'T159-T183[^|]*\|[^|]*\|\s*01_SORULAR') {
        Sorun "AI-START-HERE: T159-T183 için '01_SORULAR/' diyor — dosyalar 00_ARSIV/KARANTINA-tur-159-183/'te"
    }
}

# ── 12. TÜRETİLMİŞ DOSYA TAZELİĞİ (T209, iddia 804) ──────────────────────────
# ★ NEDEN: T207'de chunk'lardan **iddia 600-608 düştü** ve bu betik o zaman yalnız
# chunk'ları okuduğu için hatayı GÖREMEDİ (iddia 797). Kök neden türetilmiş verinin
# ELLE bakılmasıydı. Artık `uret.py` onları ana defterden üretiyor ve bu denetim her
# tur yeniden üretip diskle karşılaştırıyor — ayrışma varsa SORUN.
# → "İki kaynak" deseni (K-T1 tek ev) artık sessizce tekrarlayamaz.
Yaz ""
Yaz "12. TÜRETİLMİŞ DOSYA TAZELİĞİ"
$uretYol = Join-Path "08_ARACLAR" "uret.py"
if (-not (Test-Path $uretYol)) {
    Yaz "  ⚠ uret.py yok — türetilmiş dosyalar denetlenemedi"
} else {
    $py = Get-Command python -ErrorAction SilentlyContinue
    if (-not $py) {
        Yaz "  ⚠ python bulunamadı — türetilmiş dosyalar denetlenemedi"
    } else {
        $env:PYTHONIOENCODING = "utf-8"
        $cikti = & python $uretYol --kontrol 2>&1
        $kod = $LASTEXITCODE
        $kayipsiz = ($cikti | Select-String -Pattern "KAYIPSIZLIK TESTI: GECTI" -Quiet)
        if (-not $kayipsiz) {
            Sorun "uret.py KAYIPSIZLIK TESTİ BAŞARISIZ — bölme satır kaybediyor veya çoğaltıyor"
        } elseif ($kod -eq 0) {
            Tamam "türetilmiş dosyalar ana defterle güncel (chunk + 2 indeks; sayı için uret.py --kontrol)"
        } else {
            $ayr = @($cikti | Select-String -Pattern "AYRISMIS" | ForEach-Object { ($_.ToString().Trim() -split "\s+")[0] })
            Sorun "TÜRETİLMİŞ DOSYA ESKİMİŞ ($($ayr.Count)): $($ayr -join ', ') → çözüm: python 08_ARACLAR/uret.py"
        }
    }
}


# ── 13. ÇÖKÜŞ ÇAĞLAYANI (T209, iddia 806) ────────────────────────────────────
# ★ NEDEN: defterde "bu iddianın dayanağı çöktü" mekanizması yoktu. 671'in kaynağı
# influenza makalesi çıkınca ona bağlı Ç-29'u ELLE aramak zorunda kaldım. `Bağlı`
# sütunu zaten var → geçersiz kılınan X'i anan her Y'nin Durum/Aleyhte sütununda şerh
# olmalı. ★★ Ölçüt kabul edilmeden boşluğu ölçüldü: şerh tabanı %60, bağımlı küme %100
# (p≈3e-11) → test boş değil. ★★★ Bu denetim BUGÜN SIFIR buluyor: §10 iki ihlal, §12
# ayrışma buldu, §13 hiçbir şey — yani pratik zaten doğruydu, bu bir GERİLEME nöbetçisi.
Yaz ""
Yaz "13. ÇÖKÜŞ ÇAĞLAYANI (geçersiz iddiayı anan şerhsiz satır)"
$cokusYol = Join-Path "08_ARACLAR" "cokus.py"
if (-not (Test-Path $cokusYol)) {
    Yaz "  ⚠ cokus.py yok — çöküş çağlayanı denetlenemedi"
} else {
    $py13 = Get-Command python -ErrorAction SilentlyContinue
    if (-not $py13) {
        Yaz "  ⚠ python bulunamadı — çöküş çağlayanı denetlenemedi"
    } else {
        $env:PYTHONIOENCODING = "utf-8"
        $c13 = & python $cokusYol
        $k13 = $LASTEXITCODE
        $ozet = ($c13 | Select-String -Pattern "^iddia " | Select-Object -First 1 | ForEach-Object { $_.ToString().Trim() })
        if ($k13 -eq 0) {
            Tamam "geçersiz iddiayı anan her satır şerh taşıyor ($ozet)"
        } else {
            $cift = @($c13 | Select-String -Pattern "serhsiz \|" | ForEach-Object { $_.ToString().Trim() })
            Sorun "ÇÖKÜŞ ŞERHSİZ ($($cift.Count)): $($cift -join ' ; ') → bağımlı satıra şerh düş (Kural 7)"
        }
    }
}

# ── ÖZET ──────────────────────────────────────────────────────────────────────
Write-Host ""
if ($sorun -eq 0) {
    Write-Host "═══ ✅ TEMİZ — $($ids.Count) iddia (max $max), $maxTur tur, INDEX $ixKB KB ═══" -ForegroundColor Green
    exit 0
} else {
    Write-Host "═══ ⛔ $sorun SORUN VAR ═══" -ForegroundColor Red
    exit 1
}



