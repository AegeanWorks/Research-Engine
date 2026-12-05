# VA81 — 4 eserin tam metni + ledger'da eksik insan fruktoz-leptin çalışması

**Tarih:** 2026-11-23
**Kural:** Ledger'a yazmaz; ölçüm uydurulmaz.

## 1. Tam metin doğrulaması (örneklem değil, hedefli parti)

Önce bir uyarı: Europe PMC `FULL_TEXT:` alanı bu API'de çalışmıyor — pozitif kontrol olarak "fruktoz üreten insan beyni" başlıklı makalede bile `FULL_TEXT:fructose` **0 hit** verdi. Bu sorgu geçersizdir, **yokluk kanıtı değil**; terkedildi. Yerine PMC tam metinleri okuyucu vekiliyle okundu.

| PMID | Tasarım | Ölçülen | Eksik |
|---|---|---|---|
| 29403396 | 22 zayıf insan, glukoz + fMRI + GLP-1/PYY Luminex + açlık VAS | CNS + hormone + iştah | **fruktoz yok**, leptin yok |
| 29593582 | 12 insan, çift-kör crossover, nazogastrik glukoz/**fruktoz**/plasebo + fMRI | fruktoz + CNS | hormone/iştah ölçümü yok |
| 33120899 | 28 insan, glukoz/sukraloz/su + fMRI Food Bid + VAS | CNS + karar/iştah | fruktoz yok, leptin yok |

Üçü de `PARTIAL_MEASUREMENT` / `NEAR_MISS_PROTOCOL` — **yeni üçlü yok**.

## 2. Yeni bulgu: ledger'da olmayan insan fruktoz→leptin çalışması

29593582'nin tam metin referans listesinde **PMID 15181085** (Teff KL et al., *JCEM* 2004) görüldü. Europe PMC core özetiyle doğrulandı:

- **12 normal kilolu kadın**, randomize crossover, izokalorik %30 kalori **yüksek-fruktoz vs yüksek-glukoz** öğün, 24 saat boyunca 30–60 dakikada bir kan.
- **Plazma leptin AUC** ilk 12 saatte **−33 ± 7%** (p<0.005), tüm 24 saatte **−21 ± 8%** (p<0.02), sirkadiyen genlik **−24%** (p<0.0025).
- Ghrelin baskılanması zayıflamış, trigliserit yükselmiş.
- MeSH: *Humans, Leptin/blood, Fructose*. **CNS ölçümü yok, iştah VAS yok** → üçlü değil, **fruktoz+leptin parçası**.

⚠ **`grep 15181085` ve `grep Teff` hem `iddia-defteri.md` hem `iddia-register.csv` içinde 0 sonuç.** Yani bu insan fruktoz→leptin çalışması ledger'da hiç yok. Boşluk kaydı 2265 "leptin/iştah verisi var (2253/2254)" diyor; ancak 2253 GLP-1/hiperinsülinem, 2254 GIP/iştah-null çalışmaları — **gerçek leptin ölçümü atlanmış**.

Bu, AIKit raporundaki **aynı indeksleme hatasının ikinci örneği**: VA69'da PMID 25941364 (CNS+leptin+iştah) vardı ama "leptin" ile indekslenmemişti; burada PMID 15181085 (fruktoz+leptin) hiç kayıtlı değil. Ledger'a yazılmadı; raporlandı.

## 3. Graf ve matris v17

| Ölçü | VA80 | VA81 |
|---|---|---|
| Kenar | 130 | **135** (+5) |
| Düğüm | 134 | **138** |
| Üçlü hücre | DOLU | DOLU (PMID 25941364) |

PMID 15181085 `EVIDENCE_LINK` ile **iddia 2263** ve **mek:leptin**'e bağlandı. Betweenness: iddia 2263 **3118.2** > POMC-AgRP 2499 > fruktoz 2353.5 > leptin 1657.3 > hipotalamus 1262.2.

Matris **v17** — üçlü satırı yeni uyarıyı taşıyor: `+NEW human fructose-leptin PMID 15181085 (no CNS, ledger missing)`. Bu, üçlü hücresinin **doluluğunu değiştirmez** (15181085'te CNS yok); sadece leptin kolunun bağımsız bir insan ölçümü olduğunu gösterir.

## 4. Dürüst kısıt

- 15181085 tam metin erişilemedi (subscription); **core abstract + MeSH** ile doğrulandı.
- Tam metin okuma 3+1 kayıtla sınırlı; kalan ~100 SS eseri özet/başlık düzeyinde.
- K12e/K12g korundu; §A.4 korundu; ledger'a yazılmadı.

## 5. VA44 → VA81 zinciri

VA44–VA80 → **VA81: 4 eser tam metin doğrulandı; referans zincirinden ledger'da bulunmayan insan fruktoz→leptin çalışması PMID 15181085 çıkarıldı (leptin AUC −33%/−21%, CNS yok) ve grafe bağlandı — AIKit indeksleme hatasının 2. örneği; 135 kenar/138 düğüm; matris v17 üçlü hücresi DOLU**.

## 6. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va81_tammetin_batch.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
