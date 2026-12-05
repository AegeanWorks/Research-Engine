# VA78 — Europe PMC alternatif indeksi + 11 kenarın elle hakemi; matris v14

**Tarih:** 2026-11-23
**Kural:** Ledger'a yazmaz; ölçüm uydurulmaz.

## 1. OpenAlex'in 31 fazladan kaydı için alternatif indeks

VA77'de OpenAlex 136, Semantic Scholar 105 kayıt vermişti. Bu tur **Europe PMC'nin özel alıntı uç noktası** (`/MED/25941364/citations`) denendi:

- **hitCount = 76** — üçüncü, bağımsız bir alıntı dilimi.
- Semantic Scholar listesinde görünmeyen bir **Qeios preprint** çıktı: `PPR1155779` *"The KHK–Polyol Axis as a Convergent Energetic Bottleneck in Chronic Disease Persistence"* — tam olarak poliyol/KHK ekseni, ama **teorik/preprint, birincil ölçüm yok**.
- Diğer dikkate değer insan kayıtları:

| PMID | Ölçülen | Eksik |
|---|---|---|
| 32224933 | 103 çocuk, diyet fruktozu + hipokampus hacmi/bağlanımı MRI | leptin, hipotalamus |
| 29193741 | 17 insan, HFCS aşırı besleme + enerji harcaması + insulin/ghrelin/kortizol + açlık VAS | CNS, leptin |
| 28239653 | insan beyninde glukoz→fruktoz üretimi (MRS) | leptin, iştah |
| 28551112 | insan istirahat hipotalamik yanıt + striatum yem-ipucu | fruktoz (glukoz kullanılmış), leptin |

**Yeni insan üçlüsü: 0.** ⚠ Üç indeksin kapsamı farklı (136 / 105 / 76); kümelerin birebir farkı yerel kopya olmadan hesaplanamadı. "31 kayıt incelendi" demek yerine "üç bağımsız dilim tarandı, hiçbirinde üçlü yok" deniyor — dürüst ifade bu.

## 2. 11 çözülmemiş kenarın TAMAMI elle yeniden hakemlendi

VA75'te kalan **5 NO_OCCURRENCE + 6 QUERY_ONLY_ARTIFACT** kenarının tamamının iddia metni baştan okundu:

- **5 NO_OCCURRENCE** — hepsi doğrulandı. Örnek: 2247 PCSK1/2-CPE makinesi (POMC/AgRP geçmiyor); 2092 KHK inhibitörü crossover (metinde "fruktoz" kelimesi yok, dolaylı); 2173 klozapin-GLUT5 intestinal (inflamasyon yok).
- **6 QUERY_ONLY** — hepsi doğrulandı. POMC/AgRP (2568), perilipin (2278), GLUT5/KHK/AKR1B1/SORD (2307), TRP kanalları (2322), G6PD/PPP (2352), MR/NR3C2 (2377) **yalnızca backtick arama sorgularında** geçiyor; prose'da ölçüm yok.

**Değişiklik: 0.** Bu kenarlar artık "belirsiz" değil, **tam metinle doğrulanmış negatif** (`VA78-11kenar-hakem.csv`).

## 3. Graf ve matris v14

| Ölçü | VA77 | VA78 |
|---|---|---|
| Kenar | 121 | **126** (+5 EPMC kaydı) |
| Düğüm | 126 | **131** |
| Üçlü hücre | DOLU | DOLU (PMID 25941364) |

Betweenness: **iddia 2263 = 2428.5** > POMC-AgRP 2322.5 > fruktoz 1994 > leptin 1645 > iddia 152 1296 > hipotalamus 1115.5.

⚠ **Dürüst not:** iddia 2263 ilk kez 1. sıraya çıktı. Bu, "boşluk daha gerçek oldu" anlamına **gelmez** — yeni EPMC kayıtlarının ikisi doğrudan bu boşluk kaydına bağlandı; merkezîlik bağlantı sayısından geliyor. İçerik hâlâ: üçlü bir çalışma var (VA69), sonuç leptin AUC null.

Matris **v14** — üçlü satırı artık `105 SS + 76 EPMC citing works -> no new triad` notunu taşıyor.

## 4. Dürüst kısıt

- EPMC preprint'i (PPR1155779) tam metin okunmadı; yalnızca başlık/künye — `PREPRINT_MECHANISM` olarak işaretli, kanıt sayılmadı.
- Kümelerin farkı hesaplanamadı; 3 indeks farklı kapsam.
- K12e/K12g ve §A.4 korundu; ledger'a yazılmadı.

## 5. VA44 → VA78 zinciri

VA44–VA77 → **VA78: 3. bağımsız alıntı indeksi (EPMC 76) tarandı, yeni üçlü yok; KHK-poliyol preprint'i ve 4 insan yakın-kacırma grafe eklendi; 11/11 çözülmemiş kenar elle doğrulandı (0 değişiklik); 126 kenar/131 düğüm; matris v14 üçlü hücresi DOLU**.

## 6. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va78_epmc_ve_11kenar.py
```

Ledger'a yazmaz; 5 çıktıyı deterministik olarak yeniden üretir.
