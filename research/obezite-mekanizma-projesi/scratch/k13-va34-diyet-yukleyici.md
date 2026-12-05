# K13 ön kayıt: VA34 beslenme yükleyicisi, 2005–2018

İndirme öncesi: Önceki [D–I](k13-va34-kayitlar-d-i.md) ve [J](k13-va34-kayitlar-j.md) kaydındaki SHA-256 değerlerini doğrulayarak CDC DR1IFF_D–J dosyalarını geçici dizinde sakla. `gunluk_kod924()` işlevini yedi dosyayla çalıştır; sınıf ve kişi ağırlığı kapsamını dönem bazında hesapla. Önceden ölçülen vekil kişi sayıları ile karşılaştır. Veriyi projede saklama.

Öngörüler: (1) Yedi dosyada da `WTDRD1` dahil gerekli beş alan bulunur (orta güven). (2) Yükleyici tüm dönemleri bir seferde okuyarak daha önceki dönemlik pozitif kişi sayılarını tekrarlar (orta güven). (3) Güvenilir kaydı bulunan herkesin geçerli ve tutarlı pozitif ilk gün ağırlığı vardır (düşük güven). En çok üçüncü öngörünün yanlış çıkmasını bekliyorum; eksik ağırlıklar mümkün. Sayımlar tüm yaşlardadır; prevalans veya biyokimya alt örneklemi değildir. Önceki bilinen pozitif sayılar bağımsız yeni bilimsel keşif sayılmaz.

## Sonuç — 2026-12-01

Üç öngörü de incelenen dosyalarda gözlendi. Dosyaların özetleri önceki D–J kayıtlarıyla eşleşti; beş alanın tümü okundu ve gerçek `gunluk_kod924()` yedi dönemi tek çalıştırmada yükledi. Her dönem, en az bir `DR1DRSTZ=1` besin kaydı olan kişilerin kümesiyle ayrıldı. Aşağıdaki eksik ağırlık sütunu; geçersiz, eksik veya kişi içinde tutarsız ağırlıkları kapsar.

| Dönem | Güvenilir kayıtlı kişi | Vekil pozitif | Belirsiz sınıf | Eksik/geçersiz ağırlık |
|---|---:|---:|---:|---:|
| D | 9.169 | 1.015 | 0 | 0 |
| E | 9.117 | 1.027 | 0 | 0 |
| F | 9.623 | 1.081 | 0 | 0 |
| G | 8.389 | 777 | 0 | 0 |
| H | 8.531 | 780 | 0 | 0 |
| I | 8.326 | 576 | 0 | 0 |
| J | 7.483 | 497 | 0 | 0 |

Tüm yaşlara ait bu sayılar ağırlıksızdır ve yalnız en az bir güvenilir besin satırı olan kişileri kapsar; güvenilir kaydı olmayanlar, biyokimya eşleşmesi ve anketin nüfus temsili hakkında sonuç vermez. Ağırlığın kullanılabilirliği, tahmin yönteminin doğruluğunu tek başına kanıtlamaz.
