# T755 — H1 batch-13: kalan bağlamlar (115→29); 4 dürüst geri-alma

#hijyen #codemod #VA

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 2978 (D9) | Hygiene/guidelines H1 envanteri | 83 site **dönüştürüldü+doğrulandı**; 4 geri-alma | 1 (reconstruction hatası bulundu+düzeltildi) |

## Yapılanlar
- Envanter: kalan bağlamlar 51 dosyada loop 25 + assignment 96 site (HAM hariç hedefli tarama).
- İlk koşu: assignment reconstruction'da fazla kapanış parantezi → 46 dosyada COMPILE FAIL, hepsi otomatik geri alındı (çıktı zararı yok). Kök neden: stmt = pre + fh) + rest yerine pre + fh + rest olmalıydı (rest zaten DictReader kapanışını içeriyor).
- Düzeltmeli ikinci koşu: va54 comprehension dahil 42 betik OK (83 site, output-diff boş); **4 geri-alma:** va44 (rc=1), va45 (çıktı farkı), va48 (çıktı farkı), va97 (rc=1) — dosyalara dokunulmadı, eski halleriyle kaldılar.
- Hygiene: 115 → **29** (kümülatif 875→29; 846 site doğrulandı).

## Kalan H1 borcu
| H1a | va44/va45/va48/va97 kök-neden incelemesi (dönüşüm mü bozuk betik mi) | 2978 |
| H1b | HAM-bağımlı betikler: veri edinimi sonrası | 2978 |
| H1c | Kalıp-dışı crash-bağlam siteleri (29 bulgunun kalanı) | 2978 |

## Kendi hatalarım
İlk koşudaki parantez hatası 46 dosyayı gereksiz yere bozup geri aldı; kök nedeni tek dosyada izleyip düzelttim. Geri-alma ağı sayesinde çıktı zararı olmadı.
