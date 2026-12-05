# K13 ön kayıt: VA17D ilk 10 besin kodu, 2005–06 ve 2017–18

Veriler indirilmeden önce: CDC DR1IFF_D ve DR1IFF_J dosyalarını geçici indir, SHA-256 ile önceki VA34 kayıtlarıyla karşılaştır. Önce kaynak betiğin kişi-yıl-kod başına niasin toplamı, kod tüketicileri arasında ortalama ve hiç görünmeyen yıl-kod hücresine sıfır verme yöntemini aynen kullanarak ilk 15 farkı sırala. Ardından `DR1DRSTZ=1` koşuluyla aynı hesabı ayrı tekrarla. Her kodun iki dönemdeki bildiren kişi sayılarını ver; az sayıda bildirime dayalı sonuçları nüfus düzeyine genelleme. Ham veri veya kişi kimliği kaydetme.

Ö1: Filtresiz ilk 10'da hem 26153131 hem 95342000 yer alır (düşük güven; rapor bu iki bilgiyi ayrı verir). Ö2: Filtresiz ilk kod 95312400 olur (orta güven; eski rapor). Ö3: Güvenilir kayıt filtresi ilk 10 kodun en az birini değiştirir (düşük güven). En çok Ö1'in yanlış çıkmasını bekliyorum; raporun listesi eksik ve eski çıktı korunmamış olabilir. İki yıllık dönemler tüm yaşları kapsar; ağırlıksız tüketici-koşullu farklar nüfus katkısı, sıklık veya nedensellik değildir. Diğer beş dönem yalnız sıralamayı oluşturmada değil tüm yedi dönemin satır toplamı gibi iddialarda gerekli olacağından, burada onların yeniden üretildiği iddia edilmez.

## Sonuç — 2026-12-01

Ö1 ve Ö2 tuttu; Ö3 yanlış çıktı: güvenilir kayıt filtresi ilk 10 sırasını, değerleri ve kişi sayılarını değiştirmedi. Aşağıda kaynak betiğin yöntemiyle farklar verilmiştir; **2005'te her kod için n=0 olduğu için başlangıç ortalaması gözlenmiş bir sıfır değildir**. Farklar bu durumda 2017 tüketicilerinin ortalamasına eşittir. Kodların 8'i `9531` ile başlar; iki istisna vardır. İlk kod yalnız bir kişinin kaydına dayanır.

| Kod | 2017 eksi sıfır doldurulmuş 2005, mg | 2005 kişi | 2017 kişi |
|---|---:|---:|---:|
| 95312400 | 79,996 | 0 | 1 |
| 95312700 | 68,123 | 0 | 2 |
| 95310400 | 59,950 | 0 | 33 |
| 95311000 | 53,733 | 0 | 13 |
| 26153131 | 49,213 | 0 | 1 |
| 95312410 | 48,279 | 0 | 8 |
| 95312600 | 46,774 | 0 | 7 |
| 95342000 | 44,938 | 0 | 1 |
| 95310600 | 44,278 | 0 | 18 |
| 95310700 | 41,604 | 0 | 13 |

Bu farklılıklar nadir bildirimlere ve dönemler arası besin kodu değişimine duyarlıdır; kodun önceki dönemde görünmemesi ürünün tüketilmediğini kanıtlamaz. Ağırlıksız, tüm yaşlar için tek günlük tüketici-koşullu değerlerdir. 2005 ve 2017 kaynak dosyası özetleri sırasıyla `4bd05ebd1f1692645a2b73b96d30e94d0c2dc65e0c2c28100650d657d81eae5c` ve `dc0d7a563f393bd368e23b524fbfd6f98a960f3932bfa8931ca35e6dbb0b6d4f`; önceki kayıtlara eşleşti. Ham dosyalar tutulmadı.

Tekrar üretim: `python 07_ANALIZ/betik/va17d_kod_audit.py <DR1IFF_D.XPT> <DR1IFF_J.XPT>`; 15 kod için filtreli/filtresiz sonuçları, kişi sayılarını ve özetleri yazar. Tekrar üretim betiği aynı iki gerçek dosyayla yukarıdaki sonuçlara eşleşti.
