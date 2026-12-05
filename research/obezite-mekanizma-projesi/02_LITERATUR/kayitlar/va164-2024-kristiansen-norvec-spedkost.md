# ÇALIŞMA KAYDI — VA-164 Norveç ulusal Spedkost serisi

> Kaynak sorgu (Europe PMC REST + web, damga 2026-11-04): TITLE_ABS:(breastfeeding OR "breast feeding") AND TITLE_ABS:(rate OR trend OR secular OR duration) AND TITLE_ABS:(national OR population)
> T248 omurgasının üstüne eklenir: T248 dışı, daha derin kesit (katı-gıda zamanlaması × emzirme kesilmesi + 6ay/12ay eşik-kırılımı + ebeveyn-izni bağlamı).

---

## KÜNYE
- **Başlık:** Secular trends in infant feeding practices during the first year of life in Norway: findings from 1998 to 2019 – the Spedkost surveys
- **Yazarlar / yıl / dergi:** Kristiansen AL, Myhre JB, Paulsen MM, Totland TH, Lande B, Andersen LF / 2024 (çevrimiçi 2023) / British Journal of Nutrition 131(5):851–859
- **DOI / PMID:** 10.1017/S0007114523002246 / PMID 37822223 (Europe PMC ile doğrulandı; PMCID PMC10864993)
- **Tam metne erişildi mi:** evet (PMC açık erişim; Tablo 1/2/3 + Figür 1a–c okundu)
- **Supplement okundu mu:** hayır (supplement yok)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / VA-164 turu literatür alt-ajanı

## SINIFLANDIRMA
- **D kodu:** D9 (üç ulusal beslenme anketinin zaman serisi + anket-içi Cox; ekolojik/zaman-serisi)
- **E kodu:** E4 · **Gerekçe:** kullanılan doz = yok (sınıf maruziyet: herhangi-emzirme + katı-gıda başlama yaşı ≤3.5 / 4–4.5 / ≥5ay) ; insanda ölçülen aralık = yok (süt kompozisyonu/biyobelirteç yok) ; oran = hesaplanamaz
- **İlgili katman(lar):** L9 (gelişimsel programlama: ilk-1000-gün beslenmesi; katı-gıda zaman-kapısı × emzirme süresi etkileşimi)
- **İlgili hipotez kartı/kartları:** VA-164 turu (bebek beslenmesi zaman-kapısı); kart eşleşmesi ana oturuma ait
- **Rakip model bağlantısı:** M-DEV

## TASARIM
- **Model sistemi:** insan popülasyonu; Norveç ulusal Spedkost anketleri — Spedkost 1 (1998–99, 1998 doğumlular), Spedkost 2 (2006–07), Spedkost 3 (2018–19); yalnızca İskandinavya-doğumlu anneler
- **n:** toplam 4858 ebeveyn-bebek ikilisi (S1 1537, yanıt %52; S2 1490, yanıt %52; S3 1831, yanıt %64) ; katı-gıda×kesilme analizinde yalnızca katı-gıda başlarken hâlâ emzirilenler (S1 1156, S2 1067, S3 1464) ; **biyolojik replikat** yukarıdaki sayılar / teknik replikat yok
- **Süre:** 20 yıllık seri (3 nokta: 1998/2006/2018 doğum kohortları; 6. ve 12. ayda izlem)
- **Maruziyet / müdahale:** yok (gözlemsel); katı-gıda başlama yaşı grupları (≤3.5 / 4–4.5 / ≥5ay) Cox modelinde maruziyet-benzeri değişken; kovaryatlar: cinsiyet, doğum ağırlığı, gestasyon, maternal yaş/sigara/medeni-durum/eğitim/istihdam, parite
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** referans grup = katı-gıdaya ≤3.5ayda başlayanlar (Tablo 3)
- **Randomizasyon:** yok · **Körleme:** katılımcı yok / uygulayıcı yok / analiz yok
- **Birincil sonlanım (önceden belirlenmiş):** 6. ve 12. ayda herhangi-emzirme prevalansı (seküler trend) + ilk-yılda emzirme kesilme hazardı (Cox)
- **Ölçüm yöntemi:** yarı-kantitatif FFQ (6. ve 12. ayda posta/web; kesilmeye yakın zamanlı → recall yanlılığı düşük); emzirme süresi hafta (≤7hf) / ay (2–12ay) kaydı; süt miktarı ölçülmedi
- **Kayıt (registry) no ve protokol uyumu:** Norveç Araştırma Verisi Merkezi onayı (ref 432559); immortal-time yanlılığı için taban-noktası kaydırmalı duyarlılık analizi yapılmış (sonuç değişmedi)

### Tasarım kontrol listesi
Hayvan/hücre çalışması değil — uygulanamaz.

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım (münhasırlık sınıfı) | Spedkost 1 (1998–99) | Spedkost 2 (2006–07) | Spedkost 3 (2018–19) | p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|
| Herhangi-emzirme 6.ay (süre eşiği ≥6ay) | %77 (1185/1537) | %80 (1187/1490) | %77 (1401/1831) | 0.078 | Tablo 2 |
| Herhangi-emzirme 12.ay (süre eşiği ≥12ay) | %41 (634/1537) | %48 (701/1490) | %51 (938/1831) | <0.001 | Tablo 2 |
| Katı-gıda ≤3.5ay | %24 (333) | %12 (155) | %6 (104) | <0.001 | Tablo 2 |
| Katı-gıda 4–4.5ay | %47 (647) | %42 (549) | %63 (1129) | — | Tablo 2 |
| Katı-gıda ≥5ay | %29 (406) | %46 (595) | %31 (554) | — | Tablo 2 |
| Kesilme HR ≥5ay vs ≤3.5ay (adj.) | 0.98 (0.77–1.25), p=0.862 | 0.43 (0.31–0.60), p<0.001 | 0.44 (0.29–0.67), p<0.001 | — | Tablo 3 |
| Kesilme HR 4–4.5ay vs ≤3.5ay (adj.) | 0.97 (0.78–1.21) | 0.88 (0.64–1.20) | 0.95 (0.65–1.41) | — | Tablo 3 |
| Ort. süre S2: ≤3.5 / 4–4.5 / ≥5ay | — | 9.3 / 9.8 / 11.1 ay | — | — | Metin (%95 GA'lı) |
| Ort. süre S3: ≤3.5 / 4–4.5 / ≥5ay | — | — | 9.7 / 10.4 / 11.3 ay | — | Metin (%95 GA'lı) |

- **Dağılım ölçüsü:** yüzde + n (ki-kare); HR için %95 GA; ortalama süre için %95 GA / belirtilmiş
- **Baz değer (baseline) ve mutlak ölçek:** 12.ay herhangi-emzirme 1998→2018: +10 puan (41→51); 6.ay plato (77–80). Katı-gıda ≤3.5ay: −18 puan (24→6). EBF serisi yok (K8 — münhasırlık sınıfı eksik)
- **Doz–yanıt (K4):** katı-gıda zamanlaması üç seviyeli: S2/S3'te monoton ilişki (geç başlama → düşük kesilme); S1'de null (üç grup HR≈1) — dönem-etkileşimi
- **Zaman seyri:** dönüm noktası yok (6ay stabil; 12ay monoton artış 1998→2018). Bağlamsal kırılma: katı-gıda önerisi 2001'de 4–6ay→6ay revizyonu; ebeveyn izni %100-ücretli 42hf (1998) →44hf (2006) →49hf (2018)
- **Etki büyüklüğü (standardize):** ≥5ay başlama S2/S3'te kesilme riskini ~%56–57 düşürüyor (HR 0.43/0.44); ortalama süre farkı ~+1.4–1.8 ay (≥5ay vs ≤3.5ay)
- **Dropout / kayıp veri:** yanıt %52/%52/%64; yalnızca 6.+12.ay katılımcıları analize alındı; 12.ayda katılmayanlara telefonla ulaşılmış (S2-12ay, S3)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Figür 1a–c Kaplan-Meier kümülatif emzirilme olasılığı eğrileri (S1'de üç grup çakışık, log-rank p=0.954; S2/S3'te ≥5ay eğrisi ayrışık, p<0.001)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** Norveç'te 6.ay herhangi-emzirme 20 yılda plato (%77–80), 12.ay monoton arttı (%41→%51; dönüm noktası yok, kademeli). Münhasırlık sınıfı kaydı: yalnızca any-BF (≥6ay / ≥12ay eşikleri); EBF serisi yok — VA-164 için münhasırlık açığı. Katı-gıdayı ≥5aya erteleme S2/S3'te daha uzun emzirmeyle ilişkili (HR ~0.43), S1'de ilişki yok (dönem-etkileşimi: öneri/izin bağlamı değişti).
- **Ne göstermiyor (sık yapılan aşırı-okuma):** Geç katı-gıdanın emzirmeyi UZATTIĞINI göstermiyor (ters nedensellik açık: emzirmekte zorlanan erken başlıyor olabilir; yazarlar da belirtiyor); EBF trendi hakkında hiçbir şey göstermiyor.
- **Nedensellik etiketi (K6):** KORELE · **Gerekçe:** D9 + gözlemsel Cox; katı-gıda zamanlaması için K7 ayrıştırıcısı yok.
- **Ters nedensellik kontrolü (K7):** uygulanabilir ve GEREKLİYDİ — yapılmadı (yalnızca immortal-time duyarlılığı var); yazarlar sınırlılık olarak kabul ediyor.
- **İnsana çeviri mesafesi:** doğrudan insan popülasyon verisi; mesafe = örneklem seçiciliği (yalnızca İskandinav-doğumlu anneler; katılımcılar genel popülasyondan eğitimli → oranlar yukarı-yanlı olabilir) + EBF yokluğu.

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "12.ay emzirmesi zamanla arttı; ≥5ay katı-gıda daha düşük kesilme riskiyle ilişkili; koruma/destek/teşvik sürdürülmeli"; ebeveyn-izni uzamasının 12.ay artışına katkıda bulunmuş olabileceği.
- **Veriyle uyumlu mu:** kısmen · **Fark nerede:** trend + HR sayıları sağlam ve düzeltilmiş; ancak izin→artış bağı test edilmedi (ekolojik eş-zamanlılık); "sürdürülebilirlik/çevre" çerçevesi veriden türemiyor.

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** EBF hiç ölçülmemiş (münhasırlık sınıfı yok); yalnızca İskandinav-doğumlu anneler (göçmen-kanal dışlanmış → gerçek değişim kaçmış olabilir); katılımcı eğitim-yanlılığı (S3'te %74 yükseköğrenim).
- **İstatistik sorunları:** S1'de null, S2/S3'te güçlü etki — heterojenlik açıklanmadı (etkileşim testi yok); çoklu kovaryatlı Cox'ta çoklu-karşılaştırma düzeltmesi belirtilmemiş.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** Throne Holst Beslenme Araştırma Vakfı ek fonu (tasarım/analizde rol yok beyanı); COI yok.
- **Tekrarlanabilirlik (K10):** bağımsız tekrar = var-yönde (Finlandiya 1995–2019: 6–8ay %40→%76, 9–12ay %25→%62; İsveç 12ay %16→%28 — Discussion ref 33/34) ; etki büyüklüğü tekrarda = aynı yön (12.ay artışı).

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (iddia-defteri satır no — ana oturum atar)
- **Bu çalışmanın zayıflattığı iddia(lar):** —
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Finlandiya 1995–2019 emzirme serisi (ref 33); İsveç 12.ay serisi (ref 34); Lessa vd. İngiltere 1991–2011 katı-gıda×kesilme kohortları (ref 21)
- **Açtığı veri açığı:** Norveç EBF zaman serisi yok; katı-gıda bileşimi (protein yoğunluğu) × emzirme kesilmesi ölçülmedi (formula-protein kompozisyonu VA-164'in açık sorusu olarak kalıyor)
