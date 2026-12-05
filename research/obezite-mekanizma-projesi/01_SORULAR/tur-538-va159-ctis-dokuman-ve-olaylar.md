# Tur 538 — VA-159 CTIS belgeleri ve olayları: sonuç yok, Çekya erken sonlandı (İddia 2070–2072)

`#VA-159` `#EU-CTIS` `#documents` `#events` `#K12g`

**Tarih:** 2026-11-21
**K13 Ön-Kayıt:** [`scratch/k13-t538.md`](../scratch/k13-t538.md) — arama ÖNCESİ kaydedildi.
**Kapsam:** T529, EUCT 2023-508307-21-00'u `retrieve` ile okumuş ama çıktı 6.000 karakterde kesilmiş — **`documents` ve `events` dizileri hiç görülmemişti**. Bu tur o iki katmanı okuyor.

> §A.4: kaynak denetimidir; ajan/doz/protokol önerisi YOK — ilaç adı yalnızca kaynak künyesinde geçer.

## ÖZET KARTI

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 2070–2072 (3) | 0 | 0 — VA-159 açık kalır | 0 (Ö1/Ö2/Ö3 doğru) |

## §1 — K13 sonucu

| Ön-Kayıt | Beklenen | Gerçekleşen | Sonuç |
|---|---|---|---|
| **Ö1** | Sonuç belgesi yok | **Doğru:** **172** belge — 87 bilgilendirilmiş onam (ICF), 46 rekrütasyon düzenlemesi, 19 protokol, 19 protokol özeti, 1 SmPC; **results/SAP/CSR belgesi yok** | ✅ **Tuttu** |
| **Ö2** | Tamamlanma olayı yok | **Doğru:** olay tipleri — 10× START_OF_TRIAL, 10× START_OF_RECRUITMENT, **1× END_OF_RECRUITMENT**, **1× EARLY_TERMINATION**; **END_OF_TRIAL / RESULTS yok**; `results: {}` boş | ✅ **Tuttu** |
| **Ö3** | Yeni kimlik yok | **Doğru:** tüm belge başlıkları **HBS-101-CL-312** / EUCT 2023-508307-21-00 — yeni protokol kodu yok | ✅ **Tuttu** |

## §2 — Yeni operasyonel bulgu: Çekya erken sonlandı

- **Çekya:** START_OF_TRIAL 2025-06-30 → START_OF_RECRUITMENT 2025-07-17 → **END_OF_RECRUITMENT 2025-12-15** → **EARLY_TERMINATION 2025-12-23**.
- **Gerekçe (kayıttan birebir):** *"Feasibility (recruitment issues, etc)"*.
- Diğer 9 ülke (Belçika, Danimarka, Fransa, Almanya, İtalya, Romanya, İspanya, İsveç, Polonya) yalnızca başlangıç olayları taşıyor; geçici durdurma (0) ve beklenmeyen olay (0) yok.
- ⚠ Bu, T529'da görülen `removedCountries: [Czechia]` alanının **nedenini** açıklıyor — ulusal düzeyde rekrütasyon sorunu, **etkinlik/güvenlik sinyali değil** (K12f: «early termination» ≠ «ilacın kötü olduğu»).

## §3 — Hüküm

- **VA-159 açık kalır:** ne sonuç belgesi ne tamamlanma olayı var; Faz 3'ün öngörülen bitişi **2027-03** (T529). T518 Faz 2 tam-metin sinyali (HQ-CT −3.1, keşifsel) korunur.
- **Yeni kayıt:** Çekya'nın 2025-12'ta fizibilite nedeniyle erken sonlandırılması — çalışmanın operasyonel durumuna ilişkin birincil kanıt.
- Diğer borçlar (VA-44, LEPTOB, 740, T495, SINTER) değişmedi.

## §4 — Ne değişti

- **İddia 2070–2072** eklendi; türetilmiş dosyalar yenilendi.

## §5 — Kalibrasyon

Ders: bir API yanıtının **kesilmiş çıktısı** bile sonraki turlarda yeni katmanlar barındırabilir — T529'da 6.000 karakterle kesilen `documents`/`events`, bu tur gerçek bir operasyonel bulgu (Çekya) verdi. Ayrıca «EARLY_TERMINATION» ifadesi ülke bazlı rekrütasyon kararıdır; **bütün çalışmanın başarısız olduğu** anlamına gelmez (K12f).
