import json
def L(cid): return json.load(open(f"data/companies/{cid}.json"))
def S(d): d.pop("_sid",None); json.dump(d,open(f"data/companies/{d['id']}.json","w"),ensure_ascii=False,indent=2)
def setscore(d,i,s,w): d["risk"]["scores"][i]["score"]=s; d["risk"]["scores"][i]["why"]=w
def chk(d,item,res,det): d["checks"]=[c for c in d["checks"] if not c["item"].startswith(("Pénzügyek","Cégjegyzékadatok","Létszám és","Tulajdonos és","Tulajdonos","Cég azonosítása","Vezetők","Névváltás"))]+[{"item":item,"result":res,"detail":det}]

# APLEONA
d=L("apleona"); s=d["_sid"]
d["summary"]="A német Apleona-csoport magyar cége, korábbi neve Apleona HSG Kft. Ügyvezető: Hristov Georgi. 2025-ös összes bevétele 11,8 Mrd Ft (nettó árbevétel 11,69 Mrd Ft, Opten), 161 fővel. 2024-ben 558 M Ft veszteséget írt, a saját tőke negatív lett. 2025-ben 586 M Ft nyereséggel fordult. A csoport 2026-ban 4,34 Mrd EUR árbevételt ért el."
d["group"]["ownerChain"].insert(0,{"name":"Apleona GmbH","role":"100%-os közvetlen tulajdonos","src":s})
d["people"]=[{"name":"Hristov Georgi","role":"Ügyvezető","note":"","src":s}]
d["financials"]["extra2025"]=[{"label":"Nettó árbevétel (Opten)","value":"11 685 M Ft","src":"s1","year":2025},{"label":"Nettó eredményhányad","value":"5,0%","src":s,"year":2025},{"label":"Saját tőke 2024-ben","value":"−427 M Ft (negatív)","src":s,"year":2024},{"label":"Követelések","value":"895 M Ft (2024: 3 531 M Ft)","src":s,"year":2025}]
setscore(d,3,3,"2024-ben −558 M Ft veszteség és negatív saját tőke. 2025-ben +586 M Ft nyereség, de a tőke vékony (159 M Ft).")
chk(d,"Pénzügyek 2023–2025","egy forrás","CompanyWall. A 2024-es Opten-árbevétel (10,62 Mrd Ft nettó) és a CompanyWall teljes bevétele (10,65 Mrd Ft) összhangban van.")
d["checks"].append({"item":"Vezetés és tulajdonos","result":"egy forrás","detail":"CompanyWall: Apleona GmbH, Hristov Georgi."})
S(d)

# CBRE
d=L("cbre"); s=d["_sid"]
d["summary"]="A CBRE magyar tanácsadó cége, 2025-ben 5,48 Mrd Ft összes bevétellel és 114 fővel. A nyereség csökken: 337 → 178 → 55 M Ft. Az FM-ág külön cégben működik: a CBRE Global Workplace Solutions Kft. 2025-ben 15,6 Mrd Ft bevételt ért el 213 fővel."
d["group"]["ownerChain"].insert(0,{"name":"Relam Amsterdam Holdings B.V.","role":"Közvetlen tulajdonos (CBRE Kft. és CBRE GWS Kft.)","src":s})
d["group"]["related"]=[{"name":"CBRE Global Workplace Solutions Kft. (FM-ág)","regNo":"01-09-952284","seat":"1097 Budapest, Gubacsi út 6/b","status":"Testvércég, tulajdonos: Relam Amsterdam Holdings B.V.","detail":"Bevétel 2023: 22,3 → 2024: 16,6 → 2025: 15,6 Mrd Ft. Adózott eredmény 2025: 172 M Ft. 213 fő. Ügyvezetők: Apjok Péter, Andrei Postelnicu, Mauro Rabolini.","src":"s6"},
 {"name":"CBRE GIA Hungary Kft.","regNo":"01-09-206599","seat":"Bajcsy-Zs. út 78.","status":"Testvércég","detail":"2025: 155 M Ft bevétel, −29 M Ft eredmény, negatív saját tőke, 4 fő.","src":"s7"}]
d["sources"]["s6"]={"title":"CompanyWall – CBRE Global Workplace Solutions Kft.","url":"https://www.companywall.hu/v%C3%A1llalat/cbre-global-workplace-solutions-kft/MMBwo0yR"}
d["sources"]["s7"]={"title":"CompanyWall – CBRE GIA Hungary Kft.","url":"https://www.companywall.hu/v%C3%A1llalat/cbre-gia-hungary-kft/MMBwnv3Y"}
d["people"]=[{"name":"Kibédi-Makfalvi-Varga Lóránt Sándor","role":"Ügyvezető (CBRE Kft.)","note":"","src":s},{"name":"Marco Stephan Clemens Hekman","role":"Ügyvezető (CBRE Kft.)","note":"","src":s},{"name":"Daniel Bienias","role":"Ügyvezető (CBRE Kft.)","note":"","src":s},{"name":"Apjok Péter","role":"Ügyvezető, CBRE GWS Kft. (FM)","note":"Ő a releváns kapcsolat FM-szerephez.","src":"s6"}]
d["financials"]["extra2025"]=[{"label":"CBRE GWS Kft. (FM) bevétele","value":"15 597 M Ft, 213 fő","src":"s6","year":2025},{"label":"CBRE GWS Kft. bevételének csökkenése 2023 óta","value":"−30% (22,3 → 15,6 Mrd Ft)","src":"s6","year":2025}]
d["forJob"]="FM-vezetői szerep a CBRE Global Workplace Solutions Kft.-nél lehet: 15,6 Mrd Ft, 213 fő, ügyvezető Apjok Péter. A bevétele 2023 óta 30%-kal csökkent, ez átszervezést vagy vezetőcserét is jelezhet."
chk(d,"Pénzügyek és vezetők","egy forrás","CompanyWall. A 2025-ös árbevétel az Opten nettó számával (5 414 M Ft) összhangban van.")
S(d)

# CUSHMAN
d=L("cushman"); s=d["_sid"]
d["summary"]="Az NYSE-n jegyzett Cushman & Wakefield magyar cége, 1993 óta működik. 2025-ben 4,04 Mrd Ft összes bevételt és 372 M Ft adózott eredményt ért el 79 fővel. Ügyvezetők: Pados Gergely és Jonathan Peter Hallett. Erős a tőkéje (5,1 Mrd Ft). A Design & Build leány nő, de veszteséges."
d["group"]["ownerChain"]=[{"name":"Cushman & Wakefield (EMEA) Limited és Cushman & Wakefield France SAS","role":"Közvetlen tulajdonosok","src":s},{"name":"Cushman & Wakefield plc (NYSE: CWK)","role":"Végső anyavállalat","src":"s4"}]
d["group"]["related"].append({"name":"Cushman & Wakefield Design & Build Hungary Kft.","regNo":"01-09-328627","seat":"Deák F. u. 5.","status":"Leány","detail":"Bevétel 2023: 187 → 2025: 717 M Ft, eredmény 2025: −47 M Ft, negatív saját tőke. Nincs saját alkalmazottja.","src":"s10"})
d["sources"]["s10"]={"title":"CompanyWall – Cushman & Wakefield Design & Build Hungary Kft.","url":"https://www.companywall.hu/v%C3%A1llalat/cushman--wakefield-design--build-hungary-kft/MMC7ArzC"}
d["people"].insert(1,{"name":"Jonathan Peter Hallett","role":"Ügyvezető (cégjegyzék)","note":"","src":s})
d["financials"]["extra2025"]=[{"label":"Követelések","value":"6 460 M Ft (az éves bevétel 1,6-szorosa, valószínűleg csoporton belüli)","src":s,"year":2025}]
chk(d,"Pénzügyek és tulajdonos","egy forrás","CompanyWall. A 2024-es +5,8%-os bevételváltozás eltér az EMIS +18,1%-ától. Az EMIS nettó árbevételt mér, a CompanyWall teljes bevételt.")
S(d)

# JLL
d=L("jll"); s=d["_sid"]
d["summary"]="A JLL magyar cége (TEÁOR 8110, építményüzemeltetés). Bevétele 2022 óta csökken: 5,94 → 5,64 → 5,01 Mrd Ft. 2024-ben 54 M Ft veszteséget írt, 77 fővel. Ügyvezetők: Szögi Edit, Baranyi Richárd, Kiss Arthur. A 2025-ös beszámoló még nem érhető el a CompanyWallon."
d["group"]["ownerChain"].insert(0,{"name":"Jones Lang LaSalle European Holdings Ltd.","role":"Közvetlen tulajdonos","src":s})
d["people"]=[{"name":"Szögi Edit","role":"Ügyvezető","note":"","src":s},{"name":"Baranyi Richárd","role":"Ügyvezető","note":"","src":s},{"name":"Kiss Arthur","role":"Ügyvezető","note":"","src":s}]
d["financials"]["extra2025"]=[]
setscore(d,3,3,"Három éve csökkenő bevétel, 2024-ben veszteség. A tőke viszont stabil (2,4 Mrd Ft).")
d["overall"]="Alacsony politikai kockázat, gyengülő helyi üzlet."
chk(d,"Pénzügyek és vezetők","egy forrás","CompanyWall, 2022–2024.")
S(d)

# FIRST FACILITY
d=L("first-facility"); s=d["_sid"]
d["summary"]="Bécsi hátterű FM-cég, a szlovák first facility-Slovakia s.r.o. tulajdonában. Ügyvezető: Hock Zoltán. Gyorsan nő: a bevétel 4,09 → 5,25 → 6,54 Mrd Ft (2023–2025), az adózott eredmény 2025-ben 402 M Ft, a létszám 127 fő. Nagyobb és dinamikusabb, mint amit a korábbi források mutattak."
d["group"]["ownerChain"]=[{"name":"first facility-Slovakia s.r.o.","role":"Közvetlen tulajdonos","src":s},{"name":"first facility csoport (Bécs)","role":"Csoport","src":["s2","s3"]}]
d["people"]=[{"name":"Hock Zoltán","role":"Ügyvezető","note":"","src":s}]
d["financials"]["extra2025"]=[{"label":"Bevételnövekedés 2023–2025","value":"+60%","src":s,"year":2025},{"label":"Nettó eredményhányad","value":"6,1%","src":s,"year":2025}]
setscore(d,3,1,"Gyors növekedés, stabil 6% körüli nettó marzs, AA−− minősítés.")
setscore(d,4,2,"Ismert nemzetközi csoporttulajdonos.")
d["overall"]="Alacsony kockázat, gyorsan növő FM-cég."
d["forJob"]="Kétéves 60%-os növekedés 127 fővel. A gyorsan bővülő FM-szervezetben valószínű az operatív vezetői igény, és a profilod (felépítés nulláról, folyamat- és rendszerépítés) jól illik hozzá. Érdemes Hock Zoltánt megkeresni."
d["priority"]="magas"
chk(d,"Pénzügyek, tulajdonos, vezető","egy forrás","CompanyWall, 2023–2025.")
S(d)

# ICON
d=L("icon"); s=d["_sid"]
d["summary"]="2018-ban alapított, magyar tulajdonú property- és facility management-cég. Tulajdonosai a „HO-ME 2000” Vagyonkezelő Kft. és a Cragmont Zrt. Bevétele 6,15 → 7,81 → 9,20 Mrd Ft (2023–2025), 2025-ös adózott eredménye 458 M Ft, létszáma 160 fő. 2025-ben átlépte az 1 M m² üzemeltetett területet, és megvette az Alba FM FM-üzletágát."
d["group"]["ownerChain"]=[{"name":"„HO-ME 2000” Vagyonkezelő Kft.","role":"Tulajdonos. Tulajdonosa a Westbay Kft., ügyvezetője Ferjancsik Domonkos Kolos.","src":[s,"s8"]},
 {"name":"Cragmont Zrt.","role":"Tulajdonos (holding). Igazgatóság: Kvancz Gábor, dr. Szűcs Ernő Péter, Csányi Attila.","src":[s,"s9"]}]
d["sources"]["s8"]={"title":"CompanyWall – „HO-ME 2000” Kft.","url":"https://www.companywall.hu/v%C3%A1llalat/ho-me-2000-kft/MMGUk3RD"}
d["sources"]["s9"]={"title":"CompanyWall – Cragmont Zrt.","url":"https://www.companywall.hu/v%C3%A1llalat/cragmont-zrt/MMCG4e2C"}
d["group"]["note"]="Az arányokat nem láttam. A Cragmont Zrt. 2025-ös adózott eredménye 5,9 Mrd Ft, a HO-ME 2000 Kft.-é 2024-ben 15,7 Mrd Ft volt: mindkettő jelentős holding."
d["financials"]["extra2025"]=[{"label":"Bevételnövekedés 2023–2025","value":"+49%","src":s,"year":2025},{"label":"Saját tőke csökkenése","value":"1 301 → 859 M Ft (valószínű osztalékfizetés)","src":s,"year":2025}]
d["political"]["summary"]="A két tulajdonos holding vezetőit név szerint azonosítottam. Dokumentált politikai kapcsolatukra utaló forrást nem találtam, és nem is következtetek ilyenre."
setscore(d,3,2,"Nyereséges, gyors növekedés, AA−− minősítés. Rövid lejáratú kötelezettség 2,0 Mrd Ft.")
setscore(d,4,2,"Két tőkeerős magyar holding.")
chk(d,"Tulajdonosok és pénzügyek","egy forrás","CompanyWall, 2023–2025. A végső magánszemély-tulajdonosokat nem vizsgáltam.")
S(d)

# NEO
d=L("neo"); s=d["_sid"]
for r in d["financials"]["years"]:
    if r["year"]==2025: r["revenue"]["note"]="CompanyWall teljes bevétel 46 997 M Ft. Az AKKO közleménye szerint a nettó árbevétel 46,5 Mrd Ft."; r["revenue"]["check"]="ellenőrzött"; r["revenue"]["src"]=[s,"s5"]
d["summary"]="Magyar tulajdonú ingatlanszolgáltató (FM, property management, generálkivitelezés), az AKKO Invest Nyrt. 100%-os leánya. Bevétele 38,1 → 44,0 → 47,0 Mrd Ft (2023–2025), 2025-ös adózott eredménye 2,9 Mrd Ft, létszáma 651 fő. Igazgatóság: Gyáfrás Sándor, dr. Takács Ernő Zoltán, Noah Milton Steinberg. Vezérigazgató: Vágó László."
d["people"]+= [{"name":"Gyáfrás Sándor","role":"Igazgatósági tag","note":"","src":s},{"name":"Dr. Takács Ernő Zoltán","role":"Igazgatósági tag","note":"","src":s},{"name":"Noah Milton Steinberg","role":"Igazgatósági tag","note":"","src":s}]
d["financials"]["extra2025"]=[{"label":"Követelések","value":"14 619 M Ft (kb. 3,7 havi bevétel)","src":s,"year":2025}]+d["financials"]["extra2025"]
for e in d["financials"]["extra2025"]:
    e.setdefault("year",2025)
d["financials"]["extra2025"][1]["year"]=2019; d["financials"]["extra2025"][2]["year"]=2020; d["financials"]["extra2025"][3]["year"]=2024
chk(d,"2025-ös árbevétel","ellenőrzött","A CompanyWall (47,0 Mrd Ft teljes bevétel) és az AKKO-közlemény (46,5 Mrd Ft) összhangban van.")
S(d)

# BIF
d=L("bif")
n=max(int(k[1:]) for k in d["sources"])+1; s=f"s{n}"
d["sources"][s]={"title":"CompanyWall – Budapesti Ingatlan Nyrt.","url":"https://www.companywall.hu/v%C3%A1llalat/budapesti-ingatlan-nyrt/MMBh2l3R"}
d["financials"]["extra2025"].append({"label":"Egyedi beszámoló (CompanyWall): bevétel / adózott eredmény","value":"16 014 / 10 492 M Ft, 69 fő","src":s,"year":2025})
d["basics"]["taxNo"]="12041781-2-42"; d["basics"]["rating"]="AA−− (CompanyWall, 2026)"; d["basics"]["src"].append(s)
d["people"].append({"name":"Zdeborsky György Vilmos","role":"Igazgatótanácsi tag (cégjegyzék)","note":"","src":s})
d["checks"].append({"item":"Egyedi és konszolidált számok","result":"ellenőrzött","detail":"A CompanyWall egyedi adatai (2025: 10,49 Mrd Ft adózott eredmény) nagyságrendben egyeznek a konszolidált IFRS-számokkal (10,82 Mrd Ft)."})
S(d)
print("kész")
