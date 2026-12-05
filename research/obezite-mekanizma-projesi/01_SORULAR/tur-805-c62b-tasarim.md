# T805 — Ç-62b tasarımı ön-kaydedildi: fruktoz biyobelirteç kohortu + SSB-vs-katı RKÇ + ülke serisi

#fruktoz #SSB #biyobelirtec #C62b #tasarim

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 3028 (D9) | Ç-62b borcu (T729) | Tasarım **ön-kaydedildi** (uygulama bekliyor) | 0 |

## K13 kartının sonucu
Ö1 **tuttu** — tekrarlı idrar fruktoz biyobelirteci + adipozite prospektif birincili bulunamadı (S1 üst kümesi derleme). Ö2 **erişilemedi** — sıvı-vs-katı ve MR sorguları Europe PMC 500 ile iki turda da sonuç vermedi; "yok" yazılmadı, boşluk kayıtlı. Ö3 **tuttu** — tasarım hazır. En çok yanlış çıkmasını beklediğim Ö1 tuttu.

## Arama kaydı (Europe PMC REST + NCBI fallback; 2026-12-05)
- K13 kartı aramadan ÖNCE yazıldı (scratch/k13-c62b.md); öngörüler sabitlendi.
- Odaklı geçişler: ilk tur 5 sorgunun tamamı HTTP 500; tekrar turunda S1 çalıştı (740 hit, üst küme derleme), S2/S3/S4 500/Error ile erişilemedi (iki deneme).
- K5 aleyhte ayrı geçiş: MR sorgusu erişilemedi (kayıtlı); S1 üst kümesinde tekrarlı-biyobelirteç birincili yok.
- Kimlik doğrulama: Europe PMC pmid.ps1 500 HTML döndü; NCBI E-utilities esummary ile 3 kimlik doğrulandı (22351714 Sievenpiper 2012, 23966427 Malik 2013, 23280226 Page 2013 — pubtype'larda geri-çekilme yok). Fallback açıkça kaydedildi.

## Tasarım özeti (ön-kayıtlı)
- A: tekrarlı idrar fruktoz/sukroz + adipozite yörüngesi; enerji+UPF ayarlı.
- B: sıvı-vs-katı eş-doz RKÇ ≥12hf, kilo birincil.
- C: ülke×dönem ilave-şeker serisi UPF-ayarlı (VA-188).
- Öngörüler: (i) biyobelirteç null (ayarlı); (ii) sıvı>katı; (iii) ters seri. Dışlama: tek-örnek/enerji-eşleşmesiz geçersiz.

## Kendi hatalarım
Yok — 500 yanıtları "yok" sayılmadı; S2/S4 sorgularının erişilemezliği tur kaydında açık bırakıldı, NCBI fallback kaynağı etiketlendi.
