import sys; sys.path.insert(0, "tools")
from _helpers import company, v, save
GAP = "A CompanyWall regisztrációs falat tett fel, ezért most csak a Nemzeti Cégtár és az OPTEN egyéves adatai vannak meg. A 2023–2025-ös sorokat a CompanyWall-belépés után pótolom."
NCT = lambda slug: f"https://www.nemzeticegtar.hu/{slug}.html"
def nojobs(c): return c

# PG-HOLDING
save(company("pg-holding", name="PG-HOLDING Zrt.", segment="Takarítás, zöldterület, műszaki üzemeltetés", city="Budaörs",
 summary="Budaörsi székhelyű takarító és FM-cég (2016). Műszaki üzemeltetést, hóeltakarítást és takarítást végez, takarítórobotokkal és szárazjeges tisztítással is. Kb. 600–650 fős létszám, 2024-ben kb. 14 M USD (kb. 5 Mrd Ft) árbevétel.",
 basics={"fullName":"PG-HOLDING Zrt.","shortName":"PG-HOLDING Zrt.","regNo":"nem ellenőrzött","taxNo":"nem ellenőrzött","seat":"2040 Budaörs, Gyár utca 2.","activity":"Takarítás (janitorial services)","founded":"2016. 06. 30.","capital":"nem ismert","formerNames":[],"rating":"nem ismert","src":["s1"]},
 group={"ownerChain":[],"related":[],"facts":[],"note":"A tulajdonosokat nem tudtam lekérni."},
 fin={2023:{"headcount":v(590,"s1",note="EMIS, 2023")},2024:{"headcount":v(653,"s2",note="companydata.com (Cégbíróság-adat)")}},
 extra=[{"label":"Árbevétel (companydata.com)","value":"14,1 M USD, kb. 5 Mrd Ft","src":"s2","year":2024}], gaps=GAP,
 contact={"phone":"nem ismert","email":"nem ismert","web":"http://www.pg-holding.hu","career":"http://www.pg-holding.hu","linkedin":"","src":"s1"},
 sites=[{"city":"Budaörs","address":"Gyár utca 2."}], services=["Műszaki üzemeltetés","Takarítás (robotokkal, szárazjéggel is)","Hóeltakarítás","Zöldterület-kezelés"],
 state={"summary":"Nem vizsgáltam.","publicShare":{"value":"Nem ismert.","src":"s1","check":"egy forrás"},"procurements":[],"subsidies":[],"financing":[]},
 political={"summary":"Nem vizsgáltam, a tulajdonos nincs azonosítva.","items":[],"proceedings":[],"policy":[]},
 rating={"value":"Nem ismert.","src":[]},
 scores=[(2,"Nem ismert, takarítási piacon jellemzően vegyes."),(2,"Nincs adat."),(2,"Nincs adat."),(3,"Pénzügyi adat csak becslés."),(3,"A tulajdonos nem ismert."),(2,"Takarítás-túlsúly.")],
 overall="Kevés adat. Előzetes kép: közepes méretű takarító-FM cég.", forJob="600 fölötti létszámú takarító-FM cég: operatív vezetői szerep illhet hozzád, ha a műszaki üzemeltetés is erős.",
 checks=[{"item":"Cég azonosítása","result":"egy forrás","detail":"EMIS és companydata.com. A pénzügyi adatok és a tulajdonos nincsenek ellenőrizve."}],
 sources={"s1":{"title":"EMIS – PG-HOLDING Zrt.","url":"https://www.emis.cn/php/company-profile/HU/PG-HOLDING_Zrt_en_8906272.html"},
          "s2":{"title":"companydata.com – Top cleaning businesses in Hungary","url":"https://companydata.com/hungary/cleaning-companies-hungary/"}}))

# FACTORY FM
save(company("factory-fm", name="Factory Facility Management Kft.", segment="FM / építés", city="Csomád",
 summary="2021-ben alapított, kisebb Pest megyei cég, 20–49 fővel. Főtevékenysége építés (TEÁOR 4100). 2025-ös nettó árbevétele 515 M Ft, adózott eredménye 50–100 M Ft. Ügyvezető: Cseh Bálint.",
 basics={"fullName":"Factory Facility Management Kft.","shortName":"Factory FM Kft.","regNo":"13-09-217339","taxNo":"27548899-2-13","seat":"2161 Csomád, Kossuth Lajos út 103.","activity":"4100 Lakó- és nem lakóépület építése","founded":"2021","capital":"3–5 M Ft","formerNames":[],"rating":"nem ismert","src":["s1","s2"]},
 group={"ownerChain":[],"related":[],"facts":[],"note":"A tulajdonos nincs ellenőrizve."},
 fin={2025:{"revenue":v(514888,"s1"),"basis":"egyedi (Nemzeti Cégtár, nettó árbevétel)"}}, gaps=GAP,
 extra=[{"label":"Adózott eredmény","value":"50–100 M Ft (sáv)","src":"s1","year":2025},{"label":"Létszám","value":"20–49 fő (sáv)","src":"s1","year":2025}],
 people=[{"name":"Cseh Bálint","role":"Ügyvezető","note":"","src":"s1"}],
 contact={"phone":"nem ismert","email":"nem ismert","web":"","career":"","linkedin":"","src":"s1"},
 state={"summary":"Nem vizsgáltam.","publicShare":{"value":"Nem ismert.","src":"s1","check":"egy forrás"},"procurements":[],"subsidies":[],"financing":[]},
 political={"summary":"Nem vizsgáltam.","items":[],"proceedings":[],"policy":[]}, rating={"value":"Nem ismert.","src":[]},
 scores=[(2,"Nincs adat."),(1,"Nincs utaló jel."),(1,"Nincs adat."),(2,"Nyereséges, kis cég."),(3,"Tulajdonos nem ismert."),(3,"Kis cég, valószínűleg kevés ügyfél.")],
 overall="Kis cég, vezetői szerephez valószínűleg kicsi.", forJob="Kis létszám, ezért csak akkor érdekes, ha nő, vagy ha az azonosítás nem ez a cég.",
 checks=[{"item":"Azonosítás","result":"egy forrás","detail":"Az OPTEN-találat neve egyezik, de a „Factory FM” más céget is jelenthet. Erősítsd meg."}],
 sources={"s1":{"title":"Nemzeti Cégtár – Factory Facility Management Kft.","url":NCT("factory-facility-management-kft-e11035442")},
          "s2":{"title":"OPTEN – Factory Facility Management Kft.","url":"https://webshop.opten.hu/factory-facility-management-kft-e11035442.html"}}))

# MILLENIA
save(company("millenia", name="Millenia Létesítmény-üzemeltető Zrt.", segment="Létesítményüzemeltetés", city="Budapest",
 summary="2005-ben alapított budapesti építményüzemeltető (TEÁOR 8110). 2025-ös nettó árbevétele 2,28 Mrd Ft, adózott eredménye 100–200 M Ft, létszáma 50–99 fő. Igazgatóság/vezetők: Barna Andrea Nikolett, dr. Pataki Szabolcs, Halasi Csaba István, Papp Dóra.",
 basics={"fullName":"Millenia Létesítmény-üzemeltető Zrt.","shortName":"Millenia Zrt.","regNo":"nem ellenőrzött","taxNo":"13625036-2-43","seat":"1112 Budapest, Brassó utca 64.","activity":"8110 Építményüzemeltetés","founded":"2005","capital":"50–100 M Ft","formerNames":[],"rating":"nem ismert","src":["s1"]},
 group={"ownerChain":[],"related":[],"facts":[],"note":"Tulajdonos nincs ellenőrizve."},
 fin={2025:{"revenue":v(2284346,"s1"),"basis":"egyedi (Nemzeti Cégtár, nettó árbevétel)"}}, gaps=GAP,
 extra=[{"label":"Adózott eredmény","value":"100–200 M Ft (sáv)","src":"s1","year":2025},{"label":"Létszám","value":"50–99 fő (sáv)","src":"s1","year":2025}],
 people=[{"name":n,"role":"Cégjegyzésre jogosult / igazgatósági tag","note":"","src":"s1"} for n in ["Barna Andrea Nikolett","Dr. Pataki Szabolcs","Halasi Csaba István","Papp Dóra"]],
 contact={"phone":"nem ismert","email":"nem ismert","web":"","career":"","linkedin":"","src":"s1"},
 state={"summary":"Nem vizsgáltam.","publicShare":{"value":"Nem ismert.","src":"s1","check":"egy forrás"},"procurements":[],"subsidies":[],"financing":[]},
 political={"summary":"Nem vizsgáltam.","items":[],"proceedings":[],"policy":[]}, rating={"value":"Nem ismert.","src":[]},
 scores=[(2,"Nincs adat."),(1,"Nincs utaló jel."),(1,"Nincs adat."),(2,"Jó, 5–9%-os nettó marzs (sávból)."),(3,"Tulajdonos nem ismert."),(2,"Nincs adat.")],
 overall="Nyereséges, közepes építményüzemeltető.", forJob="Tiszta üzemeltető profil 2,3 Mrd Ft-tal: hasonló méretű, mint amit vezettél. Ügyvezetői vagy operatív igazgatói szerep reális.",
 checks=[{"item":"Pénzügyek és vezetők","result":"egy forrás","detail":"Nemzeti Cégtár, csak 2025, eredmény és létszám sávban."}],
 sources={"s1":{"title":"Nemzeti Cégtár – Millenia Zrt.","url":NCT("millenia-zrt-e10481419")}}, priority="magas"))

# FUTURE FM
save(company("future-fm", name="Future FM Zrt. (csoport)", segment="FM, takarítás, vagyonvédelem", city="Budapest",
 summary="100%-ban magyar tulajdonú, több mint 30 éve működő FM-csoport. Takarítás, kertészet, vagyonvédelem, catering, flottakezelés; 2015 óta a Budapest Airport földi kiszolgálási létesítményeinek műszaki üzemeltetése. A Future FM Zrt. maga holdingszerű (kb. 8 fő), a működés leányokban (pl. Airport Facility Management Kft.) zajlik. 2026-ban kisebbségi tulajdonos lett a Sziget Zrt.-ben.",
 basics={"fullName":"Future FM Létesítménygazdálkodási Zrt.","shortName":"Future FM Zrt.","regNo":"nem ellenőrzött","taxNo":"nem ellenőrzött","seat":"1148 Budapest, Fogarasi út 5. 1. em. 1.","activity":"Egyéb üzleti támogató szolgáltatás","founded":"1999. 12. 09.","capital":"nem ismert","formerNames":[],"rating":"nem ismert","src":["s1"]},
 group={"ownerChain":[{"name":"Magyar magánszemélyek (név szerint nincs ellenőrizve)","role":"100% magyar tulajdon a cég közlése szerint","src":"s2"}],
  "related":[{"name":"Airport Facility Management Kft.","regNo":"","seat":"1185 Budapest, BUD Nemzetközi Repülőtér","status":"Csoporttag (future-fm domain)","detail":"Kb. 12,4 M USD árbevétel, 113 fő (companydata.com). Ügyvezető: Kuti Zsolt (D&B).","src":["s3","s4"]}],
  "facts":[{"label":"Sziget-részesedés","value":"2026-ban kisebbségi tulajdonos lett a Sziget Kulturális Menedzser Iroda Zrt.-ben","src":"s5"}],"note":""},
 fin={2024:{"headcount":v(8,"s1",note="csak a Future FM Zrt., a csoport nélkül")}}, gaps=GAP,
 people=[{"name":"Mikó Zoltán","role":"Vezérigazgató (2023-as interjú)","note":"","src":"s2"},{"name":"Borné Takács Katalin","role":"Vezető (D&B)","note":"","src":"s6"}],
 contact={"phone":"nem ismert","email":"nem ismert","web":"http://www.future-fm.hu","career":"http://www.future-fm.hu","linkedin":"","src":"s1"},
 references=[{"client":"Budapest Airport","scope":"Földi kiszolgálási létesítmények műszaki üzemeltetése (2015-től)","basis":"BÉT50-cikk","src":"s7"}],
 services=["Takarítás","Kertészet","Vagyonvédelem","Catering","Dokumentumkezelés","Flottakezelés","Műszaki üzemeltetés"],
 state={"summary":"Nem vizsgáltam részletesen.","publicShare":{"value":"Nem ismert.","src":"s1","check":"egy forrás"},"procurements":[],"subsidies":[],"financing":[]},
 political={"summary":"Dokumentált politikai kapcsolatot nem találtam. A Sziget-részesedés üzleti tény.","items":[],"proceedings":[],"policy":[]}, rating={"value":"Nem ismert.","src":[]},
 scores=[(2,"Repülőtéri és vállalati ügyfelek."),(1,"Nincs utaló jel."),(1,"Nincs adat."),(2,"Tőkeerős (befektet a Szigetbe)."),(2,"Stabil magyar családi/alapítói tulajdon."),(3,"Repülőtéri koncentráció.")],
 overall="Közepes méretű magyar FM-csoport, kevés nyilvános adattal.", forJob="Repülőtéri műszaki üzemeltetés + soft FM: a csoportszintű vezetői szerep illhet. A csoport cégeit a CompanyWall-belépés után összesítem.",
 checks=[{"item":"Csoportszerkezet","result":"egy forrás","detail":"Az Airport Facility Management Kft. kapcsolódása a future-fm domainből látszik (companydata.com), nincs cégjegyzékből ellenőrizve."}],
 sources={"s1":{"title":"EMIS – Future FM Zrt.","url":"https://www.emis.cn/php/company-profile/HU/Future_FM_Zrt_en_2420175.html"},
  "s2":{"title":"Diplomacy & Trade: Future FM, the Solution Provider (2023)","url":"https://dteurope.com/?p=59698"},
  "s3":{"title":"companydata.com – cleaning companies Hungary","url":"https://companydata.com/hungary/cleaning-companies-hungary/"},
  "s4":{"title":"D&B – Airport Facility Management Kft.","url":"https://www.dnb.com/business-directory/company-profiles.airport_facility_management_korlátolt_felelősségű_társaság.cb28698d576dffcb6451b5868bcf694a.html"},
  "s5":{"title":"HVG: megint milliárdokat bukott a Sziget mögött álló cég (2026)","url":"https://hvg.hu/kkv/20260528_sziget-fesztival-gerendai-karoly-ceges-beszamolo"},
  "s6":{"title":"D&B – Future FM Zrt.","url":"https://www.dnb.com/business-directory/company-profiles.future_fm_létesítménygazdálkodási_zártkörűen_működő_részvénytársaság.52d86cc950a47e9d548f01f085feedcc.html"},
  "s7":{"title":"BÉT50: A clean business – Future FM (2017)","url":"https://bet.hu/Kibocsatok/bet50/2017/BET50-vallalatok-2017/Tiszta-uzlet-Future-FM-Zrt/$acpid0x114030x13?lang=en"}}))

# STRABAG
save(company("strabag", name="STRABAG (Magyarország)", segment="Építőipar – csak üzemeltetés érdekes", city="Budapest", priority="alacsony",
 summary="A STRABAG Magyarországon építőipari cégekkel van jelen (STRABAG Általános Építő Kft., STRABAG Építőipari Zrt. stb.). FM-ága, a STRABAG Property and Facility Services Zrt. 2019-ben a WING-hez került, ma NEO Property Services Zrt. A STRABAG PFS 2026-ban Németországban, Ausztriában, Csehországban, Szlovákiában, Lengyelországban és Romániában működik, Magyarországon nem.",
 basics={"fullName":"STRABAG-csoport magyar cégei","shortName":"STRABAG","regNo":"több cég","taxNo":"","seat":"1117 Budapest, Gábor Dénes u. (csoportközpont)","activity":"Építőipar","founded":"","capital":"","formerNames":[],"rating":"","src":["s1"]},
 group={"ownerChain":[{"name":"STRABAG SE (Ausztria)","role":"Anyavállalat","src":"s2"}],
  "related":[{"name":"NEO Property Services Zrt.","regNo":"01-10-045154","seat":"","status":"Volt STRABAG PFS Zrt., 2019-ben eladva","detail":"Lásd a NEO adatlapját.","src":"s3"}],
  "facts":[{"label":"STRABAG PFS országai (2026)","value":"DE, AT, CZ, SK, PL (+ RO akvizíció 2026)","src":["s2","s4"]}],"note":"Ha a STRABAG saját magyar ingatlanjainak üzemeltetése érdekel, azt a NEO vagy belső szervezet végezheti, ez nincs ellenőrizve."},
 gaps="Építőipari cégek pénzügyeit nem gyűjtöttem, mert csak az üzemeltetés érdekes.",
 contact={"phone":"","email":"","web":"https://www.strabag.hu","career":"https://www.strabag.hu","linkedin":"","src":"s1"},
 state={"summary":"Az építőipari cégek jelentős állami megrendelő-állománnyal dolgoznak, ezt üzemeltetési szempontból nem vizsgáltam.","publicShare":{"value":"Nem vizsgált.","src":"s1","check":"egy forrás"},"procurements":[],"subsidies":[],"financing":[]},
 political={"summary":"Nem vizsgáltam.","items":[],"proceedings":[],"policy":[]}, rating={"value":"","src":[]},
 scores=[(3,"Építőiparban magas állami arány (nem vizsgált)."),(2,"Nem vizsgált."),(3,"Állami beruházások felülvizsgálata érintheti."),(1,"Nagy nemzetközi csoport."),(1,"Tőzsdei anyacég."),(3,"Építőipari ciklus.")],
 overall="FM-szempontból Magyarországon a NEO az utódcég.", forJob="FM-szerep a STRABAG-nál Magyarországon jelenleg nincs; a NEO a releváns cég. Ha a STRABAG PFS visszalépne a magyar piacra (régiós terjeszkedés: RO 2026), az lehetőség lehet.",
 checks=[{"item":"STRABAG PFS magyar jelenléte","result":"ellenőrzött","detail":"A STRABAG PFS csoportoldala nem listáz magyar céget, a NEO elődje a STRABAG PFS Zrt. volt."}],
 sources={"s1":{"title":"OPTEN – STRABAG cégek keresése","url":"https://webshop.opten.hu/strabag-altalanos-epito-kft-e10424557.html"},
  "s2":{"title":"STRABAG PFS – Our group of companies","url":"https://www.strabag-pfs.com/en/about-us/our-group-of-companies"},
  "s3":{"title":"Property Forum: Wing buys property management company (2019)","url":"https://www.property-forum.eu/news/wing-buys-property-management-company/3935"},
  "s4":{"title":"Property Forum: STRABAG PFS acquires Brenneka to enter Romania (2026)","url":"https://www.property-forum.eu/news/tag/building-services"}}))

# VECTIGAL
save(company("vectigal", name="VECTIGAL Service Kft.", segment="Ipari karbantartás", city="Budapest",
 summary="2009-ben alapított budapesti (XX. ker.) ipari eszköz-karbantartó cég (TEÁOR 3319). 2025-ös nettó árbevétele 2,22 Mrd Ft, adózott eredménye 20–50 M Ft, létszáma 50–99 fő. Ügyvezetők: Kovács Ákos, Kovács István Péter.",
 basics={"fullName":"VECTIGAL Service Kft.","shortName":"Vectigal Service Kft.","regNo":"01-09-919624","taxNo":"14782659-2-43","seat":"1202 Budapest, Vécsey utca 31.","activity":"3319 Egyéb ipari eszköz javítása, karbantartása","founded":"2009","capital":"3–5 M Ft","formerNames":[],"rating":"nem ismert","src":["s1"]},
 group={"ownerChain":[],"related":[],"facts":[],"note":"Tulajdonos nincs ellenőrizve."},
 fin={2025:{"revenue":v(2222289,"s1"),"basis":"egyedi (Nemzeti Cégtár, nettó árbevétel)"}}, gaps=GAP,
 extra=[{"label":"Adózott eredmény","value":"20–50 M Ft (sáv)","src":"s1","year":2025},{"label":"Létszám","value":"50–99 fő (sáv)","src":"s1","year":2025}],
 people=[{"name":"Kovács Ákos","role":"Ügyvezető","note":"","src":"s1"},{"name":"Kovács István Péter","role":"Ügyvezető","note":"","src":"s1"}],
 contact={"phone":"nem ismert","email":"nem ismert","web":"","career":"","linkedin":"","src":"s1"},
 state={"summary":"Nem vizsgáltam.","publicShare":{"value":"Nem ismert.","src":"s1","check":"egy forrás"},"procurements":[],"subsidies":[],"financing":[]},
 political={"summary":"Nem vizsgáltam.","items":[],"proceedings":[],"policy":[]}, rating={"value":"Nem ismert.","src":[]},
 scores=[(2,"Nincs adat."),(1,"Nincs utaló jel."),(1,"Nincs adat."),(2,"Nyereséges, alacsony marzs."),(3,"Családi (Kovács) vezetés, tulajdon nem ellenőrizve."),(3,"Ipari ügyfelek, valószínűleg koncentrált.")],
 overall="Ipari karbantartó, alacsony politikai kockázat.", forJob="Ipari műszaki karbantartás – a BMW/Bosch gyári tapasztalatodhoz illik. Családi cégnél a vezetői szerep a tulajdonosok szándékán múlik.",
 checks=[{"item":"Azonosítás","result":"egy forrás","detail":"Több „Vectigal” nevű cég van; ez az ipari karbantartó. Erősítsd meg, hogy erre gondoltál."}],
 sources={"s1":{"title":"Nemzeti Cégtár – VECTIGAL Service Kft.","url":NCT("vectigal-service-kft-e10415427")}}))

# GRAPHISOFT PARK
save(company("graphisoft-park", name="Graphisoft Park Services Kft.", segment="Ingatlanüzemeltetés – csak üzemeltetés érdekes", city="Budapest",
 summary="A Graphisoft Park (Óbuda) üzemeltető cége, 2008 óta. 2025-ös nettó árbevétele 3,18 Mrd Ft (zömmel továbbszámlázott üzemeltetési költség), adózott eredménye 10–20 M Ft, létszáma 10–19 fő. Ügyvezetők: Bognár Tünde, Gilincsek Péter.",
 basics={"fullName":"Graphisoft Park Services Ingatlanüzemeltető és Szolgáltató Kft.","shortName":"Graphisoft Park Services Kft.","regNo":"nem ellenőrzött","taxNo":"14518517-2-41","seat":"1031 Budapest, Záhony utca 7.","activity":"6820 Saját tulajdonú, bérelt ingatlan bérbeadása, üzemeltetése","founded":"2008","capital":"10–20 M Ft","formerNames":[],"rating":"nem ismert","src":["s1"]},
 group={"ownerChain":[{"name":"Graphisoft Park SE (BÉT)","role":"Valószínű anyavállalat (nincs ellenőrizve)","src":"s2"}],"related":[],"facts":[],"note":""},
 fin={2025:{"revenue":v(3180787,"s1"),"basis":"egyedi (Nemzeti Cégtár, nettó árbevétel)"}}, gaps=GAP,
 extra=[{"label":"Adózott eredmény","value":"10–20 M Ft (sáv)","src":"s1","year":2025},{"label":"Létszám","value":"10–19 fő (sáv)","src":"s1","year":2025}],
 people=[{"name":"Bognár Tünde","role":"Ügyvezető","note":"","src":"s1"},{"name":"Gilincsek Péter","role":"Ügyvezető","note":"","src":"s1"}],
 contact={"phone":"","email":"","web":"https://www.graphisoftpark.hu","career":"","linkedin":"","src":"s1"},
 state={"summary":"Nem vizsgáltam.","publicShare":{"value":"Nem ismert.","src":"s1","check":"egy forrás"},"procurements":[],"subsidies":[],"financing":[]},
 political={"summary":"Nem vizsgáltam.","items":[],"proceedings":[],"policy":[]}, rating={"value":"Nem ismert.","src":[]},
 scores=[(1,"Magánbérlők (tech-cégek, egyetem)."),(1,"Nincs utaló jel."),(1,"Nincs adat."),(1,"Tőzsdei anyavállalat."),(1,"Tőzsdei anyavállalat."),(3,"Egyetlen park.")],
 overall="Alacsony kockázat; kis, tulajdonosi oldali üzemeltető szervezet.", forJob="Tulajdonosi oldali üzemeltetésvezető vagy park-üzemeltetési igazgató szerep lehet. Kis csapat, de nagy, egyedi ingatlanegyüttes.",
 checks=[{"item":"Pénzügyek és vezetők","result":"egy forrás","detail":"Nemzeti Cégtár, csak 2025."}],
 sources={"s1":{"title":"Nemzeti Cégtár – Graphisoft Park Services Kft.","url":NCT("graphisoft-park-services-kft-e10405674")},
          "s2":{"title":"OPTEN – Graphisoft Park cégek","url":"https://webshop.opten.hu/graphisoft-park-se-e10493645.html"}}))
print("ok")
