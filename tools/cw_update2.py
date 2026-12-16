import json
B="egyedi; CompanyWall „teljes bevétel” (nettó árbevétel + egyéb bevétel)"
CW=json.loads(open('/tmp/cw2.json').read())
URL={"pg-holding":"pg-holding-zrt/MMKJQAhq","factory-fm":"factory-facility-management-kft/MMFI8IGR","millenia":"millenia-zrt/MMIJNI7C","future-fm":"future-fm-zrt/MMFDRNFD","vectigal":"vectigal-service-kft/MMO0IYdY","graphisoft-park":"graphisoft-park-services-kft/MMG0BlLY","pgn":"pgn-kft/MMKJvebD","pannon-facility":"pannonfacility-kft/MMKPIdRC","ceefm":"ceefm-kft/MMFc3hwC","ses":"ses-magyarorszag-kft/MMLZ8C7Y","nnzzs":"nnzzs-kft/MMIknxSY","deko":"deko-group-kft/MMC6l3kq"}
def own(c): return [r.split(": ",1)[1] for r in c["roles"] if r.startswith("Tulajdonos")]
def lead(c): return [r.split(": ",1) for r in c["roles"] if not r.startswith("Tulajdonos")]
for cid,u in URL.items():
    c=CW[cid]; p=f"data/companies/{cid}.json"; d=json.load(open(p))
    sid=next((k for k,s in d["sources"].items() if "companywall" in s["url"] and u.split('/')[1] in s["url"]),None)
    if not sid:
        sid=f"s{max(int(k[1:]) for k in d['sources'])+1}"
    d["sources"][sid]={"title":f"CompanyWall – {d['name']} (2023–2025)","url":"https://www.companywall.hu/v%C3%A1llalat/"+u}
    yrs=[int(y) for y in c["yrs"]]; R=c["rows"]
    for row in d["financials"]["years"]:
        if row["year"] in yrs:
            i=yrs.index(row["year"]); row["basis"]=B
            for k,f in [("rev","revenue"),("np","netProfit"),("eq","equity"),("fa","fixedAssets")]:
                if k in R: row[f]={"v":round(R[k][i]/1000),"src":sid,"check":"egy forrás"}
            if "hc" in R: row["headcount"]={"v":R["hc"][i],"src":sid,"check":"egy forrás"}
    b=d["basics"]; b["regNo"]=c["reg"] or b["regNo"]; b["taxNo"]=c.get("tax") or b["taxNo"]
    if c.get("rating"): b["rating"]=f"{c['rating']} (CompanyWall, 2026)"
    b["src"]=list(dict.fromkeys(([b["src"]] if isinstance(b["src"],str) else b["src"])+[sid]))
    o=own(c)
    if o: d["group"]["ownerChain"]=[{"name":x,"role":"Közvetlen tulajdonos (CompanyWall)","src":sid} for x in o]+[x for x in d["group"]["ownerChain"] if "nincs" not in x.get("role","")]
    names={pp["name"] for pp in d["people"]}
    for role,name in lead(c):
        if name not in names: d["people"].append({"name":name,"role":role,"note":"","src":sid})
    d["financials"]["extra2025"]=[e for e in d["financials"]["extra2025"] if "sáv" not in e["value"] and "Létszám" not in e["label"] and "Adózott eredmény" != e["label"]]
    d["financials"]["gaps"]="2023–2025: CompanyWall (teljes bevétel). EBITDA és mérlegfőösszeg nincs benne; ezek az e-beszámolóból pótolhatók."
    d["checks"]=[x for x in d["checks"] if not x["item"].startswith("Pénzügyek")]+[{"item":"Pénzügyek 2023–2025, tulajdonos, vezetők","result":"egy forrás","detail":"CompanyWall (bejelentkezett lekérés, 2026-12-04)."}]
    d["_sid"]=sid
    json.dump(d,open(p,"w"),ensure_ascii=False,indent=2)
print("ok")
