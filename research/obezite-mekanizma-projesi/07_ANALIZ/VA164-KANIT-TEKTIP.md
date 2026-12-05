# VA164 — Altıncı kural: kanıt tek tipliliği; matris v100

**Tarih:** 2026-11-24
**Kural:** Ledger'a yazmaz; çok kenar, tek tür kanıt olabilir.

## 1. Yeni kural

VA163'te "derece önem değildir" uyarısı kaydedilmişti. VA164'te bunu ölçen bir kural tanımlandı:

> **Derecesi ≥ 12 olmasına karşın kenar tipleri üç veya daha az çeşit olan `mek:` düğümleri.**

Dört düğüm bulundu. En çarpıcı olanı `mek:fNIRS`: **13 kenarının 13'ü de `EVIDENCE_LINK`**. Yani düğüm yoğun görünüyor ama kanıt çeşitlığı sıfır. Diğerleri: ürik asit (3 tip), fMRI_food_cue (3), bağırsak_beyin (3).

## 2. Doğrulama ve düzeltme

EPMC core abstract ile iki kayıt doğrulandı:

- **PMID 37447336** — insan fonksiyonel nörogörüntüleme derlemesi; fNIRS'i giyilebilir yöntem olarak ele alıyor → `REVIEW_LINK`
- **PMID 42189484** — obez gençlerde **OGTT öncesi ve ilk 60 dakikasında** fNIRS PFC aktivasyonu → `TEMPORAL_CONTEXT`

Sonuç: fNIRS'in kenar tipi çeşitliliği **1 → 3** çıktı; kuralın bayrağı temizlendi. Yani "13 kenar" ile "13 bağımsız kanıt" aynı şey değil — bu tur, az önce eklenen 13 fNIRS çalışmasının çoğunun aynı kanıt sınıfından (core abstract) olduğunu gösteriyor.

## 3. Graf ve matris v100

| Ölçü | VA163 | VA164 |
|---|---|---|
| Kenar | 906 | **908** (+2) |
| Düğüm | 452 | 452 |
| Bileşen | 1 | 1 (korundu) |

Betweenness korundu: fruktoz 47482.2 > iştah 24001.2 > hipotalamus 18631.3 > leptin 17088.7 > POMC-AgRP 12739.2 > inflamasyon 9431.4.

## 4. Dürüst kısıt

- 37447336 derleme; 42189484 küçük kesitsel çalışma (n=28).
- 42189484'te leptin ölçülmedi; zaman kenarı OGTT tasarımından geliyor.
- §A.4 korundu; ledger'a yazılmadı.

## 5. AIKit iç-işleyiş bulgusu

Altı kuralın tümü aynı temel hatayı farklı açılardan yakaladı: **bir sayı (derece, kenar sayısı, çift sayısı) tek başına kanıt gücünü ölçmez**. Derece düşük olabilir ama literatür var (VA151–159); derece yüksek olabilir ama tek tip kanıt (bu tur); bayrak var olabilir ama temizlenemez (VA159) ya da temizlenmemesi doğrudur (VA161). Kanıt değerlendirmesi için kenarın **tipi, kaynağı ve zamanı** birlikte okunmalı.

## 6. VA44 → VA164 zinciri

VA44–VA163 → **VA164: kanıt tek-tipliliği kuralı tanıtıldı; fNIRS 13 tek-tip kenardan 3 tipe çıkarıldı; 908 kenar/452 düğüm; matris v100**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va164_tek_tip.py
```

Ledger'a yazmaz; 5 çıktıyı deterministik olarak yeniden üretir.
