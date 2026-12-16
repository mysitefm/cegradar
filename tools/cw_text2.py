import json
def L(c): return json.load(open(f"data/companies/{c}.json"))
def S(d): d.pop("_sid",None); json.dump(d,open(f"data/companies/{d['id']}.json","w"),ensure_ascii=False,indent=2)
def sc(d,i,s,w): d["risk"]["scores"][i].update(score=s,why=w)

d=L("pg-holding"); s=d["_sid"]
d["summary"]="Budaörsi takarító- és FM-cég (2016). Műszaki üzemeltetés, hóeltakarítás, takarítás robotokkal és szárazjeges tisztítással. Gyors, nyereséges növekedés: bevétel 4,17 → 5,53 → 6,25 Mrd Ft (2023–2025), adózott eredmény 2025-ben 490 M Ft, létszám 560 → 664 fő. Igazgatóság: Kovács Lajos József, Balogh Zsoltné Kiss Ágnes Virág, Balogh Levente."
d["financials"]["extra2025"]=[{"label":"Bevételnövekedés 2023–2025","value":"+50%","src":s,"year":2025},{"label":"Nettó eredményhányad","value":"7,8%","src":s,"year":2025}]
sc(d,3,1,"Erős növekedés, 8% körüli marzs, AA− minősítés, saját tőke 1,07 Mrd Ft."); d["priority"]="magas"
d["forJob"]="664 fős, gyorsan növő takarító-FM cég (+50% két év alatt) – a szervezet mérete és üteme nagyon közel áll ahhoz, amit vezettél (150–400 fő, 3–6 Mrd Ft). Operatív igazgatói/COO szerep reális lehet."
d["overall"]="Alacsony–közepes kockázat, erős, nyereséges növekedés."
S(d)

d=L("future-fm"); s=d["_sid"]
d["summary"]="100%-ban magyar FM-csoport. A Future FM Zrt. 6 fővel 11,4 Mrd Ft bevételt ér el (2025; 2024: 11,9 Mrd Ft), adózott eredménye 622 M Ft – a szerződéseket ő köti, a munkát alvállalkozók és leányok végzik. A repülőtéri ág, az Airport Facility Management Kft. a Budapest Airport és a Future Airport Holding közös cége: 5,4 Mrd Ft bevétel, 107 fő. Igazgatóság: Klucsik Zoltán, Borné Takács Katalin, dr. Jerebákné Surányi Zita. 2026-ban kisebbségi tulajdonos lett a Sziget Zrt.-ben."
d["group"]["related"]=[{"name":"Airport Facility Management Kft.","regNo":"01-09-911822","seat":"1185 Budapest, BUD Nemzetközi Repülőtér","status":"Tulajdonosok: Budapest Airport Zrt. és Future Airport Holding Kft.","detail":"Bevétel 4,02 → 4,89 → 5,40 Mrd Ft (2023–2025), adózott eredmény 2025: 160 M Ft, 107 fő. Ügyvezetők: Kuti Zsolt, Mikó Zoltán Pál.","src":"s8"},
 {"name":"Future Airport Holding Kft.","regNo":"01-09-350067","seat":"1148 Budapest, Fogarasi út 5.","status":"Tulajdonos: Future FM Zrt.","detail":"Holding; osztalékbevétel 2025: 150 M Ft. Ügyvezetők: Mikó Zoltán Pál, Borné Takács Katalin.","src":"s9"}]
d["sources"]["s8"]={"title":"CompanyWall – Airport Facility Management Kft.","url":"https://www.companywall.hu/v%C3%A1llalat/airport-facility-management-kft/MM9atdHY"}
d["sources"]["s9"]={"title":"CompanyWall – Future Airport Holding Kft.","url":"https://www.companywall.hu/v%C3%A1llalat/future-airport-holding-kft/MMFDKoXq"}
d["financials"]["extra2025"]=[{"label":"Airport Facility Management Kft. bevétele","value":"5 398 M Ft, 107 fő","src":"s8","year":2025},{"label":"Future FM Zrt. befektetett eszközei","value":"2 753 M Ft (részesedések)","src":s,"year":2025}]
d["state"]["summary"]="Közvetett állami/infrastruktúra-kitettség: a repülőtéri ág a Budapest Airport közös vállalata (a BA 2024 óta többségében állami tulajdonú – ezt itt nem ellenőriztem)."
sc(d,0,3,"Jelentős repülőtéri bevétel a Budapest Airporttal közös cégen keresztül."); sc(d,3,2,"Nyereséges, tőke 1,26 Mrd Ft; a 6 fős Zrt. alvállalkozói modellje kockázatos lehet.")
d["people"]=[p for p in d["people"] if p["name"]!="Mikó Zoltán"]+[{"name":"Mikó Zoltán Pál","role":"Ügyvezető (Airport FM, Future Airport Holding); korábban vezérigazgató","note":"","src":["s8","s2"]}]
d["priority"]="magas"; d["forJob"]="11 Mrd Ft-os csoport, kis menedzsmenttel és repülőtéri műszaki üzemeltetéssel – műszaki/operatív igazgatói szerep illhet. Mikó Zoltán Pál a kulcsszemély."
S(d)

d=L("pgn"); s=d["_sid"]
d["summary"]="2023-ban alapított budapesti–debreceni FM- és generálkivitelező cég, két alapító-tulajdonossal (Gyarmati Norbert, Pethő Gergő János, mindketten ügyvezetők). Robbanásszerű növekedés: bevétel 37 M → 561 M → 1,15 Mrd Ft (2023–2025), adózott eredmény 2025-ben 376 M Ft (33%), létszám 5 → 15 → 34 fő. Referenciák: TEVA, BMW Debrecen, Fenstherm Kontakt, Szinvapark."
d["financials"]["extra2025"]=[{"label":"Nettó eredményhányad","value":"33%","src":s,"year":2025},{"label":"Létszám (honlap)","value":"40+","src":"s1","year":2026}]
sc(d,3,2,"Nagyon nyereséges, de 3 éves cég."); sc(d,4,2,"Két alapító-tulajdonos, akik vezetik is.")
S(d)

d=L("ses"); s=d["_sid"]
d["summary"]="A SPAR Austria csoport bevásárlóközpont-cége. A magyar jogi személy a SES Magyarország Kft. (Bicske, SPAR út 1.), tulajdonosa a Partig Beteiligungs- und Vermögensverwaltungs GmbH. 2025-ben 1,67 Mrd Ft bevétel, 436 M Ft adózott eredmény (2024: −197 M Ft), 16 fő; 8,8 Mrd Ft befektetett eszköz (S-PARK Kaposvár). Ügyvezetők: Christoph Andexlinger, dr. Johannes Köth, Schönhauer Andrea, Rudolf Alexander Eck. A nyíregyházi KORZÓ center managere; a KORZÓ-t 2026 májusában a TriGranit és a DRFG vette meg."
d["basics"].update(fullName="SES Magyarország Kft.",shortName="SES Magyarország Kft.",seat="2060 Bicske, SPAR út 1.",activity="6820 Saját tulajdonú, bérelt ingatlan bérbeadása, üzemeltetése")
d["people"]=[p for p in d["people"] if "Schönhauer" not in p["name"]]
S(d)

d=L("millenia"); s=d["_sid"]
d["summary"]="2005-ben alapított budapesti építményüzemeltető. Bevétel 1,74 → 1,99 → 2,31 Mrd Ft (2023–2025), adózott eredmény 2025-ben 108 M Ft, létszám 73 → 87 fő. Igazgatóság: Balogh Tibor, dr. Pataki Szabolcs, Halasi Csaba István, Barna Andrea Nikolett, Papp Dóra. A tulajdonos (Zrt.) nem látható."
S(d)

d=L("factory-fm"); s=d["_sid"]
d["summary"]="2021-ben alapított Pest megyei cég (építés/FM), a Cseh család (Cseh Ádám, Cseh Bálint) tulajdonában, ügyvezető Cseh Bálint. Bevétel 511 → 597 → 528 M Ft (2023–2025), eredmény 2025-ben 81 M Ft (2024: 196 M Ft), létszám 21 → 35 fő."
S(d)

d=L("vectigal"); s=d["_sid"]
d["summary"]="2009-ben alapított ipari karbantartó (TEÁOR 3319), egyszemélyes tulajdonos-ügyvezetővel (Kovács Ákos). Bevétel 2,47 → 2,81 → 2,23 Mrd Ft (2023–2025), eredmény 2025-ben 34 M Ft, 55 fő. Alacsony marzs, 2025-ben 21%-os bevételcsökkenés."
sc(d,3,3,"Alacsony marzs (1,5%), 2025-ben −21% bevétel."); sc(d,4,2,"Egyszemélyes tulajdon, A+ minősítés.")
S(d)

d=L("graphisoft-park"); s=d["_sid"]
d["summary"]="A Graphisoft Park SE 100%-os üzemeltető leánya (2008). Bevétel 2,91 → 3,06 → 3,20 Mrd Ft (2023–2025), zömmel továbbszámlázott üzemeltetési költség; eredmény nulla körüli (2025: 16 M Ft), 13 fő. Ügyvezetők: Bognár Tünde, Gilincsek Péter."
S(d)

d=L("pannon-facility"); s=d["_sid"]
d["summary"]="A VIDEOTON HOLDING Zrt. 100%-os ingatlanüzemeltető leánya Székesfehérváron (1994). Bevétel 600 → 643 → 683 M Ft (2023–2025), adózott eredmény 2025-ben 118 M Ft (17%), stabil 28 fő. Ügyvezető: Badacsonyi Gyula. BIM-alapú létesítmény-információs rendszer, 140 000 m²."
S(d)

for cid in ["ceefm","nnzzs","deko"]:
    d=L(cid); S(d)
print("ok")
