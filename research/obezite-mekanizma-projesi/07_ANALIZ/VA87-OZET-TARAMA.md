# VA87 — 500 alıntı eserinin özet düzeyinde sistematik taraması; matris v23

**Tarih:** 2026-11-23
**Kural:** Ledger'a yazmaz; ölçüm uydurulmaz.

## 1. Önceki turların boşluğu kapatıldı

VA84–VA86'da ~500 Semantic Scholar alıntı eserinin çoğu yalnızca **başlık** düzeyinde taranmıştı. Bu tur derin sayfaların (offset 100–400) **özetleri** de indirildi ve tüm 500 kayıt sistematik olarak taranmıştır.

| Tarama | Kapsam | Sonuç |
|---|---|---|
| Semantic Scholar | ~500 kayıt, özet düzeyi | **leptin geçen 19 kayıt** bulundu; **hiçbiri insan fruktoz+CNS+leptin üçlüsü değil** (sıçan veya derleme) |
| Europe PMC | 452 (erişilebilen dilim) | üçlü yok |
| OpenAlex | 136 kayıt | okunamadı (429, API anahtarı gerekli) — **NON_ANSWER** |

**Bu, üçlünün benzersizliğinin ilk sistematik doğrulaması**: PMID 25941364 yalnızca rastgele bulunmuş bir örnek değil; alıntı evreninin tamamında (erişilebilen kısmında) ikinci bir örnek yok. ⚠ OpenAlex'in 136 kaydı hâlâ okunamadı — "evrenin tamamı" ifadesi bu kayıtları kapsamaz.

19 leptin+CNS/fruktoz adayından öne çıkanlar: 30572328 (sıçan), 21684298 (sıçan, merkezi leptin yanıtı), 18703413 (sıçan, fruktoz-leptin direnci), 19064538 (derleme), 23512943 (insan leptini ama CNS yok — VA83'te zaten bağlı).

## 2. Eklenen düğümler

Ledger'da bulunmayan 4 mekanizma/derleme kaydı eklendi: **19064538** (`REVIEW_LINK`), **18703413** (`ANIMAL_MECHANISM`), **18784330** (`REVIEW_LINK`), **29961406** (`ANIMAL_MECHANISM`) — hepsi `mek:leptin`'e bağlandı.

## 3. Graf ve matris v23

| Ölçü | VA86 | VA87 |
|---|---|---|
| Kenar | 167 | **171** (+4) |
| Düğüm | 152 | **156** |
| Üçlü hücre | DOLU | DOLU (PMID 25941364) |

Betweenness: iddia 2263 **3158.8** > fruktoz 3107.8 > POMC-AgRP 2970.8 > leptin **2625.2** > hipotalamus 1831.2. Leptin 1977 → 2625 ile en büyük sıçramayı yaptı; yeni leptin kenarları düğümü merkeze çekti.

Matris **v23** — üçlü satırı sistematik tarama sonucunu taşıyor.

## 4. Dürüst kısıt

- Özet düzeyi taramadır; 19 adayın tam metni okunmadı (önceki turlarda seçici tam metin doğrulaması yapıldı).
- "0 üçlü" sonucu Semantic Scholar + Europe PMC kapsamı içindir; OpenAlex kapsam dışı.
- §A.4 korundu; ledger'a yazılmadı.

## 5. VA44 → VA87 zinciri

VA44–VA86 → **VA87: ~500 alıntı eseri özet düzeyinde sistematik tarandı, 19 leptin adayının hiçbiri insan üçlüsü değil; 4 yeni leptin mekanizma düğümü; 171 kenar/156 düğüm; matris v23 üçlü hücresi DOLU ve benzersizliği sistematik olarak doğrulandı**.

## 6. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va87_ozet_tarama.py
```

Ledger'a yazmaz; 5 çıktıyı deterministik olarak yeniden üretir.
