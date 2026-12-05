# VA258 — ChREBP kaynakça çeşitlendi (6. tur); matris v194

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; beklenmeyen koruyucu yön ve insan genetik-imza katmanı ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA257-kanonik-v182.csv dosyasından sıfırdan hesaplandı. 21 kaynaklı mek grubunda **ChREBP** (28 kenar) vardı; hedef ChREBP seçildi (son doğrudan hedef VA239). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va258.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **39518998** (2024, IJMS) | Fare ChREBP KO | Beklenmeyen **tümör-supresif** rol: KO diyabetik farelerde berrak hücreli tübüller daha sık, tümörler daha erken; diyabetik olmayan KO farelerde spontan renal neoplazm; insan ccRCC'de ChREBP azalmış. |
| **38101397** (2024, Cell Metab) | İnsan GWAS + fare | GCKR/reduksiyon stresi ChREBP'yi aktive ediyor; hepatik yağ, dolaşımdaki FGF21 ve açilgliserol özelliklerini üretiyor; imza insanda yağlı karaciğerde yüksek, bariatrik cerrahi sonrası düşük. |
| **29107286** (2017, Mol Metab) | Fare, karaciğere özgü KO | Hiperinsülinemik-öglisemik klampda glukoz infüzyon oranı chow'da %25, HFD'de %33 düştü; hepatik ChREBP insülin duyarlılığı için **koruyucu**. |

Sonuç: farklı kaynak **21 → 24**; 7 kenar eklendi.

## 3. K5 — aleyhte arama

Dört ayrı sorgu: `tumor suppressive`, `protective+insulin sensitivity`, `knockout+impaired`, `ChREBP+hypothalamus`.
- `tumor suppressive` havuzunda **39518998** çıktı: ChREBP'nin yokluğu tümörü artırıyor → `PARTIAL_MEASUREMENT`.
- `protective+insulin sensitivity` havuzunda **29107286** çıktı: aynı 'ChREBP kötüdür' varsayımını kıran ikinci kayıt.
- `ChREBP+hypothalamus` yalnızca 30225518 (göküşağı balığı) sonucunu verdi ve zaten grafikte; insan hipotalamus boşluğu korundu.

## 4. Kopru ve sınırlar

- **Koruyucu yön:** 39518998 ve 29107286 ChREBP'nin bazı bağlamlarda tümör/insülin üzerine koruyucu olduğunu gösterdi → ikisi de `ANIMAL_MECHANISM` + `PARTIAL_MEASUREMENT`. 'ChREBP lipogenezi artırır, kötüdür' tek anlatısı kırıldı.
- **İnsan genetik-imza:** 38101397 GCKR varyantlarının etkisini redüksiyon stresi→ChREBP üzerinden açıkladı; dolaşımdaki FGF21 ölçtüğü için `mek:FGF21` köprüsü yazıldı. Bariatrik cerrahi sonrası imzanın düşmesi korelasyonel.
- **Beşli açık:** insan genetik kanıtı karaciğer; hipotalamus, fruktoz maruziyeti ve iştah/leptin bir arada yok.

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC'de doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (39518998 tümör-supresif; 29107286 insülin-koruyucu) |
| Ö3 — beşli açık | **Tuttu** |
| Ö4 — karaciğer/böbrek kompartmanı | **Tuttu** (merkeze aktarım yapılmadı) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu |
| Taban-oran (%30) | 5 adayın 5'i EPMC'de doğrulandı; 2'si zaten grafikte |

## 6. Dürüst kısıt

Hayvan KO modelleri ve insan karaciğer imzası; hipotalamus ölçülmedi. §A.4 korundu; bariatrik cerrahi kaynakta uygulandı, öneri değil. Ledger'a yazılmadı.

## 7. Graf ve matris v194

| Ölçü | VA257 | VA258 |
|---|---|---|
| Kenar | 1402 | **1409** (+7) |
| Düğüm | 753 | **756** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 125065.6 > iştah 61580.4 > hipotalamus 51951.2 > leptin 34578.3 > POMC-AgRP 21976.9 > inflamasyon 20469.4.

## 8. AIKit iç-işleyiş bulgusu

91 uygulamanın ardından rule 7, ChREBP'nin 'zararlı transkripsiyon faktörü' indirgemesini iki yönden kırıyor: KO tümörü ve insülin direncini artırabiliyor. Aynı düğüm artık destekleyen ve koruyucu kanıtı ayrı tiplerle taşıyor.

## 9. VA44 → VA258 zinciri

VA44–VA257 → **VA258: ChREBP 21→24 kaynağa çıkarıldı (böbrekte tümör-supresif rol, GCKR-reduksiyon stresi/FGF21, karaciğerde insülin-koruyucu rol); 1409 kenar/756 düğüm; matris v194**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va258_chrebp_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
