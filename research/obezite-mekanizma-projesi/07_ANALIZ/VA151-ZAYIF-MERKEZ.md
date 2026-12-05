# VA151 — Üçüncü keşif kuralı: zayıf kanıtlı merkezler; matris v87

**Tarih:** 2026-11-23
**Kural:** Ledger'a yazmaz; merkezîlik ≠ kanıt derinliği.

## 1. Yeni kural

İki önceki kural (düşük derece, çelişki çiftleri) tükendiği için üçüncü bir kural tanımlandı:

> **Derecesi ≥ 5 olmasına rağmen hiç `FULLTEXT_VERIFIED` kenarı taşımayan `mek:` düğümleri.**

Sonuç: **9 düğüm** — `inflamasyon` (26), `bagirsak_beyin_ekseni` (16), `fNIRS` (9), `PET_beyin_metabolizma` (8), `ürik_asit` (7), `CB1` (6), `STAT3` (5), `RS_fMRI` (5), `NG2_glia` (5). En yüksek dereceli olan `mek:inflamasyon` seçildi.

## 2. Bulgular ve sınır

Üç yeni kayıt doğrulandı ve `REVIEW_LINK` olarak bağlandı: kardiyometabolik bağışıklık hasarı biyomarkeri derlemesi (43028163), ultra-işlenmiş gıdalar → bağırsak disbiyozu/iltihap derlemesi (43047723), üzüm biyoaktifleri/iltihap derlemesi (42796935).

**Ana bulgu**: 26 kenarlı bir merkezin **hiçbir tam-metin doğrulamalı kenarı yok**. Genişlik, derin birincil kanıttan değil çok sayıda genel derleme ve absans kenarından geliyor. Yani betweenness sıralaması, kanıt gücünü değil **kenar üretim kolaylığını** yansıtıyor olabilir.

EPMC birkaç sorguda HTTP 503 döndürdü; bu bir yol hatası, yokluk kanıtı değil — `VA151-kayitlar.csv` içinde kaydedildi.

## 3. Graf ve matris v87

| Ölçü | VA150 | VA151 |
|---|---|---|
| Kenar | 809 | **813** (+4) |
| Düğüm | 411 | **414** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 38890.7 > iştah 16818.8 > hipotalamus 16063.3 > leptin 15981.4 > POMC-AgRP 11320.7 > iddia2263 7133.1.

## 4. Dürüst kısıt

- 3 kaydın tamamı derleme; birincil tam metin bu turda eklenemedi.
- 503'ler nedeniyle bazı sorgular tamamlanamadı.
- §A.4 korundu; ledger'a yazılmadı.

## 5. AIKit iç-işleyiş bulgusu

Üçüncü kural, ilk ikisinin göremeyeceği bir kör noktayı gösteriyor: bir düğüm **çok bağlantılı ama az doğrulanmış** olabilir. Grafikteki ağırlığı, literatürdeki önemi değil, atıf kolaylığı olabilir. Bu, VA116/VA141'deki "centrality sorguya duyarlı" bulgusunun bir başka katmanı: sorun sadece hangi kaynağın son sorulduğu değil, **hangi kenar tiplerinin üretiminin kolay olduğu**.

## 6. VA44 → VA151 zinciri

VA44–VA150 → **VA151: zayıf-merkez kuralı tanıtıldı, 9 aday ve ilk hedef (inflamasyon, 26 kenar/0 fulltext) kaydedildi; 813 kenar/414 düğüm; matris v87**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va151_zayif_merkez.py
```

Ledger'a yazmaz; 5 çıktıyı deterministik olarak yeniden üretir.
