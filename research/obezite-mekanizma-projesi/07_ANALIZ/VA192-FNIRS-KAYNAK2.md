# VA192 — fNIRS kaynakça çeşitlendi; matris v128

**Tarih:** 2026-11-24
**Kural:** Ledger'a yazmaz; olumsuz tat testi de ölçüm yöntemi hakkında bilgi taşır.

## 1. Denetim

Denetim sıfırdan çalıştırıldı; beş düğüm 11 kaynaklıydı. Hedef `mek:fNIRS` (13 kenar, **11 farklı kaynak**). EPMC HTTPS GET ile core abstract doğrulaması, üç yeni kaynak — hepsi insan:

| PMID | Tür | Bulgular |
|---|---|---|
| **42428241** | **İnsan, GLUT1 eksikliği** | fNIRS, görev-bağımlı kortikal oksijenasyonun azaldığını gösteriyor — **glukoz taşıma ile ölçülen hemodinamik arasında doğrudan mekanizma** |
| **41498449** | **İnsan, n=47 BED** | Preregistre RCT; başlangıç prefrontal fNIRS oksijenasyonu nörofeedback sonucunu öngörüyor |
| **43027547** | **İnsan, n=60** | Tuzluluk fNIRS; test edilen tuz artırıcıların ve ambalaj ipuçlarının **istatistiksel etkisi yok** |

Sonuç: farklı kaynak sayısı **11 → 14**; 4 kenar eklendi.

## 2. Olumsuz sonucun yeri

43027547, besin algısı üzerine fNIRS kullanan ama hipotezini doğrulayamayan bir çalışma. `PARTIAL_MEASUREMENT` olarak kaydedildi. Bu düğümde ayrı bir değeri var: fNIRS'in **ne ölçebildiğini** ve hangi bağlamlarda sinyal üretmediğini gösteriyor. Yöntemsel sınırlar, tıpkı olumlu bulgular gibi kanıt dökümünün parçası.

## 3. Dürüst kısıt

- 41498449 tedavi çalışması; §A.4 uyarınca yalnızca biyomarker/mekanizma kanıtı.
- 42428241 GLUT1 eksikliği; fruktoz değil glukoz taşıma bozukluğu.
- 43027547 tuz algısı; metabolik sendrom değil.
- §A.4 korundu; ledger'a yazılmadı.

## 4. Graf ve matris v128

| Ölçü | VA191 | VA192 |
|---|---|---|
| Kenar | 1052 | **1056** (+4) |
| Düğüm | 555 | **558** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 73094.8 > iştah 34686.8 > hipotalamus 27267.2 > leptin 22159.0 > POMC-AgRP 15823.3 > inflamasyon 12683.5.

## 5. AIKit iç-işleyiş bulgusu

Bu tur, kaynak çeşitliliğinin yöntemin **kendisi** hakkında da kanıt üretebileceğini gösterdi: GLUT1 eksikliğinde fNIRS sinyalinin değişmesi, ölçümün glukoz metabolizmasına duyarlı olduğunu doğruluyor; olumsuz tuz çalışması ise hangi uyaranlarda sinyal olmadığını gösteriyor. Yani kaynaklar yalnızca "bir iddiayı destekliyor mu?" sorusunu değil, "bu ölçüm neyi yakalıyor?" sorusunu da cevaplıyor. Graf her iki yanıtı da tip etiketleriyle taşıyor.

## 6. VA44 → VA192 zinciri

VA44–VA191 → **VA192: fNIRS 11→14 kaynağa çıkarıldı (GLUT1 hemodinamiği, BED nörofeedback, olumsuz tat testi); 1056 kenar/558 düğüm; matris v128**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va192_fnirs_kaynak2.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
