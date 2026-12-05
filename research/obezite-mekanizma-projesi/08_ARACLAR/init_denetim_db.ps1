$files = Get-ChildItem -Path 01_SORULAR -Filter "tur-*.md"
$turs = @()
foreach ($file in $files) {
    if ($file.Name -match 'tur-(\d+)') {
        $id = [int]$matches[1]
        $turs += [PSCustomObject]@{
            ID = $id
            Dosya = $file.Name
            Durum = 'Bekliyor'
            Sonuc = ''
            Notlar = ''
        }
    }
}
$turs = $turs | Sort-Object ID
$turs | Export-Csv -Path "01_SORULAR\tur-denetim-katalogu.csv" -NoTypeInformation -Encoding UTF8
Write-Host "$($turs.Count) tur dosyası kataloğa yazıldı: 01_SORULAR\tur-denetim-katalogu.csv"
