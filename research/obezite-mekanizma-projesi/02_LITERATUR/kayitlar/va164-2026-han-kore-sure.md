# ÇALIŞMA KAYDI — VA-164 Kore ulusal süre serisi

> Kaynak sorgu (Europe PMC REST + web, damga 2026-11-04): TITLE_ABS:(breastfeeding OR "breast feeding") AND TITLE_ABS:(rate OR trend OR secular OR duration) AND TITLE_ABS:(national OR population)
> T248 omurgasının üstüne eklenir: T248 dışı, daha yeni (2026) + daha derin (LBW alt-kırılımı + joinpoint) kesit.

---

## KÜNYE
- **Başlık:** Trends in breastfeeding duration in Korea from 2007 to 2022 and implications for low-birth-weight infants: a repeated cross-sectional study
- **Yazarlar / yıl / dergi:** Han S, Shin BS, Park PG / 2026 / Translational Pediatrics 15(2):39
- **DOI / PMID:** 10.21037/tp-2025-aw-813 / PMID 41810206 (Europe PMC ile doğrulandı; PMCID PMC12969194)
- **Tam metne erişildi mi:** evet (PMC açık erişim; Figür 1 + Tablo 1/2/3 okundu)
- **Supplement okundu mu:** hayır (ana metindeki Tab/Fig trend sayıları için yeterli; Tablo S1 yalnızca dalga-içi demografik dağılım)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / VA-164 turu literatür alt-ajanı

## SINIFLANDIRMA
- **D kodu:** D9 (ulusal tekrarlı-kesitsel anketlerin zaman serisi; ekolojik/zaman-serisi korelasyonu)
- **E kodu:** E4 · **Gerekçe:** kullanılan doz = yok (kategori maruziyet: anne-baba beyanı emzirme süresi + EBF-3/EBF-6 sınıfı) ; insanda ölçülen aralık = yok (biyobelirteç yok) ; oran = hesaplanamaz
- **İlgili katman(lar):** L9 (gelişimsel programlama: erken bebeklik beslenmesi — formül vs anne sütü, LBW alt grubu)
- **İlgili hipotez kartı/kartları:** VA-164 turu (bebek beslenmesi zaman-kapısı); kart eşleşmesi ana oturuma ait
- **Rakip model bağlantısı:** M-DEV

## TASARIM
- **Model sistemi:** insan popülasyonu; Kore Ulusal Sağlık ve Beslenme İnceleme Anketi (KNHANES) 2007–2022; anket sırasında 12–48 aylık çocuklar (anneleri yanıtlıyor)
- **n:** toplam 4080 çocuk (227'si düşük doğum ağırlıklı <2.5 kg) ; grup başına: LBW 227, normal 3853 ; **biyolojik replikat** 4080 / teknik replikat yok (anket)
- **Süre:** 16 yıllık seri (2007–2022 yıllık dalgalar; Joinpoint tek kırılma testi)
- **Maruziyet / müdahale:** yok (gözlemsel süre serisi); LBW, erkek cinsiyet, kırsal/kentsel, maternal sigara/egitim Cox modelinde kovaryat
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** yok (zaman-içi karşılaştırma)
- **Randomizasyon:** yok · **Körleme:** katılımcı yok / uygulayıcı yok / analiz yok (anket verisi)
- **Birincil sonlanım (önceden belirlenmiş):** ortalama emzirme süresi trendi + APC (Joinpoint); ikincil: EBF-3/EBF-6 prevalansı, kesilme hazardı (Cox)
- **Ölçüm yöntemi:** anne-baba beyanı (recall): "formülden bağımsız emzirme süresi" + "yalnızca anne sütü" EBF tanımı; tartı/biyobelirteç yok
- **Kayıt (registry) no ve protokol uyumu:** yok (STROBE kontrol listesi ekinde; sonlanım kayması saptanmadı)

### Tasarım kontrol listesi
Hayvan/hücre çalışması değil — uygulanamaz.

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | 2007 | 2015 | 2022 | APC 2007–2015 | APC 2015–2022 | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Ort. emzirme süresi, toplam (ay) | 8.53 ± 0.60 | 8.99 ± 0.54 | 4.64 ± 0.61 | −%0.59 (ns) | −%8.44* | Tablo 2 + Figür 1 |
| Ort. süre, LBW (ay) | 5.78 ± 2.58 | 4.57 ± 1.73 | 1.30 ± 0.34 | −%7.81* | −%7.81* (kırılma yok) | Tablo 2 + Figür 1 |
| Ort. süre, normal (ay) | 8.66 ± 0.61 | 9.22 ± 0.55 | 4.96 ± 0.66 | −%0.53 (ns) | −%8.16* | Tablo 2 + Figür 1 |
| EBF-3 prevalansı (tüm dönem havuzu) | 41.7% (n=1693/4080) | — | — | — | — | Tablo 1 |
| EBF-6 prevalansı (tüm dönem havuzu) | 35.0% (n=1420/4080) | — | — | — | — | Tablo 1 |
| Hiç emzirilmiş (ever-BF, havuz) | 88.9% (n=3628/4080) | — | — | — | — | Tablo 1 |
| Ort. süre havuz (2007–2022) | 8.16 ± 6.99 ay | — | — | — | — | Tablo 1 |

- **Dağılım ölçüsü:** ana tablolarda SD olarak verilmiş (yıllık ortalamalarda ±SE niteliğinde küçük değerler; Tablo 1'de SD açık) / belirtilmiş
- **Baz değer (baseline) ve mutlak ölçek:** 2007 toplam baz 8.53 ay → 2022'de 4.64 ay (mutlak −3.89 ay, −%45.6); LBW 5.78 → 1.30 ay (mutlak −4.48 ay, −%77.5) (K8)
- **Doz–yanıt (K4):** doz seviyesi yok (maruziyet kategorik+zaman); monotoniklik uygulanamaz; zaman-trendi monoton azalan (2015 sonrası)
- **Zaman seyri:** Joinpoint kırılması 2015 (toplam ve normal grup); LBW'de kırılma yok — 2007'den beri monoton düşüş; takvim yılı başına kesilme hazardı HR=1.04/yıl (K6-zaman)
- **Etki büyüklüğü (standardize):** Cox: takvim yılı HR=1.04 (%95 GA 1.04–1.05); LBW HR=1.59 (1.50–1.69); erkek HR=1.11 (1.08–1.13); kentsel HR=0.91 (0.89–0.94); maternal sigara HR=1.23 (1.19–1.27) — Tablo 3
- **Dropout / kayıp veri:** anket yanıt oranı raporda verilmemiş; KNHANES örnek ağırlıkları + karmaşık tasarım düzeltmesi uygulanmış; 12–48 ay recall penceresi
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Figür 1'de yıllık ortalamaların eğrisi (2015 zirvesi ~9 ay, 2022 ~4.6 ay); EBF-3/EBF-6'nın yıllık trendi verilmemiş (yalnızca havuz prevalans) — eksiklik olarak işaretli

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** Kore'de ortalama (herhangi-)emzirme süresi 2007–2015'te plato (~8.5–9 ay), 2015'ten sonra keskin düşüş (2022: 4.6 ay; APC −%8.44/yıl). LBW'de düşüş tüm dönem monoton (APC −%7.81, kırılmasız) ve 2022'de ~1.3 ay. Münhasırlık sınıfı kaydı: any-BF süre + EBF-3/EBF-6 nokta prevalans (havuz %41.7 / %35.0, yıllık seri yok). Dönüm yılı = 2015 (toplam popülasyon).
- **Ne göstermiyor (sık yapılan aşırı-okuma):** Düşüşün nedenini göstermiyor (COVID, işgücü, formula fiyatı test edilmedi); EBF süresinin yıllık seyrini göstermiyor; LBW'de NICU/formül mekanizması ölçülmedi (tartışma spekülasyonu).
- **Nedensellik etiketi (K6):** KORELE · **Gerekçe:** D9 zaman serisi; karıştırıcı kontrolü Cox ile kısmi ama maruziyet öz-bildirimi, ekolojik tasarım.
- **Ters nedensellik kontrolü (K7):** uygulanabilir değil (zaman serisi; birey-içi yön testi yok); LBW→erken kesilme yönü biyolojik olarak olası ama ayrıştırıcı veri yok.
- **İnsana çeviri mesafesi:** doğrudan insan popülasyon verisi; çeviri mesafesi = recall yanlılığı (48 aya kadar geriye dönük) + EBF yıllık serisinin yokluğu.

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "Emzirme süresi Kore'de azalıyor, LBW'de daha belirgin; hedefli destek gerek"; düşüşün 2015 sonrası fertilite çöküşüyle koşut sosyoekonomik baskılara bağlı olabileceği (Discussion spekülasyonu); erkek bebekte daha kısa süre (ABD/Çin/Hispanik paraleli).
- **Veriyle uyumlu mu:** kısmen · **Fark nerede:** trend verisi sağlam (Joinpoint + CI); ancak "neden" iddiaları (COVID, sosyoekonomik baskı, NICU/formül mekanizması) bu veride test edilmedi — yazarlar da sınırlılık olarak yazmış.

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** 48 aya kadar geriye dönük recall (yanlılık, özellikle sürede yuvarlama); EBF'nin yıllık trendi raporlanmamış (münhasırlık sınıfı zaman seyrinden yoksun); KNHANES emzirme sorularının dalgalar arası kelime-kelime denkliği test edilmemiş.
- **İstatistik sorunları:** yıllık ortalamalardaki ± değerlerin SE/SD etiketi muğlak (Tablo 2'de SD yazıyor ama büyüklük SE'yi düşündürüyor); çoklu karşılaştırma düzeltmesi belirtilmemiş (Cox'ta çok kovaryat).
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** fon yok beyanı; COI yok beyanı.
- **Tekrarlanabilirlik (K10):** bağımsız tekrar = var (aynı KNHANES'ten Kang vd. 2025 Clin Exp Pediatr, 2007–2021 Ulusal Bebek tarama kohortu — bu kaydın References'ında ref 11; yön uyumlu) ; etki büyüklüğü tekrarda = aynı yönde düşüş.

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (iddia-defteri satır no — ana oturum atar)
- **Bu çalışmanın zayıflattığı iddia(lar):** —
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Kang M vd. 2025 Clin Exp Pediatr (KNHANES dışı ikinci ulusal kohort 2007–2021; PMID 40776657); Huh vd. 2021 IJERPH (Kore emzirme belirleyicileri); Chung vd. 2013 JKMS (1994–2012 Kore-OECD karşılaştırması)
- **Açtığı veri açığı:** Kore'de EBF-3/EBF-6'nın yıllık serisi yok (yalnızca havuz); formula-protein kompozisyonu ve NICU maruziyeti LBW düşüşünü açıklamada ölçülmedi
