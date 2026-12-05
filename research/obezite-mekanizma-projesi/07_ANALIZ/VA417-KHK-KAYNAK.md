# VA417 — KHK kaynakça çeşitlendi (105. tur); matris v352

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-7 alt-ajan raporu yeniden doğrulandı; KHK null'u ve doku ayrışması ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA416-kanonik-v340.csv'den sıfırdan hesaplandı. 48-kaynak katmanında **KHK** vardı (son köprü VA410, 47→48). K13: scratch/k13-va417.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **33762003** (2021, Cancer Metab) | 14 hücre hattı, KHK KO | GLUT5 KHK'den **bağımsız** fruktoz proliferasyonu sağladı. |
| **32502381** (2020, Cell Metab) | Bağırsak/karaciğer KHK KO | Bağırsak şekeri, karaciğer metabolik bozulmayı yönetti. |
| **36715635** (2023, Cancer Res) | Tümör endotel KHK | AMPK/solunumla anjiyogenezi artırdı. |

Sonuç: farklı kaynak **49 → 52**; 16 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd8259e35ffep00hVWYe04gUhn) EPMC core taraması; üç PMID yeniden doğrulandı. Editorial/derleme/protokol/bitki/Drosophila adaylar elendi.

## 4. Kopru ve sınırlar
33762003 **GLUT5/fruktoz**; 32502381 **fruktoz/DNL**; 36715635 **AMPK/fruktoz/GLUT5** köprüleri; merkezi fruktoz ölçümü yok (K12e).

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (KHK null'u, doku ayrışması), Ö3 TUTTU, Ö4 TUTTU (hücre/fare tümör-karaciğer).

## 6. Dürüst kısıt
Tümör endotel sonucu merkezi iştah iddiası değil; genetik KO deneyseldir, öneri değil. Ledger'a yazılmadı.

## 7. Graf ve matris v352
| Ölçü | VA416 | VA417 |
|---|---|---|
| Kenar | 3226 | **3242** (+16) |
| Düğüm | 1227 | **1230** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
249 uygulamanın ardından rule 7, KHK'i 'fruktoz metabolizmasının zorunlu ilk adımı' anlatısından çıkarıyor: KHK'siz hücreler fruktozda çoğalabiliyor, bağırsak ve karaciğer KHK'sı farklı işlevler yapıyor ve tümör endotelinde AMPK yoluyla anjiyogenezi sürüyor.

## 9. VA44 → VA417 zinciri
VA44–VA416 → **VA417: KHK 49→52 kaynağa çıkarıldı; 3242 kenar/1230 düğüm; matris v352**; 47-kaynak katmanında yalnızca hipokampus kaldı.

## 10. Tekrar üretim
```powershell
python 07_ANALIZ/betik/va417_khk_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
