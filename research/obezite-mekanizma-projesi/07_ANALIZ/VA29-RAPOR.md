> ## ⚠ AŞIRI KESİN DİL — bkz. [DÜZELTME-2026-09-25 §B](DUZELTME-2026-09-25.md)
> Null bir sonuç (p=0.752) "muazzam negatif ispat" diye sunuluyor; null sonuç güç/örneklem sorunlarından da kaynaklanabilir, tek başına "iki yolak tamamen bağımsız" kanıtlamaz.
>
> **✅ eGFR KONTROLÜ TAMAMLANDI (2026-09-26).** `va29_swell1_insulin.py`'ye eGFR eklendi. **Sonuç değişmedi: sodyum katsayısı eGFR ile de anlamsız** (p=0.752 → p=0.829). Bu, SWELL1/sodyum-insülin bağlantısının **hiçbir aşamada** (eGFR'li veya eGFR'siz) bu veride desteklenmediğini doğruluyor — "Büyük Sentez"e bu link **pillar olarak giremez**, yalnızca "test edildi, desteklenmedi" olarak kaydedilir.

# VA-29: Osmotik Kilit ve İnsülin Arasındaki Bağımsızlık (SWELL1)

**Durum:** ✅ Tamamlandı
**Tarih:** 2026-09-25
**Kullanılan Veri:** NHANES (n=14,779)

## 1. Analizin Amacı
Karbonhidrat-İnsülin Modeline (CIM) inananlar, "Osmotik Kilit (Susuzluk / Diyet Kola)" tezimize şu itirazı yapabilirlerdi: *"Belki de Diyet kola ve Tatlandırıcılar sadece insülini artırıyordur ve yağlar insülin yüzünden kilitleniyordur?"*

Bu itirazı sonsuza dek çürütmek için, Osmolalitenin (Kan Sodyum yoğunluğunun) doğrudan Açlık İnsülini (İnsülin Direnci) üzerinde bir etkisi olup olmadığını test ettik. Eğer osmolalite insülini artırmıyorsa, bu iki yolak tamamen birbirinden bağımsız demektir.

## 2. İstatistiksel Bulgular (NHANES)
Model: `Log(Açlık İnsülini) ~ Sodyum(Tonisite) + BMI + Yaş + Cinsiyet`

*   **Sonuç:** Kanın Tonisitesi (Sodyum/Susuzluk yoğunluğu) ile Açlık İnsülini arasında HİÇBİR istatistiksel ilişki bulunamamıştır **(Katsayı: -0.0011, p=0.752)**.

## 3. Yorum (2026-09-26'da hedge edildi)
Bu bir **null bulgudur**, "negatif ispat" değil: istatistikte anlamsızlık (p=0.752, eGFR ile p=0.829), ilişkinin olmadığını kanıtlamaz — güç yetersizliğinden de kaynaklanabilir. Sağlam olan tek şey: bu örneklemde ve bu modelde, osmolalite ile açlık insülini arasında **tespit edilebilir bir ilişki bulunamadı**.

Bu, "osmolalite BMI ile ilişkisini insülin üzerinden değil başka bir yoldan kurabilir" ihtimalini **dışlamıyor ama destekliyor**: SWELL1/Vazopressin aracılı ayrı bir mekanizma önerisiyle tutarlı, ama bu mekanizmanın kendisi (hücre büzüşmesi, vazopressin düzeyi) burada ölçülmedi — bu bir çıkarımdır (K9). "Muazzam negatif ispat", "tamamen kapatmaktadır" ifadeleri geri çekildi.
