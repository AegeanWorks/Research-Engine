# ÇALIŞMA KAYDI ŞABLONU

> Kopya → `02_LITERATUR/kayitlar/yil-ilkyazar-anahtarkelime.md` olarak kaydet.
> **Kural K1:** Aşağıdaki "VERİ" bölümü sayılarla doldurulmadan kayıt tamamlanmış sayılmaz.
> Yazarın cümleleri yalnızca "YAZAR İDDİASI" bölümüne girer.

---

## KÜNYE
- **Başlık:** Association between shift work and obesity among female nurses: Korean Nurses' Survey
- **Yazarlar / yıl / dergi:** Kim MJ, Son KH, Park HY, Choi DJ, Yoon CH, Lee HY, Cho EY, Cho MC / 2013 / BMC Public Health
- **DOI / PMID:** 10.1186/1471-2458-13-1204 / 24354395 (Europe PMC doğrulandı; PMCID: PMC3878177)
- **Tam metne erişildi mi:** evet (Europe PMC fullTextXML + PMC HTML, 2026-11-04; CC BY)
- **Supplement okundu mu:** evet — Additional file 1 (güncel-vardiya OR'ları), Additional file 2 (vardiya-süresi OR'ları); ana metin Tablo 1–3 okundu
- **Kayıt tarihi / kaydeden:** 2026-11-04 / literatür alt-ajanı (VA-169 k5a turu; atama sorgusu Europe PMC REST, hitCount=382, tam-metin taramasıyla seçildi)

## SINIFLANDIRMA
- **D kodu:** (öneri) D4 — kesitsel anket (web-tabanlı öz-bildirim), sonuç HESAPLANMIŞ (öz-bildirim boy/kilo → BMI) → z-cap yok. Nihai kod ana oturum kararı.
- **E kodu:** (öneri) E4 — deneysel doz yok; gerçek-dünya güncel vardiya (evet/hayır) + vardiyada-geçen-süre tersilleri (0.08–3.00 / 3.08–6.75 / 6.83–38.00 yıl), insanda gözlenen aralık içinde · **Gerekçe:** kullanılan doz = ___ ; insanda ölçülen aralık = ___ ; oran = ___ kat (deneysel doz çalışması değil; doldurulamaz)
- **İlgili katman(lar):** (L1–L10 — §4) (ana oturum atar)
- **İlgili hipotez kartı/kartları:** (H##) (ana oturum atar)
- **Rakip model bağlantısı:** M-CIRC (vardiya → BMI yolu; güncel-maruziyet NULL + obezite-doz NULL yönüyle sınar)

## TASARIM
- **Model sistemi:** insan popülasyonu; Kore Hemşireler Anketi kadın hemşireleri; yaş ortalama 33.2 ± 8.6 (katılımcıların ~%78'i <40 yaş)
- **n:** toplam 9989 ; grup başına: güncel vardiya 5287 + vardiyasız 4702 ; süre-analizi n=5149 (tersil başına: T1 1732 + T2 1731 + T3 1686; 138 eksik-süre dışlandı) ; **biyolojik replikat** yok / teknik replikat yok (tek anket noktası)
- **Süre:** kesitsel (Ekim–Aralık 2011 web anketi)
- **Maruziyet / müdahale:** vardiya sınıfı = güncel-vardiya öz-bildirimi ("şu an vardiyalı çalışıyor musunuz?" evet/hayır; gece-içeren rotasyon dahil, gece-sıklığı ayrıştırılmamış) + doz katmanı = vardiyada-geçen-süre tersilleri. Not: vardiyasız grubun GEÇMİŞ vardiya öyküsü toplanmamış.
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** güncel-vardiyasız hemşireler (n=4702); süre-analizinde referans = en-kısa-süre tersili (T1)
- **Randomizasyon:** yok (gözlemsel) · **Körleme:** katılımcı yok / uygulayıcı yok / analiz yok
- **Birincil sonlanım (önceden belirlenmiş):** fazla-kilo/obezite (BMI ≥23, Kore eşiği) + obezite (BMI ≥25, Kore eşiği)
- **Ölçüm yöntemi:** ÖZ-BİLDİRİM — web anketinde boy/kilo → BMI hesaplanmış (ölçüm ekipmanı/prosedürü yok)
- **Kayıt (registry) no ve protokol uyumu:** (K9 — sonlanım kayması var mı?) ön-kayıt yok; IRB Seoul National University Bundang Hospital; bilgilendirilmiş onam alınmış

### Tasarım kontrol listesi
Hayvan çalışması ise (§3.3): (uygulanamaz — insan anketi)

Hücre çalışması ise (§3.4): (uygulanamaz — insan anketi)

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| BMI ortalaması | vardiyasız 21.4 ± 2.6 | vardiyalı 20.5 ± 2.5 | −0.9 kg/m² | — | p<0.001 (ham) | Tab 1 |
| Fazla-kilo/obezite prevalansı (BMI≥23) | vardiyasız 1124/4702 (%23.9) | vardiyalı 731/5287 (%13.8) | −10.1 puan | — | p<0.001 (ham, TERS yön) | Tab 2 |
| Güncel-vardiya OR, fazla-kilo/obezite (ham) | 1 [ref] | OR 0.51 (0.46–0.57) | — | — | p<0.05 | metin + Add file 1 |
| Güncel-vardiya OR, obezite BMI≥25 (ham) | 1 [ref] | OR 0.62 (0.53–0.72) | — | — | p<0.05 | metin + Add file 1 |
| Güncel-vardiya OR, ayarlı modeller | 1 [ref] | tüm ayarlı modellerde ns | — | — | ns (tüm GA'lar 1.0'ı kapsar) | metin + Add file 1 |
| Süre-tersili prevalans (BMI≥23): T1→T3 | T1 139/1732 (%8.0) | T2 185/1731 (%10.7); T3 386/1686 (%22.9) | +14.9 puan (T3−T1) | — | trend p<0.001 | Tab 2 |
| Süre T3 vs T1, fazla-kilo/obezite: ham → Model 1 → Model 2 → Model 3 | 1 [ref] | ham 3.40 (2.77–4.19); M1 1.67 (1.28–2.19); M2 1.79 (1.37–2.35); M3 1.63 (1.22–2.17) | — | — | p<0.001 / <0.001 / <0.001 / 0.001 | Tab 3 |
| Süre T3 vs T1, OBEZİTE BMI≥25: ham → M1(yaş) → M2 → M3(tam-ayarlı) | 1 [ref] | ham 3.30 (2.41–4.53); M1 1.48 (1.00–2.18); M2 1.56 (1.05–2.31); M3 1.37 (0.91–2.09) | — | — | p<0.001 / 0.050 / 0.028 / 0.135 (M3 ns) | Tab 3 |
| Süre T2 vs T1, obezite: ham → M1 → M2 → M3 | 1 [ref] | ham 1.59 (1.12–2.25); M1 1.23 (0.86–1.76); M2 1.26 (0.88–1.81); M3 1.21 (0.84–1.74) | — | — | p=0.010 / 0.256 / 0.206 / 0.315 (ayarlıların üçü de ns) | Tab 3 |

- **Dağılım ölçüsü:** ortalama ± SD; prevalans %; OR (%95 GA) lojistik regresyon; Model 1=yaş; Model 2=M1+sigara+içki+kahvaltı-atlama+egzersiz; Model 3=M2+medeni-durum+gelir+eğitim+uyku-sorunu+öz-algılanan-sağlık
- **Baz değer (baseline) ve mutlak ölçek:** (K8) genel BMI 20.9 ± 2.5; fazla-kilo/obezite %18.6, obezite %7.4 — düşük-baz bağlamında ham TERS fark (vardiyalılar daha zayıf: 20.5 vs 21.4)
- **Doz–yanıt (K4):** 3 düzey (süre tersilleri) ; fazla-kilo/obezitede monotonik ARTAN (ham 1.0→1.37→3.40, ayarlı M3 1.0→1.11→1.63) AMA katı-obezite (≥25) eşiğinde tam-ayarlı modelde DOZ-YOK (M3: T2 1.21 ns + T3 1.37 ns) ; eşik-seçimine duyarlı eğri
- **Zaman seyri:** kesitsel — süre retrospektif öz-bildirim, insidans seyri yok
- **Etki büyüklüğü (standardize):** güncel-vardiya ham OR'ları 0.5–0.6 (ters); süre-obezite ham OR 3.3 → tam-ayarlı 1.37 ns (sönümlenme ~%80)
- **Dropout / kayıp veri:** kayıt-dışı: 20 yaş-altı 6 + hemşire-dışı 1 + eksik-çalışma-yılı/BMI 4 + eksik-süre 138 (ana süre-analizi dışı); anket yanıt-oranı raporlanmamış (10.000 kayıtlı site-kullanıcısı); ITT uygulanamaz
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** figür yok; güncel-vardiya ayarlı OR'larının sayısal değerleri yalnızca Additional file 1'de (metinde "no association in any adjusted model" olarak özetlenmiş)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** iki ayrı NULL: (i) güncel-vardiya ↔ BMI bağı ayarlamayla TAMAMEN sönüyor (ham ters OR 0.51/0.62 → ayarlı ns); (ii) katı-obezite (≥25) için süre-dozu tam-ayarlı modelde YOK (T3 M3 1.37 [0.91–2.09] p=0.135; T2 tüm ayarlı modellerde ns). Fazla-kilo/obezite-birleşik (≥23) eşiğinde süre-etkisi kalıyor (M3 1.63) — sonuç eşik-seçimine kırılgan.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** "süre uzadıkça obezite artar" genellemesi YOK — ham prevalans-trendi (p<0.001) yaş-karıştırmalı (T3 ortalama yaşı T1'den ~10 yıl büyük: 34.7 vs 24.9); M1'de (yalnızca yaş-ayarlı) obezite OR'ı zaten sınırda/ns (T3 1.48, p=0.050; T2 1.23, p=0.256).
- **Nedensellik etiketi (K6):** KORELE (NULL yönü) · **Gerekçe:** kesitsel öz-bildirim; güncel-maruziyet ayarlı NULL + doz-obezite tam-ayarlı NULL; artık-karıştırma (evlilik/gelir/eğitim/uyku anlamlı kovaryatlar) dışlanamaz
- **Ters nedensellik kontrolü (K7):** zayıf; vardiyasız grubun geçmiş-vardiya öyküsü YOK (yazar-beyanlı kısıt) — çıkış-yönü/tenure-seçimi modellenememiş; entry-BMI farkı mevcut (vardiyalılar daha zayıf başlıyor görünüyor ama longitudinal değil)
- **İnsana çeviri mesafesi:** doğrudan insan verisi ama ÖZ-BİLDİRİM BMI + tek meslek (hemşire) + tamamı kadın + Kore eşikleri (≥23/≥25) — Batı ≥30 eşiğine çevrilemez

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "duration of shift work was positively associated with prevalence of overweight/obesity; no association between current shift work and BMI; özel dikkat uzun-süreli vardiyalı kadın hemşirelere"
- **Veriyle uyumlu mu:** kısmen · **Fark nerede:** özet "pozitif süre-ilişkisi"ni öne çıkarırken (i) güncel-vardiya NULL'ı, (ii) katı-obezite tam-ayarlı NULL'ı (M3 p=0.135), (iii) yalnızca-yaş-ayarlı modelde bile sönme arka-planda kalıyor

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** öz-bildirim boy/kilo (ölçüm yanlılığı); diyet-kalitesi/porsiyon/enerji-alımı ölçülmemiş; vardiya-tipi/gece-sıklığı ayrıştırılmamış (ikili evet/hayır); vardiyasızların geçmiş-vardiya öyküsü yok (yazar-beyanlı); tek ülke/tek meslek/tamamı kadın
- **Seçim analizleri (kayıt zorunluluğu):** (i) entry-BMI: RAPORLANMIŞ (vardiyalı 20.5 < vardiyasız 21.4) ama insidans-kısıtlaması yok (kesitsel); (ii) exit-direction: YOK; (iii) tenure: SÜRE-tersili olarak KULLANILMIŞ ama yaşla güçlü eşdoğrusal (T1 24.9 → T3 34.7 yaş); (iv) yazarlar sağlıklı-çalışan etkisini AÇIKÇA tartışıyor (hemşire obezitesi genel popülasyondan düşük: %18.6 vs %25.7 KNHANES)
- **İstatistik sorunları:** tersil-içi evlilik/eğitim/gelir dengesizliği büyük (%93 bekâr T1 vs %61 evli T3); M3'te çok sayıda kovaryat + düşük-obezite-olayı (%7.4) — aşırı-uyum riski; Additional file 3–4'teki kovaryat-OR'lar ana metinde sayısal değil
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** fon beyanı raporda yok ("Not applicable" benzeri beyan yok); çıkar çatışması beyanı ana metinde görülmedi
- **Tekrarlanabilirlik (K10):** bağımsız tekrar var ___ ; etki büyüklüğü tekrarda ___ (ana oturum doldurur)

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (iddia-defteri satır no) (ana oturum işler)
- **Bu çalışmanın zayıflattığı iddia(lar):** (ana oturum işler — örn. "güncel vardiya BMI'yı yükseltir" + "vardiya-süresi katı-obeziteyi monoton artırır" iddiaları)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Marqueze 2012 (hemşire kilo-alımı, gece/akşam 4.3 kg vs gündüz 0.9 kg — yazarların andığı pozitif-kontrol) + Avustralya hemşire kesitseli (OR 1.15) — ikisi de tam-metin erişimi ana oturumda doğrulanacak
- **Açtığı veri açığı:** (`veri-aciklari.md` satırı) (ana oturum işler)
