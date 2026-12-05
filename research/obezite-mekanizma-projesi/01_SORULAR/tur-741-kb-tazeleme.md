# T741 — Guidelines KB tazeleme: codebase_map taze; kalan bulgu yalnızca H1

#guidelines #codebase-map #KB

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 2963 (D9) | Guidelines kapısı KB bileşeni | codebase_map **taze** | 0 |

## Yapılanlar
- aikit update-kb (workspace=proje) çalıştırıldı: .aikit/codebase_map.md yenilendi (proje diff'i +4/-2 satır).
- Doğrulama: update-kb --check → "[OK] codebase_map.md is fresh and synchronized with the AST" (590 Python modülü).
- Kalan guidelines bulgusu: Code structure (874) — tamamı T740/H1 envanterindeki tarihsel VA betikleridir. Kapı bu bileşen yüzünden FAIL olmaya devam eder; toplu codemod ayrı görevdir.

## Kapsam notu
Çalışma ağacında kök repoya ait önceden-varolan değişiklikler görüldü (rust/, knowledge/ vb.); bu turda ellenmedi ve commit'e alınmadı. Commit yalnızca proje dosyalarını içerir.

## Kendi hatalarım
İlk git status çıktısı kök repodan geldiği için kapsamı önce yanlış okudum; proje-yerel durumla yeniden doğruladım (yalnızca codebase_map.md + ledger).
