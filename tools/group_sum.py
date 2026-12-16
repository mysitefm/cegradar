"""Csoportszintű sorok: a magyar üzemeltető csoporttagok egyszerű összege (nem konszolidált). Értékek ezer Ft, 2023–2025 (CompanyWall)."""
import json
G={
 "dome":{"members":{
   "Dome Facility Services Kft.":dict(src="s1",rev=[9488552,10129827,11903775],np=[-78782,292741,172393],eq=[155147,428342,311495],hc=[575,468,492]),
   "Pentolt Kft.":dict(src="s13",rev=[1356949,1773451,2260511],np=[100027,162546,180699],eq=[434097,506643,411429],hc=[44,47,46]),
   "Dome Energy Kft.":dict(src="s2",rev=[286644,362334,369558],np=[32519,18032,-11025],eq=[39640,21032,8],hc=[13,16,16])},
  "note":"A csoporton belüli számlázás (pl. a Pentolt vagy a Dome Energy a DFS-nek dolgozik) kétszer számolódhat."},
 "cbre":{"members":{
   "CBRE Kft.":dict(src=None,rev=[4669744,4634743,5478382],np=[337288,177625,55443],eq=[2146156,2323781,2379224],hc=[135,127,114]),
   "CBRE Global Workplace Solutions Kft.":dict(src="s6",rev=[22265597,16587804,15596851],np=[-137643,100142,172078],eq=[2489630,2589772,2761850],hc=[216,207,213]),
   "CBRE GIA Hungary Kft.":dict(src="s7",rev=[204529,134985,154976],np=[18929,-39167,-28846],eq=[33619,-5548,-25836],hc=[4,4,4])},
  "note":"A három cég külön tevékenységet végez (tanácsadás, FM, alapkezelési adminisztráció), csoporton belüli számlázás kevés lehet."},
 "cushman":{"members":{
   "Cushman & Wakefield Kft.":dict(src=None,rev=[4179555,4420751,4040622],np=[676314,733985,371830],eq=[3990844,4724829,5096658],hc=[75,72,79]),
   "Cushman & Wakefield Design & Build Hungary Kft.":dict(src="s10",rev=[187478,365626,717275],np=[-11381,-11937,-47160],eq=[19418,7481,-39680],hc=[0,0,0])},
  "note":"A Design & Build-nek nincs saját alkalmazottja, munkáját valószínűleg az anyacég munkatársai végzik."},
 "future-fm":{"members":{
   "Future FM Zrt.":dict(src=None,rev=[11440767,11923206,11357315],np=[150304,777184,622257],eq=[556819,1134003,1256260],hc=[6,6,6]),
   "Airport Facility Management Kft.":dict(src="s8",rev=[4023795,4894340,5398092],np=[200705,147671,159751],eq=[463551,211222,220973],hc=[100,100,107])},
  "note":"Az Airport Facility Management Kft. a Budapest Airport és a Future Airport Holding közös cége (arány nem ismert), ezért 100%-ban számoltam. Ha a Future FM Zrt. alvállalkozója, az kettős számolást okoz."},
}
B="csoport: magyar üzemeltető tagok egyszerű összege (nem konszolidált)"
for cid,g in G.items():
    p=f"data/companies/{cid}.json"; d=json.load(open(p))
    cw=next(k for k,s in d["sources"].items() if "companywall" in s["url"] and "2023–2025" in s["title"]) if any("2023–2025" in s["title"] for s in d["sources"].values()) else "s1"
    srcs=[m["src"] or cw for m in g["members"].values()]
    for row in d["financials"]["years"]:
        if row["year"] in (2023,2024,2025):
            i=row["year"]-2023; row["basis"]=B
            for k,f in [("rev","revenue"),("np","netProfit"),("eq","equity")]:
                row[f]={"v":round(sum(m[k][i] for m in g["members"].values())/1000),"src":srcs,"check":"egy forrás","note":"Összeg: "+", ".join(f"{n} {m[k][i]/1e6:.2f} Mrd".replace('.',',') for n,m in g["members"].items())}
            row["headcount"]={"v":sum(m["hc"][i] for m in g["members"].values()),"src":srcs,"check":"egy forrás"}
            row["fixedAssets"]=None
    names=", ".join(g["members"])
    d["financials"]["gaps"]=f"A 2023–2025-ös sorok csoportszintűek: {names} egyszerű összege (CompanyWall teljes bevétel), nem konszolidált. {g['note']} Az egyes cégek számai a Cégcsoport részben."
    d["financials"]["extra2025"]=[e for e in d["financials"]["extra2025"] if "összesen" not in e["label"]]
    d["checks"]=[c for c in d["checks"] if not c["item"].startswith("Csoportszintű")]+[{"item":"Csoportszintű számok","result":"egy forrás","detail":f"Saját összeadás a CompanyWall cégenkénti adataiból ({names}). Nem konszolidált."}]
    json.dump(d,open(p,"w"),ensure_ascii=False,indent=2)
    r=[x for x in d["financials"]["years"] if x["year"]==2025][0]
    print(cid, r["revenue"]["v"], r["netProfit"]["v"], r["headcount"]["v"])
