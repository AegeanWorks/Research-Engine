# VA208 — Beyin MRS düğümü kaynakça çeşitlendi; matris v144

**Tarih:** 2026-11-24
**Kural:** Ledger'a yazmaz; düğüm "fruktoz-MRS" ama kanıtlar dolaylı.

## 1. Denetim

Denetim sıfırdan çalıştırıldı; `mek:MRS_BRAIN_FRUCTOZ` 14 kaynaklı en düşük gruptaydı. EPMC tek kayıt HTTPS GET ile doğrulama, üç **insan** beyin-MRS kaydı:

| PMID | Tür | Bulgular |
|---|---|---|
| **40347387** | İnsan, n=44 | 2 hafta düşük-karb/düşük-kalori diyet; karaciğer yağı ve beyin **glutamat/miyoinositol** MRS'de azaldı |
| **39597065** | İnsan, n=100 | Obez/kontrol, çok-voksel MRS nörometabolik profil; BMI/HOMA-IR korelasyonları |
| **42445753** | İnsan, n=109 | ¹H-MRS Cho/Cr; karaciğer yağı × diyet yağı etkileşimi |

Sonuç: farklı kaynak sayısı **14 → 17**; 3 kenar eklendi.

## 2. Kapsam uyarısı

Düğümün adı `MRS_BRAIN_FRUCTOZ` olmasına karşın bu üç kayıt **fruktoz-spesifik MRS ölçümü yapmıyor**; metabolik hastalıkta beyin MRS metabolitleri (glutamat, miyoinositol, kolin) ölçüyorlar. Yani destek **dolaylı**: MRS'nin metabolik duruma duyarlılığını gösteriyorlar, beyindeki fruktozu doğrudan ölçmüyorlar. Bu sınır `VA208-yapi.csv` içinde kaydedildi.

Bu, serinin yöntemsel bulgusuyla uyumlu: VA192'de fNIRS için "ölçüm neyi yakalıyor?" sorusunu sormuştuk; burada MRS için aynı soru soruluyor.

## 3. Dürüst kısıt

- 40347387 diyet müdahalesi; §A.4 tedavi önerisi değil, mekanizma kanıtı.
- 42445753 karaciğer yağı–diyet yağı etkileşimi; fruktoz değil.
- 39597065 obezite; fruktoz yüklemesi yok.
- §A.4 korundu; ledger'a yazılmadı.

## 4. Graf ve matris v144

| Ölçü | VA207 | VA208 |
|---|---|---|
| Kenar | 1116 | **1119** (+3) |
| Düğüm | 603 | **606** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 86054.1 > iştah 39143.7 > hipotalamus 31929.5 > leptin 25029.0 > POMC-AgRP 17205.2 > inflamasyon 14599.4.

## 5. AIKit iç-işleyiş bulgusu

41 uygulamanın ardından, düğüm **adı ile içeriği arasındaki mesafe** giderek daha önemli hâle geliyor. `MRS_BRAIN_FRUCTOZ` adı dar bir ölçümü çağrıştırıyor ama kayıtlar geniş bir yöntem kategorisini (beyin MRS) kapsıyor. Graf, kayıtları doğru tipte (`EVIDENCE_LINK`) ve kapsam notuyla tutarak bu mesafeyi görünür kılıyor. Etiketler sabit, anlamlar kayıtlarla birlikte evriliyor.

## 6. VA44 → VA208 zinciri

VA44–VA207 → **VA208: beyin MRS 14→17 kaynağa çıkarıldı (üç insan MRS çalışması, dolaylı destek sınırı kaydedildi); 1119 kenar/606 düğüm; matris v144**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va208_mrs_kaynak2.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
