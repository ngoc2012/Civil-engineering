# -*- coding: utf-8 -*-

def distanceMini(filename):
    from readCsv import readCsvList
    # dispo = readCsvJson(pieuParam['folder'] + "/" + pieuParam['dispo'], startLine=2, keyLine=1, colkey=3, delimiter=",")
    # results = readCsvJson(pieuParam['folder'] + "/" + "results.csv", startLine=2, keyLine=1, colkey=1, delimiter=",")

    # impl = readCsvListList(filename, startLine=1, delimiter=",")
    impl = readCsvList(filename, startLine=2, keyLine=1, delimiter=",")

    # print(impl)

    def distance(p, p0):
        return pow(pow(p["x"] - p0["x"],2) + pow(p["y"] - p0["y"],2), 0.5)
        #return pow(pow(p[0] - p0[0],2) + pow(p[1] - p0[1],2), 0.5)

    distanceListe = []
    for i, p in enumerate(impl):
        distanceListe.append(min([distance(p, p0) for j, p0 in enumerate(impl) if i !=j]))
    
    return distanceListe

if __name__ == "__main__":
	
	import os
	from importJson import importJson
	import sys

	folder = sys.argv[1]
	filename = sys.argv[1] + "/" + sys.argv[2]
	distanceListe = distanceMini(filename)

	outputFileName = sys.argv[1] + "/" + sys.argv[3]

	# Elements
	txt = ""
	for d in distanceListe:
		txt += str(d) + "\n"

	with open(outputFileName,'w', encoding='utf-8') as f:
		f.write(txt)

	print("File " + outputFileName + " created")
