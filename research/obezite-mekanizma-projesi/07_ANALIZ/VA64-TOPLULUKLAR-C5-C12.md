# VA64 — C5–C12 bağlandı; leptin boşluk kaydının önüne geçti

**Tarih:** 2026-11-22
**Kural:** Ledger'a yazmaz; yeni ölçüm yok, yalnızca topluluk bağlantıları.

## 1. Sekiz topluluk karakterize edilip bağlandı

| Topluluk | Boyut | Kimlik | Bağlandığı düğüm |
|---|---|---|---|
| C5 | 25 | GLP-1/semaglutid + area postrema + Hall UPF | `mek:leptin` |
| C6 | 24 | **C4S/ARSB insülin tuzağı + kan-beyin bariyeri** (AgRP çevresi) | `mek:POMC-AgRP` |
| C7 | 23 | Klimentidis çapraz-tür obezite | `mek:hipotalamus` |
| C8 | 22 | histaminerjik H1/H3/pitolisant | `iddia:961` |
| C9 | 21 | sigara bırakma / Flegal popülasyon kayması | `iddia:1046` |
| C10 | 20 | **POMC K-ATP / UCP2 (Parton 2007)** | `mek:POMC-AgRP` |
| C11 | 19 | PFAS/PFOA + ACOT | `katman:ACOT` |
| C12 | 19 | **maternal/paternal obezite → melanokortin programlama** | `mek:POMC-AgRP` |

C6, C10 ve C12 doğrudan **hipotalamik iştah mekanizması** taşıyor (C4S sülfotranferaz, POMC K-ATP, melanokortin gelişimsel programlama) — yani haritaya eklenen kütle boşluk değil, gerçek mekanizma.

## 2. Kapsama matrisi v4

`VA64-matris-v4.csv` — yeni `supporting_communities` sütunu:

| Hücre | Taşıyıcı iddialar | Destekleyen topluluklar |
|---|---|---|
| CNS-fruktoz/poliyol | 2257, 2258 | C4, C7 |
| İştah örneği | 2254, 42323164 | **C2, C6, C8, C10, C12** |
| Leptin/GLP-1 | 2253, 1919 | C3, C5 |
| **Tüm üçü birlikte** | **YOK** | — **T578/T588 açık** |

İştah hücresi artık **beş ayrı toplulukla** destekleniyor — veri setinin en yoğun mekanizma alanı olduğu netleşti. Ama üçlü hücresi hâlâ boş.

## 3. Merkezîlikte devirme

| Sıra | Düğüm | VA63 → VA64 betweenness |
|---|---|---|
| **1** | **mek:leptin** | 167 → **249** |
| 2 | iddia:152 | 124 → 224 |
| **3** | iddia:2263 (boşluk kaydı) | 169 → **204** |
| 4 | mek:POMC-AgRP | 63 → 167 |

**En önemli sonuç:** sekiz mekanizma topluluğu eklendiğinde **ölçülmüş leptin düğümü, boşluk kaydını ilk kez geride bıraktı** (249 vs 204). VA62'de "iki merkez" demiştik; VA63'te fark 2'ye inmişti; VA64'te **mekanizma tarafı öne geçti**. Yani veri setinin ağırlık merkezi, "yapılamayan ölçüm"den "var olan mekanizma birikimi"ne kaydı — ama bu, eksik hücreyi doldurmuyor; sadece onu daha iyi kuşatıyor.

## 4. Dürüst kısıt

- 8 topluluğun tamamı tek tek okunmadı; etiketler örnek iddialardan çıkarıldı.
- Topluluk düğümleri analitik soyutlamalar, gerçek çalışma değil; `COMMUNITY_LINK` kanıt kenarı değil.
- K12e/K12g: ayrı çalışmalar birleştirilemez. §A.4 korundu.
- T578/T588 **açık**; matrisin son hücresi boş.

## 5. VA44 → VA64 zinciri

VA44–VA63 → **VA64: C5–C12 (toplam 188 düğüm) karakterize edilip bağlandı; matris v4'te iştah hücresi 5 toplulukla destekli; leptin (249) boşluk kaydını (204) ilk kez geçti, ama "üçü birlikte" hücresi hâlâ yok**.

## 6. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va64_topluluklar_c5_c12.py
```

Ledger'a yazmaz; 3 çıktıyı deterministik olarak yeniden üretir.
