# Tur 587 — İnsan hipotalamus tek-hücre atlaslarında fruktoz/poliol makinesi: rapor yok (İddia 2307–2311)

`#HYPOMAP` `#tek-hucre` `#SLC2A5` `#AKR1B1` `#SORD` `#bosluk` `#ifade-≠-fonksiyon`

**Tarih:** 2026-11-22
**K13 ÖN-KAYIT:** [`scratch/k13-t587.md`](../scratch/k13-t587.md) — **arama ÖNCESİ yazıldı** (disiplin korundu).
**Kapsam:** T577 insan CNS fruktoz ölçümü, T579 kloroid GLUT5, T580 mikroglial substrat kaydedildi; **insan hipotalamus snRNA atlantarında SLC2A5/KHK/AKR1B1/SORD hücre-tipi ifadesi** hiç aranmadı.

> §A.4: kaynak denetimidir; ajan/doz/protokol önerisi YOK.

## ÖZET KARTI

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 2307–2311 (5) | 4 (2307/2308/2309/2311) | 0 — **insan CNS+leptin+iştah üçlüsü açık (T578)** | 0 (Ö1/Ö2 boşluk, Ö3 doğru) |

## §1 — K13 sonucu

| Ön-Kayıt | Beklenen | Gerçekleşen | Sonuç |
|---|---|---|---|
| **Ö1** | Atlaslarda makine ifadesi | **Boşluk:** HYPOMAP (433.369 hücre) ve diğer insan atlantarında fruktoz/poliol genleri abstract düzeyinde rapor edilmiyor | ✅ **Tuttu (boşluk)** |
| **Ö2** | LEPR/POMC kolokalizasyon | **Boşluk:** aynı çalışmada fruktoz makinesi + LEPR/POMC/AgRP kolokalizasyonu yok | ✅ **Tuttu (boşluk)** |
| **Ö3** | İnsan üçlüsü | **Doğru:** T578 iki kaynakla açık | ✅ **Tuttu** |

## §2 — Kanallar

- `"human hypothalamus" AND single-cell AND (GLUT5 OR KHK OR AKR1B1 OR SORD)` → **2 hit** (27393312 mikroglia fenotipi 2016; 32840677 EASD toplantı özeti) — **ikisi de aranan hücre-tipi ifade raporu değil**.
- `"human hypothalamus" AND snRNA AND (SLC2A5 OR aldose reductase)` → **1 hit** (42982552, 2027, Prader-Willi/DGKκ — ilgili değil).
- `TITLE:"human hypothalamus" AND (single-cell OR snRNA OR scRNA)` → **22 hit**: **39910307 HYPOMAP** (2025, 433.369 insan hipotalamus hücresi + spatial transkriptomik, 452 hücre tipi, 291 nöronal küme BMI-GWAS genleri için zengin, POMC nöron kimliği insan-fare farkı) — abstract'te **GLUT5/SLC2A5, KHK, aldose redüktaz, SORD, fruktoz veya leptin geçmiyor**; 34879244 (2022, fetal gelişim atlası) bunlardan hiçbirini içermiyor.
- `hypothalamus AND single-cell AND (SLC2A5 OR GLUT5) AND (leptin OR POMC OR AgRP)` → **114 hit**, başlıklar derleme; **40349341** (fare çok-doku scRNA: hipotalamik nöronlar fruktoza duyarlı) ve **40653085** (fruktoz → ARC NPY/AgRP eksitatif sinaptik aktivite) **zaten ledger'da** — insan değil, aynı zamanda makine genlerini raporlamıyor.

⚠ **Boşluk kayıtları**, olumsuz sonuç değil (K12f). ⚠ **Önemli sınır:** HYPOMAP'ın ek verilerinde bu genler bulunabilir; biz **indekslenmiş abstract düzeyinde rapor bulamadık** — «insan hipotalamusu bu genleri ifade etmiyor» hükmü verilmedi (T586 500/503 dersi: kanal sonucu ≠ veri yokluğu).

## §3 — Hüküm ve kalibrasyon

- **Ö1/Ö2 boşluk:** insan hipotalamus atlantarı var ama fruktoz/poliol makinesinin hücre-tipi ifadesi ve LEPR/POMC ile kolokalizasyonu indekslenmiş birincil raporda yok.
- **Ö3 doğru:** T578 merkezi üçlüsü (2106/2112/2118) açık; ifade atlası eklemek sonlanım kanıtı eklemez — **ifade ≠ fonksiyon** (K12f).
- **K12e/K12f/K12g:** fare → insan aktarımı YASAK (40349341, 40653085); fetal → erişkin aktarımı YASAK (34879244); HYPOMAP'ın BMI/POMC bulguları fruktoz makinesine aktarılmaz.
- H03/Z4 korundu; diğer borçlar değişmedi. §A.4: öneri YOK.

## §4 — Ders

T585 (maruziyet+kompartman var, sonlanım yok) ve T586 (kompartman+sonlanım var, maruziyet yok) sonrası T587: **kompartman var (insan hipotalamus atlası), maruziyet-sonlanım makinesinin hücre-tipi ifadesi rapor edilmemiş**. Üç turda üç farklı eksik halka. Ayrıca disiplin gereği «atlanta var mı?» sorusu «abstract'te geçmiyor» ile sınırlandırıldı; **ek veri/tam metin doğrulaması yapılmadı** — bu bir açık borç olarak kaydedilir, olumsuz kanıt olarak değil.
