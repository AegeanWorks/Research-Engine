# VA161 — Dördüncü kuralın sınırı: 14 çiftin 14'ü meşru hipotez; matris v97

**Tarih:** 2026-11-24
**Kural:** Ledger'a yazmaz; hipotezi kanıta yükseltmek uydurma değil.

## 1. Sınıflandırma

VA160'da doğrulanmamış çift kuralı tanıtıldı ve bir çifti (`PMID:31540873`) nicel model kanıtıyla temizledi. Bu turda kalan **14 çiftin tamamı** EPMC core abstract (33024433, 40089786) ve önceki tam metin (Qeios PPR1155779, VA80) ile incelendi:

| Sınıf | Sayı | Örnek | Karar |
|---|---|---|---|
| Qeios/bioRxiv preprint | 11 | `PPR1155779 ↔ mek:fruktoz` | VA80'de tam metin okundu: **hipotez sentezi**, kanıt değil |
| Hakemli hipotez/derleme | 3 | `PMID:33024433 ↔ mek:MRS_BRAIN_FRUCTOZ`, `PMID:40089786 ↔ mek:BBB` | Core abstract doğrulandı: birincil ölçüm yok |

**Yükseltilebilir çift: 0.** Yani dördüncü kuralın 14 bayrağı da meşru; temizlenmeleri için yeni birincil veri gerekir, mevcut kaynakları "kanıt" diye etiketlemek değil.

Bu, VA159'daki sabit noktanın daha dar ama gerçek bir şekli: üçüncü kural bayrağı hiç temizleyemiyordu; dördüncüsü temizleyebiliyor (VA160'da 16→14 oldu) ama kalanlar gerçekten hipotez.

## 2. Hakemli destek

Eksikliği kapatmak için yeni birincil kanıt değil, **mevcut hakemli bir kaynağın mekanizma kapsamı** eklendi:

- **PMID 35385296** (VA144'te doğrulandı): `[2-¹³C]-fruktoz` ile hiperpolarize MRS, **KHK'ya özgü fruktöz-1-fosfatı** doğrudan algılıyor.
- Bu kaynaktan `mek:poliyol_yolu` ve `mek:endojen_fruktoz_yolu`'na `EVIDENCE_LINK` eklendi (2 kenar).

Yani Qeios preprint'inin KHK–polyol ekseni iddiası, hakemli bir görüntüleme çalışmasıyla **dolaylı olarak destekleniyor**; ama preprint'in kendisi hâlâ `PREPRINT_MECHANISM` / `HYPOTHESIS_LINK`.

## 3. Graf ve matris v97

| Ölçü | VA160 | VA161 |
|---|---|---|
| Kenar | 885 | **887** (+2) |
| Düğüm | 446 | 446 |
| Bileşen | 1 | 1 (korundu) |

Betweenness değişmedi (fruktoz 46644.1 > iştah 23373.8 > hipotalamus 17512.1 > leptin 16910.9).

## 4. Dürüst kısıt

- 35385296 karaciğer/HCC hücre ve fare modellerinde; beyin F1P ölçümü değil.
- 14 çiftin hiçbiri yükseltilmedi — doğru bir karar, eksiklik değil.
- §A.4 korundu; ledger'a yazılmadı.

## 5. AIKit iç-işleyiş bulgusu

Dördüncü kuralın bayrağı temizlenebilir olmasına karşın, kalan 14 çift için temizleme **yapay olurdu**: hipotez kaynaklarını kanıt olarak yeniden etiketlemek, kuralı oynamak olur (PRINCIPLE-000). Doğru davranış, bayrağı olduğu gibi bırakıp nedenini sınıflandırmak. Yani "kuralın bayrağı temizlenebilir olmalı" ile "her bayrağı temizlemeliyim" ayrı şeyler.

## 6. VA44 → VA161 zinciri

VA44–VA160 → **VA161: 14 doğrulanmamış çiftin tamamı meşru hipotez/preprint olarak sınıflandı; KHK–polyol ekseni hakemli F1P görüntülemesiyle dolaylı desteklendi; 887 kenar/446 düğüm; matris v97**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va161_cift_siniflandirma.py
```

Ledger'a yazmaz; 5 çıktıyı deterministik olarak yeniden üretir.
