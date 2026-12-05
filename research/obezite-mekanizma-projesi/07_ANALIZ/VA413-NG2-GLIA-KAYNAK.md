# VA413 — NG2_glia kaynakça çeşitlendi (102. tur); matris v349

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; alt-ajan raporunda bir kayıt zaten grafikte olduğu için ayıklanıp yerine doğrulanmış bir aday eklendi.

## 1. Denetim ve hedef seçimi
Denetim VA412-kanonik-v337.csv'den sıfırdan hesaplandı. 47-kaynak katmanında **NG2_glia** vardı (son doğrudan VA398, 44→47). K13: scratch/k13-va413.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **41946562** (2026, J Neurosci) | OPC/olgun OL Scd1 KO | Farklılaşmada gerekli, olgun OL'de **etkisiz** (null). |
| **42567160** (2026, Neuron) | Yaşlı OPC Bmal1/SIRT2 | Metabolik/sirkadiyen bozulma, kronoterapi ile düzeldi. |
| **39492773** (2025, Curr Neuropharmacol) | Anne HFD + omega-3 | OPC sayısı azaldı, omega-3 kısmen geri döndürdü. |

Sonuç: farklı kaynak **47 → 50**; 13 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd82d78b2ffeF37x87UmYD0xVy) EPMC core taraması. **42562142** VA130/VA185'te zaten mevcut olduğu için çıkarıldı; yerine 39492773 EPMC core ile doğrulandı.

## 4. Kopru ve sınırlar
41946562 **DNL/yağ asidi desaturasyonu** köprüsü; hipotalamik fruktoz ölçümü yok (K12e), beşli açık.

## 5. K13 sonucu
Ö1 TUTTU (bir aday ayıklandı), Ö2 TUTTU (olgun OL null'u), Ö3 TUTTU, Ö4 TUTTU (fare/sıçan/insan iPSC OPC).

## 6. Dürüst kısıt
Genetik KO ve omega-3 deneyseldir, öneri değil. Ledger'a yazılmadı.

## 7. Graf ve matris v349
| Ölçü | VA412 | VA413 |
|---|---|---|
| Kenar | 3188 | **3201** (+13) |
| Düğüm | 1218 | **1221** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
246 uygulamanın ardından rule 7, NG2_glia'yı 'olgun miyelini koruyan hücre' anlatısından çıkarıyor: Scd1 yalnızca farklılaşmada şart, yaşlanma OPC metabolizmasını bozuyor ve anne diyeti OPC havuzunu azaltıyor.

## 9. VA44 → VA413 zinciri
VA44–VA412 → **VA413: NG2_glia 47→50 kaynağa çıkarıldı; 3201 kenar/1221 düğüm; matris v349**; 47-kaynak katmanında 3 düğüm kaldı.

## 10. Tekrar üretim
```powershell
python 07_ANALIZ/betik/va413_ng2_glia_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
