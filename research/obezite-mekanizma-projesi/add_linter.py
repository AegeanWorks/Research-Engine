import io

# utf-8-sig preserves the BOM
with io.open("08_ARACLAR/kontrol.ps1", "r", encoding="utf-8-sig") as f:
    content = f.read()

target = "    if ($eksik) { Sorun (\"BEKLENEN İDDİA YOK: \" + ($eksik -join ', ')) } else { Tamam \"beklenen iddialar yerinde ($($Yeni -join ', '))\" }\n}"
replacement = target + r"""

# ── 1.5. TABLO LINTER (Markdown Kırılma Kontrolü) ─────────────────────────────
$linterHata = 0
$satirNo = 0
foreach ($satir in $defter) {
    $satirNo++
    if ($satir -match '^\| \*\*\d+\*\*') {
        $temiz = $satir -replace '\\|', '' -replace '&#124;', '' -replace '\`[^\`]+\`', ''
        $count = ([regex]::Matches($temiz, '\|')).Count
        if ($count -ne 9) {
            $idMatch = [regex]::Match($satir, '\| \*\*(\d+)\*\*')
            $idStr = if ($idMatch.Success) { $idMatch.Groups[1].Value } else { "?" }
            Sorun "TABLO KIRILMASI (Satır $satirNo, ID $idStr): Beklenen 9 '|', bulunan $count."
            $linterHata++
        }
    }
}
if ($linterHata -eq 0) { Tamam "iddia satırlarının tümü 9 boru (pipe) içeriyor (tablo sağlam)" }"""

content = content.replace(target, replacement)

with io.open("08_ARACLAR/kontrol.ps1", "w", encoding="utf-8-sig") as f:
    f.write(content)
print("Done")
