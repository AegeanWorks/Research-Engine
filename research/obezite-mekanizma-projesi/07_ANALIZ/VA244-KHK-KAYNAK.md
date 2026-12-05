# VA244 — KHK kaynakça çeşitlendi (4. tur); matris v180

**Tarih:** 2026-11-28
**Kural:** Ledger'a yazmaz; insan inhibitör denemesi, hipotezi yanlisanan insan doku bulgusu ve bağırsak-ağırlıklı nedensellik ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA243-kanonik-v168.csv dosyasından sıfırdan hesaplandı. 19 kaynaklı kalan mek grubunda **KHK** (25 kenar) vardı; hedef KHK seçildi (son doğrudan hedef VA225). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va244.md.

## 2. Doğrulanan kaynaklar

EPMC core HTTPS GET (EXT_ID tek kayıt doğrulaması), abstract üzerinden:

| PMID | Tür | Bulgular |
|---|---|---|
| **42844400** (2026, Nat Metab) | İnsan n=15 MASLD, 6 hafta crossover RCT | KHK inhibitörü PF-06835919 hepatik insülin duyarlılığını iyileştirdi, intrahepatik lipidi azalttı; **vücut ağırlığı değişmedi**. |
| **43094694** (2026, Front Nephrol) | İnsan 24 böbrek biyopsisi + kemirgen | Hipotez KHK-C'nin CKD'de arttığını öngördü; **protein ve mRNA anlamlı biçimde azaldı**, KHK kreatinin klirensiyle pozitif ilişkili. |
| **42336330** (2026, J Nutr Biochem) | Fare, bağırsağa özgü Khk delesyonu | %20 fruktozla karaciğer steatozu hasarı azaldı, glukoz/insülin direnci iyileşti, ürik asit üretimi azaldı; etki bağırsak-karaciğer-böbrek ekseninde. |

Sonuç: farklı kaynak **19 → 22**; 6 kenar eklendi.

## 3. K5 — ayrı aleyhte arama

Dört ayrı sorgu: `not affect+fructose`, `downregulated+kidney`, `inhibition+did not`, `no effect+body weight`.
- `no effect+body weight` sorgusu **42844400'u** getirdi: karaciğer faydası var ama kilo yok. Aynı kaynakta `EVIDENCE_LINK` ve `PARTIAL_MEASUREMENT` ayrıldı.
- `downregulated+kidney` sorgusu **43094694'ü** getirdi; 32733884 (peroksizom/HIF-2α KHK negatif regülatörü) aynı yöndeki mekanistik komşu, seçilmedi.
- 40358849 (first-in-human KHK inhibitörü) ve 42178306 (F1P→MPI, HCC) grafikteydi; tekrar sayılmadı.

## 4. Belirsizlik kataloğu

- **İnsan müdahale kanıtı:** 42844400 KHK inhibitörünün karaciğer sonlanımlarını iyileştirdiğini gösteriyor ama bu bir ilaç denemesi; proje ajan/doz önermez (§A.4). Sonlanım karaciğer; merkezi iştah devresi ölçülmedi.
- **Hipotezin yanlışlanması:** 43094694 'KHK CKD'de artar' beklentisini ölçümle çürüttü. `PARTIAL_MEASUREMENT` ile kaydedildi; 'KHK her zaman zararlı/artan' cümlesi bu kohort için geçerli değil. Kronik adaptasyon olasılığı yorum olarak duruyor, kanıt değil.
- **Köprü:** 42336330 ürik asit üretimini ölçtü → `mek:ürik_asit` düğümüne `EVIDENCE_LINK`. Bağırsak/karaciğer/böbrek kompartmanı korundu; hipotalamusa aktarım yapılmadı (K12e).
- **Beşli açık:** insan + hipotalamus + KHK + fruktoz + iştah/leptin hiçbir kayıtta bir arada değil.

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC'de doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (43094694 beklenenin tersi; 42844400 kilo değişmedi) |
| Ö3 — beşli açık | **Tuttu** |
| Ö4 — periferik adaylar | **Tuttu** (karaciğer, böbrek, bağırsak) |
| En çok yanlış çıkması beklenen Ö2 | Tuttu; karşı-yön bulundu |
| Taban-oran (%30) | 6 adayın 6'sı EPMC'de doğrulandı; 2'si zaten grafikte → üyelik kontrolü yine kritikti |

## 6. Dürüst kısıt

İnsan denemesi n=15 ve karaciğer sonlanımlı; doku çalışması insan biyopsisi ama böbrek. §A.4 korundu; PF-06835919 uygulaması kaynakta yapılmış deneysel müdahaledir, protokol önerisi değil. Ledger'a yazılmadı.

## 7. Graf ve matris v180

| Ölçü | VA243 | VA244 |
|---|---|---|
| Kenar | 1301 | **1307** (+6) |
| Düğüm | 711 | **714** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 115939.4 > iştah 53258.5 > hipotalamus 43726.7 > leptin 31842.0 > POMC-AgRP 20732.5 > inflamasyon 19320.6.

## 8. AIKit iç-işleyiş bulgusu

78 uygulamanın ardından rule 7, bir hipotezin **doğrudan yanlışlanmasını** da aynı düğümde tutuyor: KHK'nin CKD'de arttığını varsayan çalışma azalma buldu ve bu sonuç silinmedi. Graf, 'destekleyen' kadar 'beklentiyi bozan' kanıtı da taşımak zorunda.

## 9. VA44 → VA244 zinciri

VA44–VA243 → **VA244: KHK 19→22 kaynağa çıkarıldı (insan inhibitör RCT, CKD'de beklenenin tersine KHK azalması, bağırsak-spesifik delesyonda ürik asit köprüsü); 1307 kenar/714 düğüm; matris v180**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va244_khk_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
