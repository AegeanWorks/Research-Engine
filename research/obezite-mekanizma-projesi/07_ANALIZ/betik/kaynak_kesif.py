"""Açık veri kaynağı keşfi — NCD-RisC, WHO GHO, FAOSTAT erişim testi."""
import re
import requests

UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/124.0 Safari/537.36"}

print("=== NCD-RisC ===")
for url in ("https://ncdrisc.org/data-downloads-adiposity.html",
            "https://www.ncdrisc.org/data-downloads-adiposity.html"):
    try:
        r = requests.get(url, headers=UA, timeout=60)
        print(url, "->", r.status_code, len(r.text), "bayt")
        if r.status_code == 200:
            links = sorted(set(re.findall(r'href="([^"]+\.(?:csv|zip|xlsx?))"', r.text, flags=re.I)))
            for l in links[:40]:
                print("   ", l)
            break
    except Exception as e:
        print(url, "HATA", e)

print("\n=== WHO GHO — BMI göstergeleri ===")
try:
    r = requests.get("https://ghoapi.azureedge.net/api/Indicator?$filter=contains(IndicatorName,'BMI')", headers=UA, timeout=60)
    for it in r.json().get("value", [])[:30]:
        print(f"   {it['IndicatorCode']:18s} {it['IndicatorName'][:90]}")
except Exception as e:
    print("HATA", e)

print("\n=== WHO GHO — USA NCD_BMI_MEAN örnek ===")
try:
    r = requests.get("https://ghoapi.azureedge.net/api/NCD_BMI_MEAN?$filter=SpatialDim%20eq%20%27USA%27%20and%20Dim1%20eq%20%27SEX_MLE%27", headers=UA, timeout=60)
    v = r.json().get("value", [])
    print("   kayıt:", len(v))
    for it in sorted(v, key=lambda x: x["TimeDim"])[:3] + sorted(v, key=lambda x: x["TimeDim"])[-3:]:
        print(f"   {it['TimeDim']}  {it['NumericValue']:.2f}  [{it.get('Low','')},{it.get('High','')}]  yaş={it.get('Dim2','')}")
except Exception as e:
    print("HATA", e)
