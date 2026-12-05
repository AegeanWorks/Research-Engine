"""
statsmodels UYUMLULUK KATMANI

SORUN (2026-09-24'te ortaya çıktı; o güne kadar sorunsuz çalışıyordu):
  statsmodels'in tam API modülünü içe aktarmak şu hatayı veriyor —
      ImportError: DLL load failed while importing _alternative:
      "Uygulama Denetimi ilkesi bu dosyayı engelledi."

  Windows Uygulama Denetimi (Application Control / Smart App Control),
  statsmodels'in `tsa.statespace` altındaki derlenmiş Cython eklentilerinden
  birini engelliyor. Tam API modülü TÜM ağacı (tsa dahil) çektiği için,
  yalnızca WLS'e ihtiyaç duyan betikler de çöküyor.

ÇÖZÜM: ihtiyacımız olanı DOĞRUDAN, dar yoldan içe aktar. `tsa` hiç dokunulmaz.
  Doğrulandı: WLS + cov_type="cluster" (PSU-kümeli robust SE) sorunsuz çalışıyor.

KULLANIM: betiklerde tek satır değişti —
  eski:  (statsmodels'in tam API modülü) as sm
  yeni:  import istatistik as sm
`sm.WLS`, `sm.OLS`, `sm.add_constant` çağrıları aynen çalışmaya devam eder,
yani analiz betiklerinde başka hiçbir değişiklik gerekmedi.
"""
from __future__ import annotations

from statsmodels.regression.linear_model import GLS, OLS, WLS  # noqa: F401
from statsmodels.tools.tools import add_constant  # noqa: F401

__all__ = ["WLS", "OLS", "GLS", "add_constant"]
