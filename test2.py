# -*- coding: utf-8 -*-

from readCsv import readCsvList
profiles = readCsvList("C:/Users/mnnguyen/Documents/References/profiles.csv", startLine=2, keyLine=1, delimiter=",")

Cprofiles0 = []
for prof in profiles:
    if not isinstance(prof['h (mm)'], str):
        if (prof['Profils'][0] == "C") & (prof['h (mm)'] > 323):
            # print(prof)
            Cprofiles0.append(prof)

tw = [p['tw (mm)'] for p in Cprofiles0]
tw = list(set(tw))
# print(tw)
# print(sorted(tw))
Cprofiles = []
for tw0 in sorted(tw):
    Cprofiles1 = [p for p in Cprofiles0 if p['tw (mm)'] == tw0]
    h = [p['h (mm)'] for p in Cprofiles1]
    # print(sorted(h))
    for h0 in sorted(h):
        Cprofiles.append([p for p in Cprofiles1 if p['h (mm)'] == h0][0])


param0 = []
butonCsv = ','.join([key for key in Cprofiles[0].keys() if key not in param0]) + '\n'
for but in Cprofiles:
	butonCsv += ','.join([str(item) for key, item in but.items() if key not in param0]) + '\n'

with open("C:/Users/mnnguyen/Documents/References/profiles_C.csv", "w") as f:
	f.write(butonCsv)
print("File csv: %s created" % "C:/Users/mnnguyen/Documents/References/profiles_C.csv")