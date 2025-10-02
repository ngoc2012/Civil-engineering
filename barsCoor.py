# -*- coding: utf-8 -*-

def getDxf(filename):
    # * ==========================================================
	print("\r Reading file dxf : " + filename)
	data = {}
	if os.path.isfile(filename):
		extension = filename.split('.')[-1]
		# * ==========================================================
		# TODO: Get edges from dxf files
		if extension == "dxf":
			from getEdgesDXF import getEdgesDXFcircle
			edgeListe = getEdgesDXFcircle(0.01, filename, "0.PM.PAROI.APPUI".split('.'), "LINE.LWPOLYLINE.ARC.CIRCLE".split('.'))
			print("Nombre de circles :", len(edgeListe))
			return edgeListe
		else:
			print("Extension inconnue")
	else:
		print("File " + filename + " does not exist")

if __name__ == "__main__":
	
	import os
	from importJson import importJson
	import sys

	folder = sys.argv[1]
	filename = sys.argv[1] + "/" + sys.argv[2]
	edgeListe = getDxf(filename)

	elementsFile = sys.argv[1] + "/" + sys.argv[3]

	# Elements
	txt = ""
	for ele in edgeListe:
		txt += str(ele['x']) + "," + str(ele['y']) + "\n"

	with open(elementsFile,'w', encoding='utf-8') as f:
		f.write(txt)
