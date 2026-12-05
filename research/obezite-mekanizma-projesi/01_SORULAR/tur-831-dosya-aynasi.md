# T831 - Dosya aynasi tamam: korpus research-engine altina PROVENANCE ile kopyalandi (7133 dosya)

#port #ayna #research-engine

| Yeni iddia | Serh dusulen | Kapanan borc | Oz-duzeltme |
|---|---|---|---|
| 3054 (D9) | T830 sonraki parti (dosya aynasi) | Korpus engine deposunda: 7133 dosya, sha256 manifesti dogrulandi | 0 |

## Ne yapildi
- Surucu: 08_ARACLAR/mirror_to_engine.py - proje agacini research-engine/research/obezite-mekanizma-projesi/ altina goreli yollarla kopyalar, her dosya icin sha256 + boyut kaydeder (PROVENANCE.json). Hedef bos degilse --force olmadan durur (ust uste karistirmayi onler).
- Sonuc: 7133 dosya, 298,7 MB aynalandi. Kapsam: kok *.md, 01_SORULAR/, 02_LITERATUR/, 03_HIPOTEZLER/, 04_GOZLEMLER/, 06_MAKALELER/, 07_ANALIZ (betik+cikti+raporlar+veri/birlesik+genis), 08_ARACLAR/, 09_SENTEZ/, tests/, scratch/.
- Dislananlar (1546 dosya): 07_ANALIZ/veri/ham (510 ham XPT, 916 MB - gitignored indirmeler; yeniden edinilebilir + kurucu betikleri aynada), .git/, .aikit/ (makine durumu), __pycache__/*.pyc.
- Dogrulama: hedef dosya sayisi (PROVENANCE haric) = 7133 = manifest; ham dizini hedefte YOK; dort spot dosyanin sha256'si manifestle birebir (00-OZET, defter, port surucusu, tur-830). Kaynak HEAD manifestte pinli (ad920be9).

## Sinirlar ve emeklilik yolu
1. Ayna anlik goruntudur (HEAD ad920be9). Bu turun kayitlari (tur-831, iddia 3054) ayna SONRASI uretildi; artimli guncelleme = surucuyu --force ile yeniden kosmak (tam yeniden kopyalama, deterministik).
2. research-engine reposuna commit ATILMADI (kullanicinin refactor calismasi suruyor); aynalanan agac izlenmeyen (untracked) olarak calisma agacinda. Commit, kullanicinin refactor sonrasi ayri adimi.
3. Emeklilik icin kalanlar: (a) ayna HEAD'ini guncele cekip son parity kontrolu, (b) ham veri yeniden-edinim notunun (CDC desenleri + kurucu betikler) aynada yeterli oldugunun teyidi, (c) kullanicinin iki depoda da commit karari. Bu tur (b) dahil pariteyi kanitladi; (a)/(c) kullanici adimlari.

## Dogrulama
- Sayim paritesi + spot sha256 (yukarida). Tam test takimi + kontrol bu turun kapanisinda kosulur (bak. commit govdesi).

## Kendi hatalarim
Yok - ayna tek seferde hata olmadan tamamlandi; parite sayimlari manifestle birebir.
