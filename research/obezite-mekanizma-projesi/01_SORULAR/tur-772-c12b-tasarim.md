# T772 — Ç-12b tasarımı ön-kaydedildi: aynı protokolde tür×cinsiyet×doz + PF sayısı zorunluluğu

#tuz #sodyum #pairfed #adipoz #C12b #tasarim

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 2995 (D9) | Ç-12b borcu (T696) | Tasarım **ön-kaydedildi**; PF şekil bileşeni hükme bağlandı (erişilemedi) | 0 |

## K13 kartının sonucu
Ö1 **tuttu** — eşdeğer faktöriyel bulunamadı: abstract pair-fed+HS+adipose 0 hit; HS+pair-fed+tür geçişinin üst kümesinde Cui'nin kendisi var. Ö2 **boş** — tür karşılaştırması bulunamadı (cinsiyet komşusu 43026630 var; tür×PF kolu taşıyan değil). Ö3 **tuttu** — tasarım hazır; PF bileşeni ön-kayıtlı ölçütle hükme bağlandı. En çok yanlış çıkmasını beklediğim Ö1 tuttu.

## Arama kaydı (Europe PMC REST + PMC tam metni; 2026-12-05)
- K13 kartı aramadan ÖNCE yazıldı (scratch/k13-c12b.md); öngörüler sabitlendi.
- Odaklı geçişler: (high salt) + tür + adipose + pair-fed → 45 hit (Cui PMID 28515432 kendisi; faktöriyel yok); ABSTRACT pair-fed + high salt + adipose → **0 hit**; TITLE high salt + adiposity → 119 hit (MASH/Western bağlamları; cinsiyet komşusu PMID 43026630 başlık düzeyinde).
- K5 aleyhte ayrı geçiş: high salt diet + adiposity + mice + increased → 362 hit, farede yön-çeviren eş-protokol birincili üst kümede yok; HS + adipose + lipolysis + rat + mouse → 250 hit (derlemeler).
- Bileşen B (PMC5435674 tam metni): Şekil 1 başlığı birebir *"(C) abdominal fat mass measured ... Data are means ± SEM, n = 10"*; PF abdominal yağ sayısal değeri metinde/XML'de YOK → ön-kayıtlı ölçüt gereği **erişilemedi (grafik)**, değer uydurulmadı.
- K12b: 3 PMID pmid.ps1 ile doğrulandı (28515432, 17890487, 43026630) — 3 bulundu, 0 geri çekilme.

## Tasarım özeti (ön-kayıtlı)
- Faktöriyel: tür (C57BL/6J / Wistar) × cinsiyet (E/D) × tuz (NS %0,5 Na+ / HS, idrar Na+ doğrulamalı) × beslenme (serbest / pair-fed); 6 hafta.
- Birincil: yağ kütlesi (EchoMRI + depolar; PF abdominal yağ sayısal zorunlu) + yem alımı. İkincil: leptin, enerji harcaması, izole adiposit lipolizi (bazal+ISO), G6PDH/FAS.
- Öngörüler: (i) tür sürücüsü; (ii) alım sürücüsü (fare etkisi PF'de kaybolur); (iii) cinsiyet/doz gradyanı. Dışlama: idrar Na+ yoksa koşul geçersiz; PF sayısı yoksa birincil geçersiz.

## Kendi hatalarım
Yok — Şekil 1'den sayı "okumak" cazipti; XML'de değer olmadığı ön-kayıtlı ölçütle sabit olduğundan erişilemedi yazıldı, grafik tahmini yapılmadı.
