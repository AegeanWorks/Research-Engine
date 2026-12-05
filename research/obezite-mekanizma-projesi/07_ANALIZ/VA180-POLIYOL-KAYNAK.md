# VA180 — Poliyol yolu kaynakça çeşitlendi; matris v116 (1000 kenar aşıldı)

**Tarih:** 2026-11-24
**Kural:** Ledger'a yazmaz; hakemli kaynak eksikliği, preprint ile doldurulmaz.

## 1. Hedef

Yedinci kural ≥8 eşiğinde on üçüncü kez uygulandı: `mek:poliyol_yolu` (9 kenar, **5 farklı kaynak** — ama bunlardan biri preprint DOI `r2nfg9`, yani hakemli bağımsız kaynak sadece 4). Dört kaynak EPMC core abstract ile doğrulandı:

| PMID | Tür | Bulgular |
|---|---|---|
| **40973819** | İnsan CRC + fare | Şekerli içeceklerdeki **fruktoz+glukoz**, poliyol yolunda **SORD ters reaksiyonu** ile NAD⁺/NADH oranını yükseltiyor, metastazı artırıyor |
| **42548485** | İnsan U87MG tümör hücresi | LDHA'nın sorbitol/fruktoz katalitik aktivitesi, düşük SDH ile hipokside poliyol metabolizması |
| **41897445** | İnsan nöroblastoma | Hiperglisemi AKR1B1/SORD'u aktive ediyor, sorbitol birikiyor; Sorbinil/rutin test edildi |
| **41154825** | Derleme | Aldoz reduktaz (AKR1B1), poliyol yolu ve EMT |

Sonuç: farklı kaynak sayısı **5 → 9**; 4 kenar eklendi. Graf **1002 kenara** ulaştı.

## 2. Preprint yerine hakemli kaynak

Bu düğümün kaynaklarından biri Qeios preprint (`DOI:10.32388/r2nfg9`), VA80'de hipotez sentezi olarak okunmuştu. Bu tur eklenen dört kaynağın **tamamı hakemli** — yani düğümün "9 kaynağı" artık 8 hakemli + 1 preprint. Kuralın bayrağı temizlenirken kanıt sınıfı da yükseldi; preprint'i "dokuzuncu hakemli kaynak" saymak yanlış olurdu.

## 3. Kapsam sınırı — bir uyarı

Dört yeni kaynağın **tamamı kanser/hücre kültürü modeli**. 40973819 fruktoza en yakın olanı (SORD ters reaksiyonu, gerçek şekerli içecek formülasyonu) ama kolorektal kanser metastazı bağlamında. Bunlar, projenin **nörometabolik** poliyol iddiasına doğrudan destek değil; poliyol yolu enzimlerinin fruktozla bağlantısını gösteren mekanizma kanıtı. `EVIDENCE_LINK` olarak eklendiler ama kapsam `VA180-yapi.csv` içinde açıkça sınırlandırıldı.

## 4. Graf ve matris v116

| Ölçü | VA179 | VA180 |
|---|---|---|
| Kenar | 998 | **1002** (+4) |
| Düğüm | 510 | **514** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 62753.2 > iştah 29394.5 > hipotalamus 22131.9 > leptin 20084.4 > POMC-AgRP 14494.6 > inflamasyon 11423.9.

## 5. Dürüst kısıt

- Dört yeni kaynak kanser/hücre modeli; insan *in vivo* nörometabolik veri yok.
- 41154825 derleme.
- 41897445'te Sorbinil/rutin müdahalesi var — §A.4 uyarınca tedavi önerisi değil, mekanizma kanıtı.
- §A.4 korundu; ledger'a yazılmadı.

## 6. AIKit iç-işleyiş bulgusu

Kaynak sayısı arttıkça **kanıt sınıfı da değişebiliyor**: burada 5 kaynaktan biri preprint idi, 4 hakemli kaynak eklenince düğüm "9 kaynak" olmaktan çıkıp "8 hakemli + 1 preprint" oldu. Ama aynı anda kaynakların *konusu* kaydı — hepsi kanser modeli. Yani kural bir boyutta iyileşme (hakemlilik), diğer boyutta zayıflama (konu uygunluğu) sağladı. Tek sayı (9) hiçbirini anlatmıyor.

## 7. VA44 → VA180 zinciri

VA44–VA179 → **VA180: poliyol yolu 5→9 kaynağa çıkarıldı (4 hakemli, SORD ters reaksiyonu fruktoz bağlantısı; hepsi kanser modeli — kapsam sınırlandı); 1002 kenar/514 düğüm; matris v116**.

## 8. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va180_poliyol_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
