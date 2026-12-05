# VA157 — STAT3: leptin sinyalinin zaman organizasyonu; matris v93

**Tarih:** 2026-11-24
**Kural:** Ledger'a yazmaz; hücre modeli insan dokusu değil.

## 1. Hedef

Zayıf-merkez kuralı yedinci kez uygulandı: `mek:STAT3` (derece 5, sıfır `FULLTEXT_VERIFIED`). Üç kayıt doğrulandı, **8 kenar** eklendi.

| PMID | Tür | Bulgular |
|---|---|---|
| **42908474** | LepRb hipotalamik hücre modeli | Leptin sinyalinin **zamansal organizasyonu**: 0 / 30 / 180 dk; JAK2→STAT3 ile ETV6'nın ayrı düzenleyici rolleri |
| 42794469 | Sıçan | İntraserebroventriküler Maresin-1, STD/HFD koşullarında ARC **AgRP/POMC** ve metabolik hormon profillerini değiştiriyor |
| 41986508 | Derleme | Sepsis anoreksisinde hipotalamik AgRP/NPY vs POMC/CART sitokin ve hormonal sinyali |

42613859 EPMC'den boş yanıt döndüğü için doğrulanmadı ve bağlanmadı.

## 2. VA109 ile bağlantı

VA109, 8 çalışmada leptin sonucunun örnekleme penceresiyle ayrıştığını (≤7h null, ≥24h pozitif) göstermişti. **42908474 bu kuralın mekanik karşılığını veriyor**: aynı leptinin farklı zaman noktalarında (30 dk erken, 180 dk geç) farklı transkripsiyon faktörleri devreye giriyor. Yani "ne zaman ölçüldü?" sorusu, sinyal yolağının hangi kolunun görüleceğini belirliyor.

Bu, `TEMPORAL_CONTEXT` kenarının bir hücre modelinden gelen ilk doğrudan destği — önceki örnekler gözlemsel çalışma ve derlemeydi (VA109, VA135).

## 3. Graf ve matris v93

| Ölçü | VA156 | VA157 |
|---|---|---|
| Kenar | 853 | **861** (+8) |
| Düğüm | 435 | **438** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 43144.8 > iştah 19470.6 > hipotalamus 17609.1 > leptin 17196.0 > POMC-AgRP 12216.0 > inflamasyon 8198.0.

## 4. Dürüst kısıt

- 42908474 hücre modeli; fare/sıçan çalışmaları insan dokusu yerine geçmez.
- 41986508 sepsis bağlamında; obezite/fruktoz doğrudan konu değil, devre bileşenleri için kullanıldı.
- §A.4 korundu; ledger'a yazılmadı.

## 5. AIKit iç-işleyiş bulgusu

Yedinci zayıf-merkez uygulaması, kuralın yalnızca "kenar sayısını" değil **kenarın zaman boyutunu** da getirebileceğini gösterdi. Daha önce `TEMPORAL_CONTEXT` bir ölçüm tasarımı notuydu; şimdi bir moleküler mekanizmaya (STAT3 vs ETV6) dayanıyor. Aynı kenar tipi, farklı kanıt sınıflarını taşımaya devam ediyor — VA135'teki "kanıt gücü `origin`'de" bulgusunun bir örneği daha.

## 6. VA44 → VA157 zinciri

VA44–VA156 → **VA157: STAT3 merkezi leptin sinyalinin zaman dinamiğiyle desteklendi, VA109 pencere kuralı mekanik olarak doğrulandı; 861 kenar/438 düğüm; matris v93**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va157_stat3_merkez.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
