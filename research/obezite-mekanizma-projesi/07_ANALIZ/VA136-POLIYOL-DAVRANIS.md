# VA136 — Poliyol → KHK → davranış köprüsü (nedensel, fare); matris v72

**Tarih:** 2026-11-23
**Kural:** Ledger'a yazmaz; fare nedenselliği insan davranışına aktarılmaz.

## 1. Ana bulgu: nedensel zincir

**PMID 41214144** (2025): etanol **aldose reduktaz / poliyol yolunu** aktive ederek endojen fruktoz üretiyor; bu fruktoz **KHK-A/C** ile metabolize ediliyor. Global, koşullu ve doku-özgü KHK-A/C knock-out fareler **etanol tercihi ve pekiştirmesinde azalma** gösteriyor (two-bottle choice, conditioned place preference).

Bu, haritadaki `mek:poliyol_yolu → mek:endojen_fruktoz_yolu → mek:KHK → mek:istah_davranis` zincirini **nedensel** olarak destekleyen ilk kayıt. Daha önce bu kenarlar derleme ve gözlemsel çalışmalara dayanıyordu.

⚠ Tamamı **fare**; `ANIMAL_MECHANISM`. İnsan alkol tercihi veya yem davranışına aktarım yok (K12e).

## 2. Diğer kayıtlar

- **PMID 41863390** — beyin tümörlerinde **deuterium metabolic imaging (DMI)** ile glukoz metabolizmasını görüntüleme; `mek:PET_beyin_metabolizma`'ya bağlandı. VA126'daki MRS kaynak-atıf uyarısıyla birlikte okunmalı: yöntem sinyalin kaynağını belirlemeli.
- **PMID 40549205 / 39062559** — fruktoz derlemeleri; hiperürikemi, iltihap, **nöroinflamasyon**, NAFLD ve bağışıklık hücresi işe alımı → `mek:inflamasyon`'a bağlandı.
- **PMID 42694455** — maternal sirkadiyen bozulma derlemesi doğrulandı ama haritada karşılığı olan düğüm yok; **zorla bağlanmadı**, `connected=0` kaydedildi (VA117/VA124'teki aynı kural).

## 3. Graf ve matris v72

| Ölçü | VA135 | VA136 |
|---|---|---|
| Kenar | 662 | **673** (+11) |
| Düğüm | 347 | **351** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 30178.8 > hipotalamus 12547.4 > leptin 12285.6 > POMC-AgRP 9364.6 > **iştah 7841.3** > iddia2263 6181.1. İştah düğümü, yeni davranış köprüleriyle belirgin yükseldi.

## 4. Dürüst kısıt

- 4/5 kayıt bağlandı; biri doğrulanıp bağlanmadı.
- 41214144 fare; alkol ikame ölçütü, fruktoz/iştah çalışması değil — Köprü davranış *kategorisi* üzerinden kuruldu.
- §A.4 korundu; ledger'a yazılmadı.

## 5. AIKit iç-işleyiş bulgusu

VA114'te poliyol düğümünü eklerken dayanak derlemeydi; VA136'da aynı yolun **nedensel** bir kanıtı (KHK knock-out) bulundu. Düğüm aynı, kenarın gücü farklı — ama grafikte ikisi de `ANIMAL_MECHANISM`/`EVIDENCE_LINK` gibi kaba tiplerle gösteriliyor ve güç farkı `origin` alanında. Bu, VA135'teki "kanıt gücü kenar tipine sığmıyor" bulgusunun ikinci örneği.

## 6. VA44 → VA136 zinciri

VA44–VA135 → **VA136: poliyol→endojen fruktoz→KHK→davranış nedensel köprüsü eklendi; 673 kenar/351 düğüm; matris v72**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va136_poliyol_davranis.py
```

Ledger'a yazmaz; 5 çıktıyı deterministik olarak yeniden üretir.
