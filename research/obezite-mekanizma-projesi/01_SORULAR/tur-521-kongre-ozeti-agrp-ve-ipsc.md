# Tur 521 — Kongre özeti katmanı: iPSC-AgRP E_GABA yok, ama GABA_A α3 karşı-sinyali (İddia 2019–2021)

`#kongre-ozeti` `#iPSC` `#AgRP` `#GABAA-a3` `#K12e`

**Tarih:** 2026-11-21
**K13 Ön-Kayıt:** [`scratch/k13-t521.md`](../scratch/k13-t521.md) — arama ÖNCESİ kaydedildi.
**Kapsam:** T495 (iPSC-AgRP E_GABA) ve dolayısıyla 740 için **kongre özeti/meeting-abstract katmanı** ilk kez tarandı — T517'de bu katmanın Europe PMC dışında veri içerdiği keşfedilmişti.

> §A.4: kaynak denetimidir; ajan/doz/protokol önerisi YOK.

## ÖZET KARTI

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 2019–2021 (3) | 0 | 0 — T495 açık, 740 D3/E3 | 0 (Ö1/Ö3 doğru, Ö2 kanal hatası) |

## §1 — K13 sonucu

| Ön-Kayıt | Beklenen | Gerçekleşen | Sonuç |
|---|---|---|---|
| **Ö1** | İnsan iPSC-AgRP E_GABA özeti yok | **Doğru:** web ve Europe PMC taramasında insan iPSC-AgRP + reversal/klor/patch özeti **bulunamadı**; T504/T513 hükmü korundu | ✅ **Tuttu** |
| **Ö2** | EPMC meeting-abstract katmanı çalışıyor | **Kısmen yanlış:** `PUB_TYPE:"Meeting Abstract" AND TITLE_ABS:AgRP` → **0 hit** (bilinen terimle bile 0) → alan **indekslenmemiş**, kanal doğrulanamadı; «yok» hükmü verilmedi | ⚠ **Kanal hatası** |
| **Ö3** | Patch-clamp özeti var mı | **Doğru:** BNA 2023'te **fare** NPY/AgRP nöronlarında whole-cell patch-clamp özeti bulundu (aşağıya bakın) | ✅ **Tuttu** |

## §2 — Yeni kayıt: BNA 2023 Festival of Neuroscience, Poster M_PZ3_081

**«Control of NPY/AGRP neuron firing and body weight by synaptic GABA_A receptor α3 subunits»** — Yuri Nishimura, University of Sussex (PMC10236260, açık erişim özet kitabı).
- NPY-GFP farelerden ARC dilimleri; **whole-cell patch-clamp** ile NPY/AgRP nöronlarına GABAerjik inhibitör akımlar izole edildi.
- GABA_A aracılı sinaptik inhibisyon, AgRP ateşlemesini **milisanlar içinde uzun süreli** olarak baskılıyor.
- Akımlar **bifazik** (hızlı + yavaş bileşen).
- AgRP nöronlarında viral shRNA ile **gabra3 (GABA_A α3) knockdown'ı yavaş bileşeni seçici olarak bozuyor ve vücut ağırlığını anlamlı artırıyor**.

⚠ **Kapsam:** **fare**, **reseptör alt birimi** mekanizması — **E_GABA ters potansiyeli / klor / KCC2-NKCC1 ölçümü YOK**; insan iPSC değil. Europe PMC'de yazar+konu araması **dergi yayını bulamadı** → **kongre özeti statüsü (D3/E3 tavanı)** korunur.

## §3 — Hüküm

- **T495 tasarım borcu açık kalır:** kongre özeti katmanında da insan iPSC-AgRP E_GABA ölçümü yok.
- **740 için yeni komşu karşı-sinyal:** GABA_A α3 aracılı yavaş inhibisyonun gıda alımı/kilo kontrolü için gerekli olduğunu gösteren bir kongre özeti — T512'deki tonik-inhibisyon kaydı ve T517'deki bumetanide/KCC2 verisiyle birlikte, «HFD → AgRP'de inhibisyon kaybı» genellemesini daha da sınırlar. ⚠ Fakat **aynı yapı değil** (reseptör alt birimi ≠ klor denge potansiyeli) → K12e gereği kanıt aktarımı yapılmadı; 740'ın derecesi **D3/E3** kalır.
- Diğer borçlar (VA-44, LEPTOB, SINTER, VA-159) değişmedi.

## §4 — Ne değişti

- **İddia 2019–2021** eklendi; türetilmiş dosyalar yenilendi.

## §5 — Kalibrasyon

Ö2'de «meeting-abstract alanı çalışıyor» varsayımım yanlıştı — T518'de pitolisant için 0 almıştım, burada da AgRP için 0 aldım; **bilinen terimle bile 0 dönmesi alanın indekslenmediğini gösterir** (T510 FULL_TEXT, T514 CTIS şeması derslerinin EPMC versiyonu). Web araması bu kanal hatasını telafi etti ve gerçek bir özet bulundu.
