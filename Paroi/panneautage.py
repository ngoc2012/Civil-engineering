# -*- coding: utf-8 -*-

# * ========================== PROJET PAROI ===========================
def panneautage(projetParam, paroiParam, paroiName):
	import os
	folder = paroiParam['folder']

	data = dict()
	if paroiParam['type'] == "PMP":
		# * ========================== PANNEAU ===========================
		# TODO: Panneaux, cages, butons
		# * ==============================================================
		if paroiParam['dxfElements'] == "edges":
			# * ==========================================================
			# TODO:  ********************* EDGES *************************
			filename = folder + "/" +  paroiParam['coffrage']
			print("\r Reading file dxf : " + filename)
			if os.path.isfile(filename):
				# * ==========================================================
				# TODO: Get edges from dxf files
				from Paroi.Edge.getEdgesDXF import getEdgesDXF
				edgeListe1 = getEdgesDXF(paroiParam['LpanMin'], filename, paroiParam['dxfLayers'].split('.'), paroiParam['dxfEntities'].split('.'))
				edgeListe = edgeListe1
				from Core.Dict.getList import txt2List
				if "edgeOrderList" in paroiParam.keys():
					edgeOrderListe = txt2List(paroiParam["edgeOrderList"])
					# print(edgeOrderListe)
					edgeListe = [edgeListe1[i-1] for i in edgeOrderListe]
			else:
				print ("Error : File " + filename + " doesn't exist.")
				raise SystemExit(0)
			
			
			from Paroi.pm import paroimoule
			data = paroimoule(projetParam, paroiParam, paroiName, edgeListe)
	elif paroiParam['type'] == "PMC":
		from Paroi.pmc import paroimoulecirculaire
		data = paroimoulecirculaire(projetParam, paroiName)
		
	return data