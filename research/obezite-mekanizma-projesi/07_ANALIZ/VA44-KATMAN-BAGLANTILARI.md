# VA44 — Noktaları birleştirme: katmanlar arası bağlantı haritası

**Tarih:** 2026-11-22
**Amaç:** Veriyi **birleştirmek (merge) değil**, aralarındaki bağlantıları (dots) ortaya çıkarmak. Ledger'a (`iddia-defteri.md`) veya türetilmiş projeksiyonlara **hiçbir yazma yapılmaz**; bu belge yalnızca mevcut `09_SENTEZ/iddia-register.csv` üzerinden okunur ve [`07_ANALIZ/betik/va44_katman_baglantilari.py`](betik/va44_katman_baglantilari.py) ile tekrar üretilebilir.

## 1. "Bir sürü veri" — hacim kanıtı

| Ölçü | Değer |
|---|---|
| Aktif iddia | 2.794 (max ID 2.796) |
| Doğrulanmış iddia | 2.680 |
| Tur belgesi (`01_SORULAR/tur-*.md`) | 643 |
| Ledger chunk'ı | 8 |
| Ledger boyutu | 3.344.126 bayt (~3,3 MB) |
| Proje `.md` dosyası | 1.983 |

Kaynak: `09_SENTEZ/kanit-ozeti.csv` + dosya sayımı. Veri gerçekten bol; mesele birleştirmek değil, **bağlamak**.

## 2. Yöntem ve dürüst gürültü filtresi

Son 20 turda (T665–T684) her biri ayrı bir moleküler katmanı denetledi: seipin, BCKDK, LAT1, TMAO, ACOT, LDHA, XO/XDH, GLS, AKR1B10, DGAT, PANX1, ADORA1, PER2, MSTN, FXR, FOXA2, NR4A1, TFE3, EGR1, HMGB1 (iddia 2697–2796).

Bağlantılar iki yolla çıkarıldı:
1. **Ortak PMID** — aynı birincil kaynağın birden fazla katmanın iddiasında geçmesi.
2. **Mekanizma ipliği** — aynı mekanizma anahtarının (ör. ferroptozis, purinergik ATP) farklı katmanlarda geçmesi.

⚠ **Kritik ayrım:** Ortak PMID'lerin çoğu **genel derleme arama-gürültüsüdür** — aynı geniş review birçok anahtar kelime sorgusunda tekrar karşımıza çıkar. Bunlar mekanistik köprü değildir; aşağıda açıkça işaretlenmiştir (K12g). Yalnızca **bir** ortak PMID gerçek mekanistik çapadır.

## 3. Ortak PMID'ler (katmanlar arası 18 bağlantı)

| PMID | Birleştirdiği katmanlar | Nitelik |
|---|---|---|
| **40316705** | **PANX1 ↔ ADORA1** | ✅ **Gerçek mekanistik çapa** — tanisit Cx43→ATP→adenozin→A1R→AgRP/NPY (iddia 1869, 2750, 2754) |
| 42666691 | BCKDK ↔ GLS ↔ LAT1 | ⚠ genel "Amino Acid Metabolism" derlemesi |
| 33794741 | TFE3 ↔ seipin | ⚠ otofaji/lipid damlası/karaciğer derlemesi |
| 35303367 | AKR1B10 ↔ seipin | ⚠ zaten kayıtlı PVT glukokinaz komşusu |
| 40349341 | DGAT ↔ EGR1 | ⚠ çok-doku tek-hücre fruktoz derlemesi (kayıtlı) |
| 40452923 | ADORA1 ↔ MSTN | ⚠ genel hipotalamus-fonksiyon derlemesi |
| 40631782 | DGAT ↔ MSTN | ⚠ koyun büyüme belirteçleri derlemesi |
| 41303478 | ACOT ↔ HMGB1 | ⚠ ghrelin derlemesi |
| 41710159 | LDHA ↔ PANX1 | ⚠ beyin metabolik etkileşimleri derlemesi |
| 41798834 | DGAT ↔ FOXA2 | ⚠ maternal DHA derlemesi |
| 41977424 | ACOT ↔ PER2 | ⚠ D/sirkadiyen derlemesi |
| 42344270 | LAT1 ↔ LDHA | ⚠ tiroid/esneklik derlemesi |
| 42444486 | BCKDK ↔ LAT1 | ⚠ BCAA/gut-mikrobiyota derlemesi |
| 42535799 | FOXA2 ↔ FXR | ⚠ MASLD hedefleri derlemesi |
| 42769929 | FXR ↔ TMAO | ⚠ gut-lung/brain derlemesi |
| 42811021 | EGR1 ↔ NR4A1 | ⚠ obezite-bozuk glukoz algılama (kayıtlı) |
| 42934234 | GLS ↔ TFE3 | ⚠ AMPK derlemesi |
| 43027341 | AKR1B10 ↔ EGR1 | ⚠ berberin derlemesi |

**Sonuç:** PMID düzeyinde tek gerçek köprü **PANX1–ADORA1** (40316705). Diğer 17'si aynı genel derlemelerin farklı sorgularda yeniden ortaya çıkması — veri birleşmiyor, sadece aynı kaynak tekrar görünüyor.

## 4. Mekanizma iplikleri — asıl bağlantılar

Ortak PMID'den daha bilgi taşıyan bağlantılar, farklı katmanların **aynı mekanizma programında yakınsaması**:

### İplik A — Purinergik ATP → adenozin → AgRP/NPY (en güçlü dot-to-dot köprü)
- **PANX1 (4 iddia)** ↔ **ADORA1 (3 iddia)** ↔ **GLS (2 iddia)**
- Çapa: **40316705** (iddia 1869) — tanisit TSPO-KO → hücre içi ATP↑ → **Cx43 hemikanal** salımı → ektonükleotidaz → adenozin → komşu AgRP/NPY nöronlarında **A1R** → pERK↓ → Agrp/Npy↓ → alım↓.
- T675/PANX1 bu sinyalin kanalını doğru biçimde **Cx43** olarak kalibre etti (PANX1 değil); T676/ADORA1 A1R'in bu sinyalde **fonksiyonel** olduğunu ama bağımsız ölçülmediğini kaydetti.
- **Bağlantı:** üç ayrı katman aynı sinyal zincirininfarklı halkalarını tutuyor — birleştirilmedi, yan yana konuldu.

### İplik B — Ferroptozis yakınsaması
- **PER2 (2)** ↔ **TFE3 (1)** ↔ **HMGB1 (3)**
- PER2/T677: hepatosit Per2 KO → NASH↓, ferroptozis↓ (36285301, karaciğer).
- TFE3/T682: TFE3-NDD fibroblastlarında ferroptozis direnci (43052329); granuloza ferroptozisi/obezite (42789330).
- HMGB1/T684: HMGB1 → TLR4 → NRF2 degradasyonu → otofajik akış↓ → nöronal ferroptozis + mikroglial inflamasyon (42608631, hipokampus).
- **Bağlantı:** üç katman, farklı kompartmanlarda aynı **hücre ölüm programını** (ferroptozis) metabolik hasarın ortak yürütücüsü olarak gösteriyor. Aynı çalışma değil — tematik yakınsama.

### İplik C — Laktat / AMPK–malonil-CoA (en geniş iplik)
- **LDHA (3)** ↔ **GLS (3)** ↔ **DGAT (2)** ↔ **TFE3 (2)** ↔ **EGR1 (2)** ↔ **BCKDK (1)**
- Çapa: **19523445** (iddia 2223, T570) — IP fruktoz **BBB'yi geçip 10 dk'da hipotalamik laktata dönüşüyor** → AMPK inaktivasyonu → ACC→malonil-CoA↑ → oreksijenik↓/anoreksijenik↑ → iştah↓.
- LDHA/T670 bu laktatı üreten enzimi (LDHA↔sorbitol/fruktöz katalitik aktivite, 42548485) ekledi.
- **Bağlantı:** fruktoz→hipotalamus→laktat→iştah zinciri kayıtlı;LDHA onun enzim halkası. Bu, köprüye en yakın nokta — ama **leptin ölçülmedi** ve fare modeli.

### İplik D — ER stres / IRE1α / hipotalamik inflamasyon
- **AKR1B10 (3)** ↔ **seipin (1)** ↔ **XO/XDH (1)** ↔ **DGAT (1)**
- AKR1B10/T673: 40120978 mikroglial IRE1α KO → HFD obezitesi/glukoz intoleransı/**hipotalamik inflamasyondan koruma**; 41897445 poliyol+4-HNE.
- seipin/T665: 38691185 seipin KO → hipotalamik inflamasyon + POMC↓/AgRP↑.
- Daha eski kayıt: taurin→hipotalamik ER kalkanı (T91).
- **Bağlantı:** "hipotalamik inflamasyon" farklı katmanlarda tekrar eden bir **ortak sonlanım**; ER stresi ona giden ortak yol.

### İplik E — Otofaji / lizozom
- **TFE3 (3)** ↔ **seipin (1)** ↔ **HMGB1 (1)**
- TFE3/T682 lizozom/otofaji TF'u; HMGB1/T684 NRF2→otofajik akış; seipin lipid damlası/otofaji.
- **Bağlantı:** üç katman hücresi temizleme/otofaji programında kesişiyor.

## 5. Komşuluk matrisi (katman ↔ mekanizma)

| Katman | Purinergik | Ferroptozis | Laktat/AMPK | ER stres/inflamasyon | Otofaji |
|---|:--:|:--:|:--:|:--:|:--:|
| seipin | | | | ● | ● |
| BCKDK | | | ● | | |
| LAT1 | | | | | |
| TMAO | | | | | |
| ACOT | | | | | |
| LDHA | | | ●●● | | |
| XO/XDH | | | | ● | |
| GLS | ●● | | ●●● | | |
| AKR1B10 | | | | ●●● | |
| DGAT | | | ●● | ● | |
| PANX1 | ●●●● | | | | |
| ADORA1 | ●●● | | | | |
| PER2 | | ●● | | | |
| MSTN | | | | | |
| FXR | | | | | |
| FOXA2 | | | | | |
| NR4A1 | | | | | |
| TFE3 | | ● | ●● | | ●●● |
| EGR1 | | | ●● | | |
| HMGB1 | | ●●● | | | ● |

## 6. Yakınsayan açık köprü

20 katmanın **tamamı** aynı yerde bitiyor: insan fruktoz + hipotalamus + leptin/iştah üçlüsü **açık** (T578/T588). Bu, veri setindeki en büyük "dot": her katman farklı bir molekülü denetliyor ama hepsi aynı eksik kenara işaret ediyor. Bağlantı kurulacak yer burası — veri birleştirilerek değil, bu ortak boşluğun etrafında halkalanarak.

## 7. Kısıtlar

- Bu belgedeki bağlantılar **çağrışımsal/tematik**; K12e/K12g gereği kompartmanlar veya ayrı moleküller arası **mekanizma aktarımı değildir**.
- Ortak PMID'lerin 17/18'i genel derleme gürültüsü; yalnızca 40316705 gerçek köprü.
- "Ferroptozis" ve "otofaji" iplikleri aynı çalışmadan değil, farklı çalışmaların aynı programda yakınsamasıdır.
- §A.4: ilaç/bileşik adları (rosiglitazon, allopurinol, berberin, HMGB1 antikoru, vb.) yalnızca kaynak künyesidir; öneri değildir.

## 8. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va44_katman_baglantilari.py
```

Bu betik ledger'a yazmaz; yalnızca `iddia-register.csv`'den ortak PMID ve mekanizma ipliği sayımlarını yeniden üretir.
