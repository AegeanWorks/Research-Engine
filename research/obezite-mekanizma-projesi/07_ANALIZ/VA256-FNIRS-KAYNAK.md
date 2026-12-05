# VA256 — fNIRS kaynakça çeşitlendi (5. tur); matris v192

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; tam örneklem null sonucu, bölge özgüllüğü ve yöntem kompartman sınırı ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA255-kanonik-v180.csv dosyasından sıfırdan hesaplandı. 20 kaynaklı kalan **son mek düğümü fNIRS** (27 kenar) idi; hedef bu düğüm seçildi (son doğrudan hedef VA234). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va256.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **41407205** (2026, Appetite) | İnsan kadın n=46 | Yeme sırasında mPFC fNIRS; grup×video etkileşimi gram yemeyi öngördü. Bilişsel kısıtlı grupta yem reklamıyla yeme **artmadı** ama mPFC HbO alımıyla pozitif ilişkili. |
| **35209961** (2023, Psychol Med) | İnsan BN n=23 + kontrol n=23 | Yeme-responsu go/no-go'da ağır LOC altgruplarında vmPFC/sağ vlPFC aktivasyonu azaldı; **tüm örneklemde BN–HC aktivasyon farkı yok**. |
| **43020207** (2026, Psychol Sport Exerc) | İnsan obez öğrenci n=18 | Sağ OFC aktivasyonu başlangıçta düşük, egzersiz sonrası yüksek; sol OFC, dlPFC ve pasif izleme karşılaştırmaları anlamsız; tek kollu, minimum tespit edilebilir etki d~0.71. |

Sonuç: farklı kaynak **20 → 23**; 8 kenar eklendi.

## 3. K5 — aleyhte arama

Dört ayrı sorgu: `no group differences+food`, `food intake+did not increase`, `obesity+non-significant`, `fNIRS+hypothalamus`.
- `food intake+did not increase` **41407205'i** getirdi: mPFC aktivitesi arttığı halde yeme artmadı → aynı kaynakta `EVIDENCE_LINK` + `PARTIAL_MEASUREMENT`.
- `no group differences` araması boş döndü ama **35209961** abstract'inde tam örneklemde grup farkı olmadığını açıkça yazıyor → `MEASUREMENT_ABSENT`.
- `fNIRS+hypothalamus` **0 hit**: yöntem korteksi görür, hipotalamusu görmez. Bu, merkezi hipotalamus iddiasına aktarımın neden yapılamayacağının doğrudan arama kanıtı (K12e).
- 36995567, 37512521, 33375315 ve 42545988 zaten grafikteydi; tekrar sayılmadı.

## 4. Kopru ve sınırlar

- **İştah köprüleri:** 41407205 gerçek gram yeme ölçtü; 35209961 yeme-responsu inhibisyonu ölçtü → ikisi de `mek:istah_davranis` düğümüne yazdı.
- **Tam örneklem null:** 35209961 altgruplarda etki bulurken tüm örneklemde bulmadı. 'BN'de PFC azalır' cümlesi altgrup tanımına bağlı (`MEASUREMENT_ABSENT`).
- **Bölge özgüllüğü:** 43020207 yalnızca sağ OFC'de etki buldu; dlPFC null sonucu küçük örneklemde kesin değil → `PARTIAL_MEASUREMENT`.
- **Beşli açık:** üçü de insan ama hiçbiri fruktoz maruziyeti veya hipotalamus ölçmedi.

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC'de doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (35209961 tam örneklem null; 41407205 aktivasyon var/yeme yok) |
| Ö3 — beşli açık | **Tuttu** |
| Ö4 — kortikal kompartman | **Tuttu** (mPFC, vmPFC/vlPFC, OFC; hipotalamus 0 hit) |
| En çok yanlış çıkması beklediğim Ö1 | Tuttu |
| Taban-oran (%30) | 8 adayın 8'i EPMC'de doğrulandı; 4'ü zaten grafikte |

## 6. Dürüst kısıt

Hepsi insan ama kortikal yüzey ölçümleri; egzersiz tek kollu tasarım nedensellik taşımaz. §A.4 korundu; egzersiz/neurofeedback kaynaklarda uygulandı, öneri değil. Ledger'a yazılmadı.

## 7. Graf ve matris v192

| Ölçü | VA255 | VA256 |
|---|---|---|
| Kenar | 1388 | **1396** (+8) |
| Düğüm | 747 | **750** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 123072.7 > iştah 60989.3 > hipotalamus 50860.9 > leptin 34370.8 > POMC-AgRP 21812.8 > inflamasyon 20279.4.

## 8. AIKit iç-işleyiş bulgusu

90 uygulamanın ardından 20 kaynaklı mek grubu tamamlandı. Rule 7 bu turda yöntemin kompartman sınırını doğrudan kaydetti: fNIRS+hypothalamus araması 0 hit veriyor, dolayısıyla bu düğümden merkezi hipotalamus iddiasına geçiş yapılamaz. Aynı kaynakta altgrup etkisi ile tam örneklem null'u yan yana duruyor.

## 9. VA44 → VA256 zinciri

VA44–VA255 → **VA256: fNIRS 20→23 kaynağa çıkarıldı (mPFC-yeme bağlantısı ama yeme artışı yok, BN altgrup etkisi/tam örneklem null, sağ OFC özgüllüğü); 1396 kenar/750 düğüm; matris v192**. 20 kaynaklı mek düğümü kalmadı.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va256_fnirs_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
