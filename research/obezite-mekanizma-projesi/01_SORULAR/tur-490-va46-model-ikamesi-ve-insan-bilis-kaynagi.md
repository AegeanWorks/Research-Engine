# Tur 490 — "%46 TG düşüşü + biliş" sayısı BULUNDU ama MODEL İKAMESİ: Banks 2018 tam metni fare T-maze; insan biliş kaynağı Rogers 1989 (İddia 1923–1925)

`#model-ikamesi` `#tam-metin` `#gemfibrozil` `#bilis` `#K5`

**Tarih:** 2026-11-21
**K13 Ön-Kayıt:** [`scratch/k13-t490.md`](../scratch/k13-t490.md) — aramadan **önce** kaydedildi.
**Kapsam:** İddia 665 ve 672'de T489 sonrası korunan *"\"%46 TG düşüşü + biliş\" sayısı kaynaksız"* şerhi.

## ÖZET KARTI

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 1923–1925 (3) | 665, 672 (model ikamesi düzeltildi) | "%46 kaynaksız" şerhi kapandı | 2 (Ö1 yanlış, Ö3 yanlış) |

## §1 — K13 sonucu

| Ön-Kayıt | Beklenen | Gerçekleşen | Sonuç |
|---|---|---|---|
| **Ö1** | %46 birincil kaynakta yok, yuvarlanmış sayı | **YANLIŞ:** Banks 2018 tam metninde **birebir** *"The drug lowered serum triglyceride levels by 46%"* geçiyor | ❌ **Yanlış** |
| **Ö2** | Alıntı varsa kemiricide | **DOĞRU:** aynı paragrafta *"mice treated with or without gemfibrozil"*, T-maze, **n=18** | ✅ **Tuttu** |
| **Ö3 (K5)** | İnsan fibrat+biliş null çalışması var | **YANLIŞ:** pozitif insan RKÇ'si bulundu (Rogers 1989, n=44) | ❌ **Yanlış** |

**Kalibrasyon (§6):** Ö1'i %55 güvenle "sayı uydurma" dedim; yanlıştı. Sayı gerçekti, **türü** yanlıştı. Ders: bir sayının kaynağını ararken yalnızca *"sayı var mı?"* değil, *"hangi model sistemi?"* sorusu da ayrıca sorulmalı — bu projenin hata taksonomisindeki **model ikamesi** tam olarak bu.

## §2 — Arama kaydı

| # | Sorgu | Hit | Hüküm |
|---|---|---|---|
| Q1 | `TITLE_ABS:gemfibrozil AND (memory OR cognitive OR learning) AND TITLE_ABS:triglyceride` | **5** | İki ana aday: PMID 28990588 (Banks 2018), **PMID 2705633 (Rogers 1989)**; ayrıca Farr 2008 fare, 2025 derleme, gestasyonel olgu |
| Q2 | `ABSTRACT:"46%" AND ABSTRACT:triglyceride AND (fibrate OR gemfibrozil OR fenofibrate)` | 22 | Çoğu "46 yaş", "46.488 kişi" gürültüsü; **PMID 17971707** (ACTG A5186): %46 düşüş **balık yağına**, fenofibrat %58 — ayrı bir misatıf adayı |
| Q3 (K5) | `(fibrate OR fenofibrate OR gemfibrozil) AND cognitive AND (no change OR did not improve OR null)` | 17 | İnsan null **yok**; fare/insan karışık PPARα çalışmaları (41365480, 37697219) ve 2026 cTBI RKÇ'si (42814802, n=40, **pozitif**) |
| Q4 | `ABSTRACT:"acquisition" AND ABSTRACT:"retention" AND ABSTRACT:triglyceride AND ABSTRACT:gemfibrozil` | **0** | Özet düzeyi arama boş → **tam metin zorunlu** oldu (K12f) |

## §3 — Tam metin doğrulaması (belirleyici)

**PMID 28990588 / PMC5880581**, Banks WA ve ark., *Int J Obes* 2018;42(3):391-397 — NCBI E-utilities `efetch` ile tam metin XML okundu. Results bölümünden birebir:

> *"Learning and memory were tested in a T maze avoidance task in **mice** treated with or without gemfibrozil. **The drug lowered serum triglyceride levels by 46%** and the measures of both acquisition (learning) and retention (memory) correlated inversely with blood triglyceride levels (Figure 5a: r=0.703, n=18, P<0.01; Figure 5b: r=0.733, n=18, P<0.001). Gemfibrozil had no significant effect on brain or body weight."*

→ **%46 ve alıntı gerçektir, ama farelerdedir** (retired breeder, gemfibrozil 1 g/kg × 2/gün, T-maze). Aynı makalenin **insan** kısmı yalnızca **39 kişiden alınan BOS trigliserid ölçümüdür** (0.65±0.06 mg/dL, 21/39 MCI) — insanlarda bilişsel müdahale **yoktur**. Dolayısıyla 665/672'deki *"insan müdahalesi var, fibrat TG'yi %46 düşürüp bilişi düzeltti"* cümlesi **model ikamesidir** (kemirici verisi insan kaydı gibi sunulmuş). (İddia 1923)

**PMID 2705633** — Rogers RL, Meyer JS, McClintic K, Mortel KF. *Angiology* 1989;40(4 Pt 1):260-269, doi:10.1177/0003319789040004043. Başlık: *"Reducing hypertriglyceridemia in elderly patients with cerebrovascular disease stabilizes or improves cognition and cerebral perfusion."* Özetten: **n=44** yaşlı hipertrigliseridemik hasta, randomize gemfibrozil **600 mg/gün** vs kontrol; tedavi grubunda TG anlamlı düştü (**p<0.0005**),Cognitive Capacity Screening Examination skorları ve xenon-133 serebral kan akışı kontrol gruptan **anlamlı yüksek kaldı**; iyileşme tedavi süresiyle lineer korele. → **İnsan biliş kolunun gerçek birincil kaynağı budur; özette %46 yoktur.** (İddia 1924)

## §4 — K5 aleyhte geçiş

- Q4'te özet düzeyinde hiç sonuç yok → tam metine inildi; tam metin **lehte** sonucu verdi ama **tür yanlışlığını** ortaya çıkardı.
- Q3'te insan fibrat+biliş **null** çalışması bulunamadı; bulunan insan çalışmaları pozitif (Rogers 1989; 2026 cTBI RKÇ'si PMID 42814802, n=40, fenofibrat NfL ↓ + biliş ↑ — PPARα/ilyo-kaynaklı mekanizma, TG düşüşüyle bağlanmamış).
- ⚠ Ek misatıf adayı: PMID 17971707 (ACTG A5186) tam metninde **balık yağı TG'yi %46**, fenofibrat **%58** düşürüyor. %46'nın bu kaynaktan gelmediği, Banks 2018'de birebir geçtiği için kesinleşti.

## §5 — Ne değişti

- **İddia 672**: `"%46 TG+biliş" kaynaksız` şerhi → **doğrulandı ama fare** olarak düzeltildi; insan biliş kaynağı Rogers 1989 eklendi.
- **İddia 665**: *"insan müdahalesi var"* cümlesi **Kural 7** ile üstü çizilip model ikamesi şerhi düştü; kaynak hücresine PMID 2705633 eklendi.
- **İddia 1923–1925** eklendi.
- Türetilmiş dosyalar `uret.py` + `sentez_uret.py` ile yenilendi.

## §6 — Açılan borçlar / kendi hatalarım

| Borç | Durum |
|---|---|
| VA-44 | ⛔ açık — T490 bunu değiştirmedi ( insan biliş kaynağı BOS:serum leptin oranı ölçümü değil) |
| Yeni: Rogers 1989'un tam metninde TG düşüş yüzdesi var mı? | 🔍 düşük öncelik — yalnızca %46'nın kaynağını kesinleştirmek için; özette yok, tam metin erişimi ücretli |
| `%46` sayısının **insan** versiyonu aranmalı mı? | ⛔ hayır — sayının yeri kesin: Banks 2018 fare deneyi |

**Kendi hatalarım:** (1) Ö1 yanlıştı — sayı uydurma değildi. (2) Ö3 yanlıştı — insan null değil, pozitif RKÇ vardı. (3) T132/T150'den beri 665/672'de *"insan müdahalesi"* diye okunan satır aslında fare verisiydi; bunu **ben** T488/T489'da da fark etmeden taşıdım — iki tur üst üste aynı model ikamesini gözden kaçırdım.
