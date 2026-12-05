# VA154 — Ürik asit merkezi: 7 klinik çalışma + 3 insan kohortu; matris v90

**Tarih:** 2026-11-24
**Kural:** Ledger'a yazmaz; kohort ilişkisi nedensellik değil.

## 1. Hedef

Zayıf-merkez kuralı dördüncü kez uygulandı: `mek:ürik_asit` (derece 8, sıfır `FULLTEXT_VERIFIED`). Beş kayıt doğrulandı, **7 kenar** eklendi.

| PMID | Tür | Bulgular |
|---|---|---|
| **41323133** | **7 klinik çalışma meta-analizi** | Fruktoz, fruktoz-glukoz, bal, sükroz vs kontrol; **7 saat–49 gün**, urik asit sonucu |
| 42930531 | İnsan derlemesi | Urat transportomu; UOX pseudogenizasyonu → fruktoz kaynaklı lipid birikimi |
| **43032500** | **İNSAN, n=5.643** | Ultra-işlenmiş gıda tüketimi ve serum ürik asit (Tahran kohortu) |
| **42513352** | **İNSAN, n=370** | Obezite/hipertansiyon ve serum ürik asit belirleyicileri |
| **42724211** | **İNSAN, n=1.312** | Ağır metal karışımı → hiperurisemi; insulin direnci (TyG) aracılığı |

Ürik asit düğümü artık yalnızca mekanik derlemelere değil, **doğrudan insan ölçümlerine** dayanıyor. Ancak bunlar kesitsel/kohort ilişkileri; nedensellik iddiası yok.

## 2. Graf ve matris v90

| Ölçü | VA153 | VA154 |
|---|---|---|
| Kenar | 830 | **837** (+7) |
| Düğüm | 423 | **428** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 41556.9 > iştah 18529.7 > hipotalamus 16774.0 > leptin 16765.7 > POMC-AgRP 11708.5 > iddia2263 7414.1. Hipotalamus ile leptin neredeyse eşit (8 puan).

## 3. Dürüst kısıt

- 3 insan kohortu gözlemsel; 41323133 meta-analiz kısa süreli müdahaleleri kapsıyor.
- 42930531 derleme; UOX evrimi insan genetiği bağlamında.
- §A.4 korundu; ledger'a yazılmadı.

## 4. AIKit iç-işleyiş bulgusu

Zayıf-merkez kuralı dört turdur çalışıyor ve her seferinde **kanıt tipini yükseltiyor**: ilk turda sadece derlemeler (VA151), ikinci turda bir null deney (VA152), üçüncü turda künyeler (VA153), bu turda klinik çalışma meta-analizi ve üç insan kohortu. Yani "zayıf merkez" teşhisi, o düğümün literatürde yokluğunu değil, **doğru aranmamış olmasını** gösteriyor — serinin başından beri tekrar eden desen.

## 5. VA44 → VA154 zinciri

VA44–VA153 → **VA154: ürik asit merkezi 7 klinik/kohort kenarıyla desteklendi; 837 kenar/428 düğüm; matris v90**.

## 6. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va154_urik_merkez.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
