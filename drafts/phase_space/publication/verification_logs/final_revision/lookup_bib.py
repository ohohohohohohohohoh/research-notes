"""Refresh independent DOI metadata for the references and selected editorial candidates."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import json
import re
import requests

base = Path(__file__).resolve().parents[2]
new = {"Hudson1974":"10.1016/0034-4877(74)90007-X","MariEisert2012":"10.1103/PhysRevLett.109.230503",
       "Tan2020":"10.1103/PhysRevLett.124.110404","Booth2022":"10.1103/PhysRevLett.129.230401",
       "Biagi2021":"10.1103/PhysRevLett.126.023605","Zaw2026":"10.1103/bftw-qnbf",
       "Ourjoumtsev2007":"10.1038/nature06054","Deleglise2008":"10.1038/nature07288",
       "Tong2022":"10.22331/q-2022-09-22-816","Gerrits2010":"10.1103/PhysRevA.82.031802"}
bib=(base/'references.bib').read_text(encoding='utf8')
items={m[1]:m[2] for m in re.finditer(r'@\w+\{([^,]+),[^@]*?\bdoi\s*=\s*\{([^}]+)',bib,re.I)}
def get(pair):
    key,doi=pair
    try:
        if doi.lower().startswith("10.48550/"):
            url="https://api.datacite.org/dois/"+doi
            r=requests.get(url,timeout=20)
            r.raise_for_status()
            j=r.json()['data']['attributes']
            return key,dict(doi=doi,title=j['titles'][0]['title'],year=j['publicationYear'],source=url)
        url="https://api.crossref.org/works/"+doi
        r=requests.get(url,timeout=25)
        if r.status_code == 429:
            url="https://doi.org/"+doi
            r=requests.get(url,headers={"Accept":"application/vnd.citationstyles.csl+json"}, timeout=20)
            if "json" not in r.headers.get("Content-Type",""):
                url="https://api.crossref.org/works/"+doi+"/transform/application/vnd.citationstyles.csl+json"
                r=requests.get(url,timeout=20)
        r.raise_for_status()
        raw=r.json()
        j=raw.get("message",raw)
        for field in ("title","container-title"):
            if isinstance(j.get(field),str):
                j[field]=[j[field]]
        return key,dict(doi=doi,title=j['title'][0],year=(j.get('published') or j['issued'])['date-parts'][0][0],
                        journal=j['container-title'][0],volume=j.get('volume',''),
                        pages=j.get('page') or j.get('article-number',''),source=url,
                        authors=[(a.get('family',''),a.get('given','')) for a in j.get('author',[])])
    except Exception as e:
        return key,dict(doi=doi,error=str(e))
with ThreadPoolExecutor(max_workers=3) as pool:
    found=dict(pool.map(get,(items|new).items()))
(base/'verification_logs/final_revision/doi_metadata.json').write_text(json.dumps(found,ensure_ascii=False,indent=2),encoding='utf8')
for key,v in found.items():
    if key in new or 'error' in v: print(key,v.get('pages'),v.get('title'),v.get('error'))

