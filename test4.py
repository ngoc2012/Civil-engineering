# -*- coding: utf-8 -*-
def distance(p1, p2):
    return pow(pow(p1['x']-p2['x'], 2) + pow(p1['y']-p2['y'], 2), 0.5)

from readCsv import readCsvList
solli = readCsvList("C:/Users/mnnguyen/Desktop/Projets/Akwaba1/nouvelles DDC/3.csv", startLine=2)
#print(solli)
txt = ""
for s in solli:
    if s['type'] == 'CIRCLE':
        print(s)
        for s1 in solli:
            #print(distance(s, s1))
            if (s1['type'] == 'TEXT') & (distance(s, s1) < 1.0):
                s['value'] = s1['value']
                print(s1)
        txt += s['value'] + "," + str(s['x']) + "," + str(s['y']) + "\n"
        

fTex = open("C:/Users/mnnguyen/Desktop/Projets/Akwaba1/nouvelles DDC/out.csv", "w", encoding='utf-8')
fTex.write(txt)
