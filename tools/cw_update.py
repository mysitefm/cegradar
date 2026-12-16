"""CompanyWall-adatok (a felhasználó böngészőjéből, 2026-12-04) beépítése. Értékek ezer Ft-ban."""
import json, os
CW = {
 "apleona": dict(url="/v%C3%A1llalat/apleona-magyarorszag-kft/MM9rDvLD", yrs=[2023,2024,2025], rev=[10170106,10651947,11800125], np=[-21919,-557702,585683], eq=[131041,-426661,159022], fa=[166140,87953,9148], hc=[105,173,161], reg="01-09-863056", tax="13588177-2-43", rating="A− (CompanyWall, 2026)"),
 "cbre": dict(url="/v%C3%A1llalat/cbre-kft/MMBwoCk0", yrs=[2023,2024,2025], rev=[4669744,4634743,5478382], np=[337288,177625,55443], eq=[2146156,2323781,2379224], fa=[71177,53425,218061], hc=[135,127,114], reg="01-09-362188", tax="10940828-2-41", rating="A+ (CompanyWall, 2026)"),
 "cushman": dict(url="/v%C3%A1llalat/cushman--wakefield-kft/MMC7Avs0", yrs=[2023,2024,2025], rev=[4179555,4420751,4040622], np=[676314,733985,371830], eq=[3990844,4724829,5096658], fa=[67086,64301,63553], hc=[75,72,79], reg="01-09-263277", tax="10833375-2-41", rating="A+ (CompanyWall, 2026)"),
 "jll": dict(url="/v%C3%A1llalat/jones-lang-lasalle-kft/MMGgGCf0", yrs=[2022,2023,2024], rev=[5942005,5640723,5007520], np=[579824,147223,-54430], eq=[2334667,2481890,2427460], fa=[117871,43566,30734], hc=[90,62,77], reg="01-09-261026", tax="10810491-2-42", rating="A−− (CompanyWall, 2026)"),
 "first-facility": dict(url="/v%C3%A1llalat/first-facility-kft/MMFWjEpC", yrs=[2023,2024,2025], rev=[4092895,5250244,6539672], np=[307766,295285,402043], eq=[389328,436771,598814], fa=[52022,67262,105313], hc=[78,101,127], reg="01-09-739524", tax="13519728-2-41", rating="AA−− (CompanyWall, 2026)"),
 "icon": dict(url="/v%C3%A1llalat/icon-real-estate-management-kft/MMGcPKlC", yrs=[2023,2024,2025], rev=[6151955,7806305,9195219], np=[366697,542373,458218], eq=[623916,1300860,859078], fa=[30352,46302,70694], hc=[118,133,160], reg="01-09-333886", tax="26591492-2-41", rating="AA−− (CompanyWall, 2026)"),
 "neo": dict(url="/v%C3%A1llalat/neo-property-services-zrt/MMItsGiY", yrs=[2023,2024,2025], rev=[38145177,43973746,46996959], np=[2339673,2625324,2913328], eq=[3964703,4484322,5034859], fa=[120101,397078,644370], hc=[531,607,651], reg="01-10-045154", tax="13357371-2-44", rating="AA−− (CompanyWall, 2026)"),
}
BASIS = "egyedi; CompanyWall „teljes bevétel” (nettó árbevétel + egyéb bevétel)"
def v(x, sid, note=None):
    d = {"v": round(x/1000), "src": sid, "check": "egy forrás"}
    if note: d["note"] = note
    return d
for cid, c in CW.items():
    p = f"data/companies/{cid}.json"; d = json.load(open(p))
    n = max(int(k[1:]) for k in d["sources"]) + 1; sid = f"s{n}"
    d["sources"][sid] = {"title": f"CompanyWall – {d['name']} (2023–2025 pénzügyi összefoglaló)", "url": "https://www.companywall.hu" + c["url"]}
    for row in d["financials"]["years"]:
        if row["year"] in c["yrs"]:
            i = c["yrs"].index(row["year"])
            row["basis"] = BASIS
            row["revenue"] = v(c["rev"][i], sid); row["netProfit"] = v(c["np"][i], sid); row["equity"] = v(c["eq"][i], sid)
            row["fixedAssets"] = v(c["fa"][i], sid); row["headcount"] = {"v": c["hc"][i], "src": sid, "check": "egy forrás"}
    b = d["basics"]; b["regNo"] = c["reg"]; b["taxNo"] = c["tax"]; b["rating"] = c["rating"]
    b["src"] = list(dict.fromkeys([*([b["src"]] if isinstance(b["src"], str) else b["src"]), sid]))
    d["financials"]["gaps"] = "Az adatok a CompanyWall pénzügyi összefoglalójából valók (teljes bevétel, nem csak nettó árbevétel). EBITDA és mérlegfőösszeg nincs benne, ezek az e-beszámolóból pótolhatók. A 2021–2022-es évek (JLL: 2021 és 2025) nincsenek lekérve."
    d["_sid"] = sid
    json.dump(d, open(p, "w"), ensure_ascii=False, indent=2)
print("ok")
