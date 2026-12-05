# Tur 491 — VA-44 ilerlemesi: aynı hastada serum+BOS leptini oranı tasarım kaydı; insan oran verisi ve kayıtlı emsal (İddia 1926–1928)

`#VA-44` `#BOS-serum-orani` `#arastirma-tasarimi` `#registry` `#K5`

**Tarih:** 2026-11-21
**K13 Ön-Kayıt:** [`scratch/k13-t491.md`](../scratch/k13-t491.md) — aramadan **önce** kaydedildi.

> ⚠ **§A.4 UYARISI:** Bu turda yazılan **yalnızca mekanizma testi için araştırma tasarımı kaydıdır**. Özneye özel ajan seçimi, doz önerisi veya kişiselleştirilmiş protokol **yoktur**; aşağıdaki "tasarım" Laboratuvar/araştırma düzeyinde bir ölçüm planıdır, klinik reçete değildir. İlaç adı yalnızca literatürdeki kanıt zincirini tanımlamak için anılır.

## ÖZET KARTI

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 1926–1928 (3) | 672/VA-44 (tasarım gerekçesi güncellendi) | 0 — VA-44 açık kalır, **tasarım olgunlaştı** | 2 (Ö1 kısmen, Ö3 yanlış) |

## §1 — K13 sonucu

| Ön-Kayıt | Beklenen | Gerçekleşen | Sonuç |
|---|---|---|---|
| **Ö1** | Fibrat+BOS leptini kaydı yok | **Kısmen doğru:** `fenofibrate AND leptin` → **2** kayıt (NCT01099176, NCT00745407), ikisi de tamamlanmış, **BOS sonlanımı yok**. AMA geniş `CSF AND leptin` sorgusu **7** kayıt verdi ve içinde **NCT03974139** (*Impact of Metformin on Leptin Transport in CSF of Obese Patients*, durum **UNKNOWN**) var → *herhangi bir müdahale+BOS leptini* tasarımı daha önce kaydedilmiş | ⚠ **Kısmen** |
| **Ö2** | BOS:serum oranı tekrarlanabilir | **Güçlü doğrulama:** Pané 2026 (PMID 41507035, n=33+13) oranı doğrudan hesapladı; Berger 2026 (PMID 42875018) oranın kilo kaybıyla arttığını gösterdi | ✅ **Tuttu** |
| **Ö3 (K5)** | Obezitede oran ilişkisiz olabilir | **YANLIŞ:** obezitede oran **azalmış** (Pané 2026), kilo kaybıyla **artıyor**. Ama farklı bir aleyhte bulgu çıktı: oran **kilo sonlanımını öngörmüyor** | ❌ **Yanlış** |

## §2 — Kayıt taraması (ClinicalTrials.gov API v2, 2026-11-21)

- `query.term=fenofibrate AND leptin` → **totalCount 2**: **NCT01099176** (*Effects of Hypolipemic Treatment on Adipokines*, COMPLETED; birincil=adipokines, ikincil=proinflamatuvar sitokinler), **NCT00745407** (*Effects of Fenofibrate on Adipocytokine Levels In Hypertriglyceridemic Patients*, COMPLETED). **Ne BOS ne de oran sonlanımı var** → fibrat kolu için VA-44 açık.
- `query.term="cerebrospinal fluid" AND leptin` → **totalCount 7**: NCT00283894 (narkolepsi), NCT01792193 (Parkinson), NCT05288842 (tanycit/AD-FTD, RECRUITING), **NCT03974139** (*Impact of Metformin on Leptin Transport in Cerebrospinal Fluid of Obese Patients*, **UNKNOWN**), NCT02109094, NCT04860414, NCT04561427.
- → **Önemli:** BOS leptin taşınmasını bir müdahaleyle ölçme fikri **yeni değil**; metformin denemesi kayıtlı ama sonuç/durum belirsiz (UNKNOWN). Bu, tasarımın uygulanabilirliğine dair dolaylı kanıt ve aynı zamanda **sonuç yayınlanmamışsa tekrar riski** uyarısıdır.

## §3 — İnsan BOS:serum oranı kanıtları (yeni)

1. **PMID 41507035** — Pané A ve ark., *JCEM* 2026;111(6):e1515-e1522. Prospektif longitudinal kohort, **33 obez kadın + 13 yaş kontrol**; başlangıç ve bariatrik cerrahi sonrası 1. yılda **plazma/BOS örneklemesi + DXA**; **"CSF-to-plasma leptin ratio was calculated to assess brain leptin transport efficiency."** Başlangıçta obez grupta plazma ve BOS leptini **yüksek**, **oran düşük**; cerrahi sonrası taşıma verimliliği **belirgin iyileşti**; iki leptin de düştü ama **BOS düşüşü daha az belirgindi**. ⚠ **K5:** ne başlangıç BOS leptini ne de oran, 1. yıl kilo kaybını öngördü; orta vadeli kilo yörüngeleriyle ilişkili değildi. → oran bir **mekanizma sonlanımıdır, kilo kaybının vekili değildir**. (İddia 1926)
2. **PMID 42875018** — Berger DM ve ark., *J Neuroendocrinol* 2026;38(10):e70292. Diyet (n=14, WL %12.5) vs cerrahi (n=18, WL %15.0); plazma ve BOS leptini **benzer büyüklükte azaldı**, **CSF/plazma oranı benzer şekilde arttı**; 1. yılda oran artışı sürdü. → kilo kaybının yolu (diyet vs cerrahi) oran yanıtını değiştirmiyor; **oran, yağ kütlesi değişimine duyarlı bir ölçüm**. (İddia 1927)
3. PMID 40883862 (T488): BOS/plazma leptini r=0.79 (AD kohortu) → ölçüm tekrarlanabilir, LP araştırma kohortlarında yapılabiliyor.

## §4 — ARAŞTIRMA TASARIMI KAYDI (VA-44'ü kapatacak ölçüm; klinik reçete DEĞİL)

**Soru:** TG düşürülmesi, **yağ kütlesi değişmeden** leptinin BOS:serum oranını artırır mı? (Banks 2004 fare + Damci 2003 insan serum verisinin nedensel birleşimi)

| Eleman | Kayıt |
|---|---|
| **Birincil sonlanım** | Aynı kişide **BOS leptini / eşzamanlı serum leptini oranının** müdahale öncesi → sonrası değişimi (Paired, aynı immunoassay, aynı zaman noktasında alınmış örnekler) |
| **Neden oran?** | Mutlak BOS leptini plazmayla birlikte düşüyor (T489: Damci 2003, Koh 2011) → yalnızca BOS konsantrasyonu yanıltıcı; oran **taşıma verimliliğini** izole eder (Pané 2026 yöntemi) |
| **Kritik ayırım** | **Kilo/yağ kütlesi stabilitesi** zorunlu: Pané 2026 ve Berger 2026 oranın kilo kaybıyla değiştiğini gösterdiği için, bariatrik sonuçlar TG etkisini **maskeler**. TG düşürücü müdahalenin bu tasarımda yağ kütlesini değiştirmemesi gerekir (Damci 2003'te BMI sabit kalmıştı) |
| **Eş ölçümler** | Serum TG, **BOS TG** (Banks 2018: 0.65±0.06 mg/dL), BMI/DXA yağ kütlesi, eGFR (BOS leptini renal kliresten etkilenir), cinsiyet/yaş |
| **Kontrol** | Aynı kişi kendi kontrolü (within-subject); ayrıca TG düşmeyen plasebo kolu — Niraula 2025 (PMID 40418654) null'unu hesaba katmak için |
| **Fizibilite** | LP araştırma kohortlarında rutin: n=140 AD kohortu (PMID 40883862), n=33+13 bariatrik kohort (PMID 41507035), kayıtlı metformin denemesi (NCT03974139) |
| **Yorum sınırı** | Oran kilo sonlanımını öngörmüyor (Pané 2026, Berger 2026) → **mekanizma kanıtıdır, ağırlık yönetimi vekili değildir** |
| **Durum** | ⛔ **Henüz yapılmadı** — ne yayımlanmış ne kayıtlı fibrat+BOS-leptini çalışması var (§2) |

## §5 — Ne değişti

- **VA-44**: açık kalır ama gerekçesi üçüncü kez daraldı: "LP imkânsız" (T487) → "sonlanım seçilmedi" (T488) → **"oran ölçülebilir ve kilo duyarlı; eksik olan TG'yi yağ kütlesinden ayıran tasarım"** (T491). `veri-aciklari.md` satırı güncellendi.
- **İddia 1926–1928** eklendi.
- Türetilmiş dosyalar yenilendi.

## §6 — Açılan borçlar / kendi hatalarım

| Borç | Durum |
|---|---|
| VA-44 | ⛔ açık — tasarım kaydedildi, veri yok |
| NCT03974139 (metformin+BOS leptini) sonucu | 🔍 **yeni borç** — durum UNKNOWN; sonuç yayınlanmış mı? T492 adayı |
| Ö3 yanlıştı: oran obezitede azalıyor, kilo kaybıyla artıyor | §1'e kaydedildi |

**Kendi hatalarım:** Ö1'i "fibrat özelinde" doğru ama genel olarak yanlış kurmuştum — kayıt taramasını dar terimle sınırlamışım; geniş sorgu metformin emsalini çıkardı. Ö3'ü de ters yönde tahmin etmişim: insan verisi oranın obezitede **düşük** olduğunu gösteriyor. İki yanlış öngörü §1'de açıkça işaretli.
