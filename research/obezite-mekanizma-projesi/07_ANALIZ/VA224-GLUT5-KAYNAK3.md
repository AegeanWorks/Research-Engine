# VA224 — GLUT5 kaynakça çeşitlendi (3. tur); matris v160

**Tarih:** 2026-11-24
**Kural:** Ledger'a yazmaz; GLUT5 artık kanser ve sirkadiyen ritim düğümü.

## 1. Denetim

Denetim sıfırdan çalıştırıldı; `mek:GLUT5` 16 kaynaklı en düşük gruptaydı. EPMC tek kayıt HTTPS GET (503 sonrası) ile doğrulama, üç yeni kaynak:

| PMID | Tür | Bulgular |
|---|---|---|
| **41214559** | Mide kanseri | KLC3, **SLC2A5**'i stabilize edip MAPK sinyaliyle proliferasyonu artırıyor |
| **39958687** | Fare | Hipotiroidizm, bağırsak besin taşıyıcılarının **sirkadiyen ritmini** 24 saat boyunca bozuyor |
| **41540233** | SDHB-mutant PPGL | SLC2A5 hipometilasyonu; **fruktoz bulunurluğu** tümör büyümesini artırıyor |

Sonuç: farklı kaynak sayısı **16 → 19**; 4 kenar eklendi.

## 2. Yeni katmanlar

39958687, GLUT5'i **zaman boyutu**yla ilişkilendiriyor → `TEMPORAL_CONTEXT` (24 saatlik ritim). Daha önce VA171'de SLC2A5 varyantlarının malabsorpsiyonu açıklamadığını görmüştük; burada ifade ritmi bozuluyor — genetik varyant değil, **zamansal regülasyon**.

41214559 ve 41540233 ise GLUT5'i kanser metabolizmasına bağlıyor. Yani düğüm artık microglia fruktoz metabolizması (VA171), bağırsak absorbsiyonu ve şimdi onkoloji + sirkadiyen ritim katmanlarını taşıyor.

## 3. Dürüst kısıt

- 39958687 hayvan; diğer iki insan kanser hücre/doku.
- Kanser/ilaç bağlamı; §A.4 tedavi önerisi değil, mekanizma kanıtı.
- Üçü de **bağırsak/tümör** dokusu; merkezî fruktoz–beyin iddiasına dolaylı; kapsam notu kaydedildi.
- §A.4 korundu; ledger'a yazılmadı.

## 4. Graf ve matris v160

| Ölçü | VA223 | VA224 |
|---|---|---|
| Kenar | 1184 | **1188** (+4) |
| Düğüm | 651 | **654** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 100311.4 > iştah 43849.0 > hipotalamus 37723.4 > leptin 27339.3 > POMC-AgRP 18640.1 > inflamasyon 16291.0. Graf **100.000 betweenness** eşiğini aştı.

## 5. AIKit iç-işleyiş bulgusu

57 uygulamanın ardından, GLUT5 düğümünün merkezî iddiayla ilgisi giderek dolaylı hâle geldi — microglia'dan bağırsağa, oradan kansere ve sirkadiyen ritme. Ama bu bir **kapsam haritası**: taşıyıcının nerede ifade edildiğini ve neyi etkilediğini gösteriyor. Graf bunu kayıt tipiyle saklıyor; "19 kaynak" ifadesi yerine "hangi dokularda GLUT5 ölçüldü?" sorusu anlamlı.

## 6. VA44 → VA224 zinciri

VA44–VA223 → **VA224: GLUT5 16→19 kaynağa çıkarıldı (mide kanseri SLC2A5, 24-saat sirkadiyen ritim, SDHB fruktoz bağımlılığı); 1188 kenar/654 düğüm; matris v160**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va224_glut5_kaynak3.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
