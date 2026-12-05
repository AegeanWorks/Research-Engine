# VA236 — CBF kaynakça çeşitlendi (3. tur); matris v172

**Tarih:** 2026-11-24
**Kural:** Ledger'a yazmaz; insulin direnci var, global CBF'de etki yok.

## 1. Denetim

Denetim sıfırdan çalıştırıldı; `mek:CBF` 18 kaynaklı en düşük gruptaydı. EPMC tek kayıt HTTPS GET (timeout sonrası) ile doğrulama, üç yeni kaynak:

| PMID | Tür | Bulgular |
|---|---|---|
| **38914735** | İnsan n=75 | Bölgesel CBF/glukoz metabolizması; yaş etkisi, atrofi ve kan basıncı kontrol edilince **95'ten 36 bölgeye** düşüyor |
| **41327603** | **Kadın** PCOS | Serebrovasküler perfüzyon; testosteron ve insulin direnci etkisi |
| **42628375** | İnsan n=355 | HOMA-IR WMH ve bilişle ilişkili **AMA global CBF ile ilişkili değil** (β=-0.019, p=0.74) |

Sonuç: farklı kaynak sayısı **18 → 21**; 6 kenar eklendi.

## 2. Açık null sonuç

42628375 bu seride **null sonucu açıkça kaydettiğimiz** nadir turlardan biri. Insulin direnci (HOMA-IR) beyaz madde hiperintensitesi ve daha düşük bilişle ilişkili; fakat **global serebral kan akışıyla ilişkisi yok** (p=0.74). Bu yüzden `MEASUREMENT_ABSENT` kenarı yazıldı — `EVIDENCE_LINK` değil. Yani "insulin direnci CBF'yi düşürür" cümlesi bu kohorta göre **desteklenmiyor**.

Bu, karşı-yön (KHK/FGF21), çelişki (gliosis) ve ölçüm ihtilafı (fNIRS) kataloglarına **ölçümde etki yok** kategorisini ekliyor.

## 3. Ölçüm bağlamı

38914735, yaşın CBF üzerindeki etkisinin büyük kısmının **kortikal atrofi ve kan basıncı** ile açıklandığını gösteriyor → `PARTIAL_MEASUREMENT`. Yani "yaş CBF'yi düşürür" ifadesi, hangi değişkenlerin kontrol edildiğine bağlı. 41327603 ise yalnızca **kadınlarda** PCOS bağlamında ölçüm → yine `PARTIAL_MEASUREMENT`.

## 4. Dürüst kısıt

- Üçü de insan kohortu; kesitsel, nedensellik sınırı.
- Global CBF ile bölgesel CBF aynı şey değil; null sonuç global ölçüme özel.
- §A.4 korundu; ledger'a yazılmadı.

## 5. Graf ve matris v172

| Ölçü | VA235 | VA236 |
|---|---|---|
| Kenar | 1248 | **1254** (+6) |
| Düğüm | 687 | **690** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 108836.9 > iştah 50085.4 > hipotalamus 41216.9 > leptin 30112.5 > POMC-AgRP 19870.7 > inflamasyon 17482.0.

## 6. AIKit iç-işleyiş bulgusu

70 uygulamanın ardından rule 7'nin belirsizlik kataloğu **ölçümde etki yok** ile genişledi. Graf, bir iddiayı destekleyen (`EVIDENCE_LINK`), sınırlayan (`PARTIAL_MEASUREMENT`) ve **ölçülen ama bulunmayan** (`MEASUREMENT_ABSENT`) kanıtı aynı düğümde ayrı tiplerle tutuyor. Bir kohortun bulamadığı ilişki, kayıt dışı bırakılmıyor.

## 7. VA44 → VA236 zinciri

VA44–VA235 → **VA236: CBF 18→21 kaynağa çıkarıldı (yaş/ölçüm bağlamı, PCOS kadınlar, insulin direnci-global CBF null sonucu); 1254 kenar/690 düğüm; matris v172**.

## 8. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va236_cbf_kaynak3.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
