import json

import requests

import nhanes as nh

UA = {"User-Agent": nh.UA}
# NNMT gencodeId'sini al
r = requests.get("https://gtexportal.org/api/v2/reference/gene?geneId=NNMT", headers=UA, timeout=60)
d = r.json().get("data", [])
print("gene arama:", [(x.get("geneSymbol"), x.get("gencodeId")) for x in d])
gid = [x for x in d if x.get("geneSymbol") == "NNMT"][0]["gencodeId"]
print("NNMT gencodeId:", gid)

for ad, params in [
    ("sade", {"gencodeId": gid}),
    ("+dataset", {"gencodeId": gid, "datasetId": "gtex_v8"}),
    ("+itemsPerPage", {"gencodeId": gid, "datasetId": "gtex_v8", "itemsPerPage": 250}),
    ("+v10", {"gencodeId": gid, "datasetId": "gtex_v10", "itemsPerPage": 250}),
]:
    try:
        r = requests.get("https://gtexportal.org/api/v2/expression/medianGeneExpression",
                         params=params, headers=UA, timeout=90)
        j = r.json()
        veri = j.get("data", [])
        print(f"  {ad:14s} HTTP {r.status_code}  satır {len(veri)}  "
              f"paging {j.get('paging_info', {}).get('totalNumberOfItems')}")
        if veri:
            print("      örnek:", json.dumps(veri[0])[:150])
    except Exception as e:
        print(f"  {ad:14s} HATA {str(e)[:60]}")
