# Tur 509 — LEPTOB yazar-ekseni ve kayıt-izi avı: iz yok, ama yeni bir insan BOS/serum oranı emsali (İddia 1983–1985)

`#LEPTOB` `#NCT03974139` `#yazar-ekseni` `#kayıt-izi` `#VA-44`

**Tarih:** 2026-11-21
**K13 Ön-Kayıt:** [`scratch/k13-t509.md`](../scratch/k13-t509.md) — arama ÖNCESİ kaydedildi.
**Kapsam:** T499 (yayın 0 hit) ve T506 (CT.gov alan okuması) sonrası LEPTOB'a **yeni açılar**: PI adıyla yazar-ekseni, `NCT03974139` tam-metin izi, alternatif kayıt sistemleri.

> §A.4: kaynak denetimidir; ajan/doz/protokol önerisi YOK — ilaç adları yalnızca kaynak künyesinde geçer.

## ÖZET KARTI

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 1983–1985 (3) | 0 | 0 — LEPTOB açık kalır | 0 (Ö1/Ö2/Ö3 tuttu); 1 yeni emsal eklendi |

## §1 — K13 sonucu

| Ön-Kayıt | Beklenen | Gerçekleşen | Sonuç |
|---|---|---|---|
| **Ö1** | PI yazar-ekseni boş | **Doğru:** CT.gov'dan PI **Vincent Florent** (CH Arras/INSERM), study director **Vincent Prévot** (INSERM) çıkarıldı; `AUTH:"Florent V" AND (metformin OR leptin)` → **0 hit**, `AUTH:"Prevot V" AND metformin AND leptin` → **0 hit** | ✅ **Tuttu** |
| **Ö2** | NCT stringi tam metinde yok | **Doğru:** `NCT03974139` → **0 hit**; `FULL_TEXT:"NCT03974139"` → **0 hit**; protokolün ayırt edici cümlesi (`"ratio of leptin" AND CSF AND metformin`) 9 hit ama tamamı genel leptin derlemesi/kardiyovasküler istatistik — **LEPTOB'a ait değil** | ✅ **Tuttu** |
| **Ö3** | Başka kayıt sisteminde karşılık yok | **Doğru:** web aramasında yalnızca CT.gov **aynaları** (centerwatch, clinicaltrial.be, Purdue CDEK) çıktı — bunlar bağımsız kayıt **değil**; ISRCTN API endpoint'i **404** (kanal hatası → «yok» hükmü verilmedi, K12g) | ✅ **Tuttu** |

## §2 — Yeni birincil kaynak: Rodrigues 2002 (PMID 11932292)

**The cerebrospinal fluid/serum leptin ratio during pharmacological therapy for obesity** (*J Clin Endocrinol Metab* 2002;87(4), DOI 10.1210/jcem.87.4.8420). 31 obez kadın (BMI 38.2 ± 5.2), randomize 3 kol: fenproporex 25 mg/gün (n=10), sibutramine 10 mg/gün (n=10), orlistat 120 mg tid (n=11); 1200 kcal diyet eşliğinde 2 ay. **DXA ile yağ kütlesi + serum ve BOS leptini başlangıç ve 2. ayda ölçüldü.** Tüm gruplar ~%7 kilo kaybetti; serum leptini anlamlı düştü.

⚠ **Bu, T491'in «insan BOS:serum oranı ölçülebilir» hükmünü 2026 kohortlarının ötesine, 2002'ye taşıyan ilk randomize emsaldir** — daha önce ledger'da hiç geçmiyordu (0 atıf). ⚠ **Metformin veya fibrat kolu yok** → LEPTOB ve VA-44'ün ilaç-kolu boşluğu korunur.

## §3 — Kritik karıştırıcı çıkarımı (LEPTOB için)

Rodrigues 2002'de oran değişimi **eşzamanlı kilo kaybı** ile birlikte oldu; 2026 bariatrik çalışması (PMID 41507035, T491'de kayıtlı) ise BOS:plazma oranının obezite durumuna bağlı olarak **kilo kaybıyla düzeldiğini** ve bozukluğun içsel taşıma kusuru olmadığını sonuçlandırdı. → **LEPTOB'ta metforminin oran üzerindeki herhangi bir etkisi, kilo değişimiyle aracılanmış olabilir**; bu, çalışmanın yorumunda ayrıştırılması gereken gerçek bir karıştırıcıdır. Kayıt olarak eklendi; bir sonuç hükmü değil.

## §4 — Hüküm

- **LEPTOB açık kalır:** ne PI'a ait bir yayın, ne kayıt numarasının tam-metin izi, ne bağımsız bir kayıt sistemi karşılığı bulundu; CT.gov hâlâ `UNKNOWN` / `hasResults:false` (T506).
- **VA-44'ün yöntememis kolu korunur**, fakat BOS:serum leptini oranının insanda ölçülebilirliği artık **2002 randomize çalışma + 2026 kohortlar** ile üç bağımsız örneğe dayanıyor.
- Diğer borçlar (740, T495, SINTER, VA-159) değişmedi.

## §5 — Kalibrasyon

Ö1/Ö2/Ö3 doğru. Bir yan tuzağa düşüldü: web aramasında çıkan PMID 41507035 ve 42875018 «yeni bulgu» sanıldı, fakat ledger kontrolü **T491'de zaten kayıtlı** olduklarını gösterdi → yalnızca gerçekten yeni olan PMID 11932292 yazıldı. Ders: keşfedilen her kayıt, literatürde yeni sanılmadan önce **ledger'a karşı kontrol** edilmeli (T506'daki künye ve T508'deki platform derslerinin devamı).
