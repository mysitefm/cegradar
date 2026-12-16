# CompanyWall "Teljes bevétel" / adózott eredmény / átlagos létszám, Ft; a felhasználó böngészőjéből olvasva 2026-12-04
G = {
 "PRIZMA FM Zrt. (holding)": dict(reg="01-10-046748", tax="22920872-2-41", rev=[18234490,2955152,2720521], np=[376233,1997811,2033296], hc=[1006,6,6], eq=[4537545,5265303,5799650]),
 "Prizma-Junior Zrt.":      dict(reg="01-10-143249", tax="10929764-2-43", rev=[8790858,9923969,9869018], np=[968247,867269,910533], hc=[434,387,335]),
 "Prizma FM Services Kft.": dict(reg="01-09-444085", tax="11457688-2-43", rev=[5217655,6445643,6054388], np=[110696,271823,414106], hc=[2,1,3]),
 "Prizma Food Kft.":        dict(reg="01-09-446253", tax="25447936-2-43", rev=[3343711,4100587,4582638], np=[21364,282950,354648], hc=[133,200,225]),
 "Prizma Cleaning Kft.":    dict(reg="01-09-445908", tax="25734825-2-43", rev=[1511402,1836134,1790092], np=[3835,42982,118538], hc=[246,259,196]),
 "Prizma Build Zrt.":       dict(reg="01-10-045340", tax="13613059-2-41", rev=[442362,1397940,1464252], np=[7176,312151,503532], hc=[3,2,3]),
 "Prizma Operate Kft.":     dict(reg="01-09-445598", tax="14432323-2-43", rev=[911715,1294755,1348912], np=[2860,36259,76639], hc=[98,125,120]),
 "Prizma Work Kft.":        dict(reg="01-09-445793", tax="13742887-2-43", rev=[850623,1130165,1314899], np=[6472,138496,136909], hc=[59,74,70]),
 "BBM Zrt.":                dict(reg="01-10-044755", tax="12839023-2-43", rev=[930973,756899,681710], np=[80179,-86075,-100153], hc=[84,64,47]),
 "Prizma Security Kft.":    dict(reg="01-09-445689", tax="12772771-2-43", rev=[187889,528151,599187], np=[7340,31336,33355], hc=[14,61,61]),
 "Prizma Flottakezelő Kft.":dict(reg="01-09-445623", tax="24215215-2-43", rev=[285357,384503,480040], np=[139,10655,38484], hc=[2,3,3]),
}
for i,y in enumerate([2023,2024,2025]):
    ops=[v for k,v in G.items() if "holding" not in k]
    print(y, "leányok bevétele M Ft:", round(sum(v["rev"][i] for v in ops)/1000), "| holdinggal:", round(sum(v["rev"][i] for v in G.values())/1000),
          "| leányok adózott eredménye:", round(sum(v["np"][i] for v in ops)/1000), "| létszám összesen:", sum(v["hc"][i] for v in G.values()))
