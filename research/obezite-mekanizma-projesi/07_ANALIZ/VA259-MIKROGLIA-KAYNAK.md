# VA259 — Mikroglia kaynakça çeşitlendi (6. tur); matris v195

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; cinsiyet özgüllüğü ve iki gelişimsel zaman penceresi ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA258-kanonik-v183.csv dosyasından sıfırdan hesaplandı. 21 kaynaklı mek grubunda **mikroglia** (34 kenar) vardı; hedef mikroglia seçildi (son doğrudan hedef VA238). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va259.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **42392258** (2026, Metabolism) | Fare, mikroglia'ya özgü ERα KO | Erkeklerde HFD ile kilo/IR arttı, enerji harcaması azaldı; dişilerde yalnızca hafif IR, kilo değişmedi. MBH'de POMC–mikroglia etkileşimi arttı, POMC nöron sayısı azaldı. |
| **40522726** (2025, eLife) | Fare, anne HFD laktasyon | Mikroglia PVH'de AgRP terminallerini yutuyor; mikroglia delesyonu AgRP innervasyonundaki azalmayı ve sütten kesimdeki kilo artışını engelledi. |
| **40085644** (2025, Cell Reports) | Fare, erken yaşam mikroglia delesyonu | MBH fagositozu doğum sonrası artıp sütten kesimde geriledi; **P6–16'da** delesyon erişkin glukoz intoleransı yaptı, **P21–31'de** yapmadı. |

Sonuç: farklı kaynak **21 → 24**; 9 kenar eklendi.

## 3. K5 — aleyhte arama

Dört ayrı sorgu: `ERalpha+sex-specific+obesity`, `microglia depletion+AgRP+maternal`, `early-life+glucose+window`, `microglia+fructose+anxiety`.
- `ERalpha+sex-specific` havuzunda **42392258** çıktı: dişilerde kilo artışı yok → `PARTIAL_MEASUREMENT`.
- `early-life+window` havuzunda **40085644** çıktı: aynı müdahale P6–16'da etkili, P21–31'de etkisiz → `TEMPORAL_CONTEXT`.
- 41013506, 39535032 ve 40120978 zaten grafikte; tekrar sayılmadı.

## 4. Kopru ve sınırlar

- **POMC–AgRP köprüleri:** 42392258 POMC nöron sayısını ve mikroglia etkileşimini ölçtü; 40522726 AgRP terminal yutulmasını ölçtü → ikisi de `mek:POMC-AgRP` düğümüne yazdı.
- **Hipotalamus köprüsü:** 40085644 MBH sinaptik bağlantıları ölçtü → `mek:hipotalamus` düğümüne `EVIDENCE_LINK`.
- **Zaman pencereleri:** 40522726 laktasyon dönemi, 40085644 P6–16 penceresi. 'Mikroglia obeziteyi artırır' cümlesi artık hangi gelişimsel pencerede sorulduğuna bağlı.
- **Beşli açık:** üçü de hayvan; insan + hipotalamus + mikroglia + fruktoz + iştah/leptin bir arada yok.

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC'de doğrulandı ve grafikte yoktu) |
| Ö2 — koruyucu/karşı-yön | **Tuttu** (42392258 dişi kilo yok; 40522726 delesyon koruyucu) |
| Ö3 — beşli açık | **Tuttu** |
| Ö4 — hayvan kompartmanı | **Tuttu** (hepsi fare, MBH/PVH; merkeze aktarım hipotalamus içinde) |
| En çok yanlış çıkması beklediğim Ö1 | Tuttu |
| Taban-oran (%30) | 5 adayın 5'i EPMC'de doğrulandı; 3'ü zaten grafikte |

## 6. Dürüst kısıt

Hayvan gelişim modelleri; fruktoz maruziyeti yok. §A.4 korundu; mikroglia delesyonu deneysel müdahaledir, öneri değil. Ledger'a yazılmadı.

## 7. Graf ve matris v195

| Ölçü | VA258 | VA259 |
|---|---|---|
| Kenar | 1409 | **1418** (+9) |
| Düğüm | 756 | **759** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 125337.5 > iştah 61816.5 > hipotalamus 52944.1 > leptin 34677.7 > POMC-AgRP 23091.4 > inflamasyon 20392.6.

## 8. AIKit iç-işleyiş bulgusu

92 uygulamanın ardından rule 7, mikroglia'yı tek bir 'obezitede zararlı hücre' anlatısından çıkarıyor: cinsiyete özgü ERα koruması, gelişimsel AgRP yutulması ve P6–16/P21–31 ayrımı aynı düğümde ayrı tiplerle tutuluyor. Tek kaynak üç düğüme yazıyor; 9 kenar, 3 kaynak.

## 9. VA44 → VA259 zinciri

VA44–VA258 → **VA259: mikroglia 21→24 kaynağa çıkarıldı (ERα cinsiyet özgüllüğü, AgRP terminal yutulması, P6–16 glukoz programlama penceresi); 1418 kenar/759 düğüm; matris v195**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va259_mikroglia_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
