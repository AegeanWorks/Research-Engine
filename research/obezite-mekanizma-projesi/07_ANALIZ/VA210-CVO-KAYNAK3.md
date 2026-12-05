# VA210 — CVO kaynakça çeşitlendi (3. tur); matris v146

**Tarih:** 2026-11-24
**Kural:** Ledger'a yazmaz; CVO'lar susama, tuz ve bağışıklık sensörleri.

## 1. Denetim

Denetim sıfırdan çalıştırıldı; `mek:CVO` 14 kaynaklı en düşük gruptaydı. EPMC tek kayıt HTTPS GET ile doğrulama, üç yeni kaynak:

| PMID | Tür | Bulgular |
|---|---|---|
| **42568179** | Sıçan | **CRISPR Agtr1a knockout**; CVO anjiyotensin reseptörleri susama ve kan basıncını düzenliyor |
| **42472974** | Gerbil | **4 hafta** dehidratsiyon; SFO astrosit GFAP plastisitesi + SON VP/OT |
| **42749783** | Balık/fare/insan | CVO'lerde (area postrema, koroid pleksus) **Cochlin** ekstraselüler matris proteini, antibakteriyel savunma |

Sonuç: farklı kaynak sayısı **14 → 17**; 4 kenar eklendi.

## 2. CVO'nun üç yüzü

Bu tur CVO'yu üç farklı işlevde gösteriyor: **susama/kan basıncı sensörü** (Agtr1a), **dehidratsiyonda plastik glial yapı** (SFO GFAP), ve **bariyer bağışıklık savunması** (Cochlin). Düğüm tek bir "kan–beyin penceresi" olmaktan çıkıp çok işlevli bir yapı olarak netleşiyor — VA193'te GLP1R devre ayrışması, VA197'de CBF ayrışması gibi.

42472974'teki 4 haftalık dehidratsiyon `TEMPORAL_CONTEXT` kenarı kazandırdı.

## 3. Dürüst kısıt

- Hiçbir kayıt **fruktoz veya metabolik yük test etmiyor**; CVO fizyolojik sensör biyolojisi, merkezî iddiaya **dolaylı** bağlantı; kapsam notu kaydedildi.
- 42568179 ve 42472974 hayvan; 42749783 balık/fare/insan.

## 4. Graf ve matris v146

| Ölçü | VA209 | VA210 |
|---|---|---|
| Kenar | 1122 | **1126** (+4) |
| Düğüm | 609 | **612** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 86833.0 > iştah 39338.6 > hipotalamus 33996.4 > leptin 25426.5 > POMC-AgRP 17387.5 > inflamasyon 14771.9.

## 5. AIKit iç-işleyiş bulgusu

43 uygulamanın ardından, kaynak eklemenin düğümün **iç farklılaşmasını** artırdığı bir kez daha görüldü: CVO artık en az dört ayrı işlevi (insülin sinyali, fenestre damar, GLP1R devreleri, susama/bağışıklık) kapsıyor. Tek bir "CVO etkisi X'tir" cümlesi imkânsız. Graf bu farklılaşmayı ayrı kenar tipleriyle koruyor — kuralın kalıcı katkısı, iddiayı basitleştirmemek.

## 6. VA44 → VA210 zinciri

VA44–VA209 → **VA210: CVO 14→17 kaynağa çıkarıldı (Agtr1a susama, 4 hafta SFO plastisitesi, Cochlin bariyer savunması; dolaylı bağlantı notu); 1126 kenar/612 düğüm; matris v146**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va210_cvo_kaynak3.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
