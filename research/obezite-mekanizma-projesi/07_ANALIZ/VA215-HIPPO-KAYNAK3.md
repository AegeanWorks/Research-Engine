# VA215 — Hipokampus kaynakça çeşitlendi (3. tur); matris v151

**Tarih:** 2026-11-24
**Kural:** Ledger'a yazmaz; 1 haftalık HFD, 8 haftalığını fenokopiliyor.

## 1. Denetim

Denetim sıfırdan çalıştırıldı; `mek:hipokampus` 14 kaynaklı **son** düğümdü. EPMC tek kayıt HTTPS GET (timeout/503 sonrası) ile doğrulama, üç yeni kaynak:

| PMID | Tür | Bulgular |
|---|---|---|
| **42421661** | Sıçan | 14 gün yüksek-şeker/yağ diyet + **48 saat diyet çekilmesi**; hipokampal oksidatif stres ve iltihap |
| **42763948** | Fare | BVRA eksikliği **cinsiyet ve beyin bölgesi özgü**; 1 hafta HFD kortikal insülin direnci 8 haftayı fenokopiliyor; dişi farelerde adaptif karaciğer yeniden modelleme |
| **42483706** | Sıçan | %30 sukroz; hipokampal insülin yolu ve oksidatif stres, amiloid/tau ve koku değişimiyle ilişkili |

Sonuç: farklı kaynak sayısı **14 → 17**; 5 kenar eklendi.

## 2. Zaman ve bağlam

42763948 bu turun en çarpıcı kaydı: genetik bir eksiklikle **1 haftalık** HFD, normalde 8 haftada görülen kortikal insülin direncini üretiyor — yani etki süresi değil **bağlam** (genetik yatkınlık) belirleyici. Üstelik etki cinsiyete ve beyin bölgesine özgü; dişi farelerde karaciğer adaptif yeniden modelleme görülüyor. `PARTIAL_MEASUREMENT` olarak kaydedildi.

42421661'deki 48 saatlik diyet çekilmesi ise `TEMPORAL_CONTEXT` kenarı kazandırdı: etki geri dönebilir mi sorusu.

Bu, serinin "aynı fenomen farklı bağlamda farklı" temasının (AMPK akut/kronik, CBF, GLP1R devreleri, gliosis geri dönüşü) bir başka örneği.

## 3. Dürüst kısıt

- 42421661 ve 42763948 hayvan; 42483706 sıçan.
- 42421661 ve 42483706 şeker/yağ diyet; fruktoz özgü değil.
- §A.4 korundu; ledger'a yazılmadı.

## 4. Graf ve matris v151

| Ölçü | VA214 | VA215 |
|---|---|---|
| Kenar | 1142 | **1147** (+5) |
| Düğüm | 624 | **627** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 92061.4 > iştah 41630.5 > hipotalamus 35276.1 > leptin 26059.1 > POMC-AgRP 17844.1 > inflamasyon 15145.9.

## 5. AIKit iç-işleyiş bulgusu

48 uygulamanın ardından tüm 14-kaynaklı düğümler temizlendi. Ama hiçbir "tükendi" ilanı yapılmıyor — VA181/VA185 dersiyle her tur denetim sıfırdan çalıştırılıyor. 15-kaynaklı düğümler hâlâ listede. Kuralın değeri artık istikrarlı: her uygulama, iddianın bir boyutunu (zaman, cinsiyet, bölge, ölçüm sınırı, karşı kanıt) açığa çıkarıyor ve bunu tip etiketleriyle saklıyor.

## 6. VA44 → VA215 zinciri

VA44–VA214 → **VA215: hipokampus 14→17 kaynağa çıkarıldı (48 saatlik geri çekilme, 1 hafta=8 hafta fenokopi, sukroz-amiloid ekseni); 1147 kenar/627 düğüm; matris v151**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va215_hippo_kaynak3.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
