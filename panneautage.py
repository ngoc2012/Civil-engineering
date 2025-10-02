# -*- coding: utf-8 -*-

def panneautage(param, paroiParam, edgeListe):
	
	# * ========================== PROJET PAROI ===========================
	# for i, edge in enumerate(edgeListe):
	# 	print(i, edge[0].x, edge[0].y, edge[1].x, edge[1].y)
	# * ========================== LISTE DES PROJETS ===========================
	from Paroi.Paroi.paroi import paroi
	# paroi0 = paroi(paroiParam['paroi'])
	paroi0 = paroi(paroiParam)

	# from BA.Materiaux.beton import beton
	# beton1 = beton(projetParam['materiaux']['beton'])

	# * ==========================================================
	# TODO: Benne
	from Paroi.Panneau.benne import benne
	for ben in paroiParam['benneListJson']:
		# print(ben)
		paroi0.benneList.append(benne(ben)) 

	# * ==========================================================
	# TODO: Edges
	# TODO: offset
	# offsetValue = 0.0
	# offsetValue = paroiParam['paroi']['defaut']['implantation'] + paroiParam['paroi']['defaut']	['inclinaison']*(paroiParam['paroi']['ASpm'] - paroiParam['paroi']['radier']) + paroiParam	['paroi']['epaisseur']/2.0

	edges = []
	from Geometre.core import angleRotation
	from Geometre.point import point
	from Paroi.Box.box import box
	from Core.Dict.getList import txt2List


	for i, edge in enumerate(edgeListe):
		
		newEdge = box({
			'id': i+1,
			# 'ASpm': paroiParam['paroi']['ASpm'],
			# 'AIpm': paroiParam['paroi']['AIpm'],
			'start': point(edge[0]),
			'end': point(edge[1]),
			'rotZ': angleRotation(point(edge[0]), point(edge[1])),
		})
		
		# print(newEdge.id, (edge[0].x, edge[0].y), (edge[1].x, edge[1].y))
		for key, offsetValue in paroiParam['edgeOffset'].items():
			if newEdge.id in txt2List(key):
				newEdge.offsetAngle(offsetValue)
		edges.append(newEdge)
	
	for i, edge in enumerate(edgeListe):
		
		newEdge = box({
			'id': len(edgeListe) + i + 1,
			# 'ASpm': paroiParam['paroi']['ASpm'],
			# 'AIpm': paroiParam['paroi']['AIpm'],
			'start': point(edge[0]),
			'end': point(edge[1]),
			'rotZ': angleRotation(point(edge[0]), point(edge[1])),
		})
		
		# print(newEdge.id, (edge[0].x, edge[0].y), (edge[1].x, edge[1].y))
		for key, offsetValue in paroiParam['edgeOffset'].items():
			if newEdge.id in txt2List(key):
				newEdge.offsetAngle(offsetValue)
		edges.append(newEdge)

	LedgesTotal = 0.0
	for i, edge in enumerate(edges):
		edge.getLength()
		LedgesTotal += edge.length
		# print(edge.id)
		
	print("LedgesTotal = ", LedgesTotal*0.5)

	edges0 = []
	for e in paroiParam['edgeList']:
		# ii = 1
		# for i in txt2List(e["idList"]):
		# 	newEdge = box({
		# 		'id': i,
		# 		# 'ASpm': paroiParam['paroi']['ASpm'],
		# 		# 'AIpm': paroiParam['paroi']['AIpm'],
		# 		'start': point(edgeListe[i-1][0]),
		# 		'end': point(edgeListe[i-1][1]),
		# 		'rotZ': angleRotation(point(edgeListe[i-1][0]), point(edgeListe[i-1][1])),
		# 	})
		# 	newEdge.getLength()
		# 	ii += 1
		# edges0.append(newEdge)
		# print(txt2List(e["idList"]))
		edges0 += [e0 for e0 in edges if e0.id in txt2List(e["idList"])]

	paroi0.edgeList = edges0
	paroi0.childrenList = edges0

	# * ==========================================================
	# TODO:  ******************** PANNEAU ************************
	# TODO: Pré-dim la longueur des panneaux aux bouts start et end (par défaut)
	print("\rPanneaux................")
	from Paroi.Box.updateStartEnd import updateStartEnd
	from Paroi.Box.childrenUpdate import childrenUpdate
	from Paroi.Box.getChildStartEnd import getChildStartEnd
	from Paroi.Panneau.panneau import panneau
	defaultStartEndPan = paroiParam['defaultStartEndPan']
	from Core.evalObj import evalObj
	evalObj(paroiParam['defaultStartEndPan'], paroi0)

	for i, edge in enumerate(edges0):
		# print(edge.id, edge.length)
		getChildStartEnd(edge, [panneau(), panneau()])
		updateStartEnd(edge, paroiParam['defaultStartEndPan'])  

	# * ==========================================================
	# TODO: Personnaliser les panneaux aux bouts (start et end)
	# edgeList = paroiParam['edgeList']

	def replace(txt, termes):
		if type(txt) is str:
			for k, v in termes.items():
				txt = txt.replace(k, v)
		return txt

	def replaceEdge(edge, termes):
		edge['startChild']['length'] = replace(edge['startChild']['length'], termes)
		edge['startChild']['offsetValue'] = replace(edge['startChild']['offsetValue'], termes)
		edge['endChild']['length'] = replace(edge['endChild']['length'], termes)
		edge['endChild']['offsetValue'] = replace(edge['endChild']['offsetValue'], termes)
		return edge

	# edgeList = [e  if edge.id in txt2List(e["idList"])]
	eList = []
	for e in paroiParam['edgeList']:
		for i in txt2List(e["idList"]):
			termes = {"L": str(edges[i-1].length)}
			newEdge = {}
			newEdge['idList'] = str(i)
			newEdge['startChild'] = e['startChild']
			newEdge['endChild'] = e['endChild']
			newEdge = replaceEdge(newEdge, termes)
			eList.append(newEdge)

	# evalObj(paroiParam['edgeList'], paroi0, "idList") # Turn text to value
	# print(paroiParam['edgeList'])
	# childrenUpdate(paroi0, paroiParam['edgeList'])
	evalObj(eList, paroi0, "idList") # Turn text to value
	childrenUpdate(paroi0, eList)

	# * ==========================================================
	# TODO: Répartir les panneaux courants des edges
	from Paroi.Box.getChildCourant import getChildCourant
	from Paroi.Edge.getPanCourants import getPanCourants
	# print("edgeList :", paroiParam['edgeList'])
	for i, edge in enumerate(edges0):
		# print("edge.id = ", edge.id, edge.length)

		# edgeList = [e for e in paroiParam['edgeList'] if edge.id in txt2List(e["idList"])]
		edgeList = [e for e in eList if edge.id in txt2List(e["idList"])]
		# print(edgeList)
		# for i in ed
		edgeList0 = {}
		if len(edgeList) > 0:
			edgeList0 = edgeList[-1]

		# edgeList0 = paroiParam['edgeList'][i]
		# print(edgeList0)
		childrenList = getPanCourants(edge, paroi0.benneList[0], paroi0.LpanMin, edgeList0)
		for child in childrenList:
			pan = panneau()
			getChildCourant(edge, pan)
			pan.x = edge.startChild.end.x
			pan.y = edge.startChild.end.y
			pan.length = round(child['L'],3)
			# print(pan.length)
			pan.offset(child['off'])

	# * ==========================================================
	# TODO: Id (get panneauList), label, type des panneaux
	from Paroi.Panneau.setIdPanneaux import setIdPanneaux
	setIdPanneaux(paroi0.edgeList, paroi0.panneauList)

	# * ==========================================================
	# TODO: Id (get panneauList), label, type des panneaux
	from Paroi.Panneau.setLabelPanneaux import setLabelPanneaux
	from Paroi.Panneau.setTypePan import setTypePan
		
	# "list": [   {"startId": 1,  "endId": 1000, "startLabel": 1, "increment": 1},
	# 		],			# Panneaux à numeroter
	# "start": [],		# All start panneau doesn"t count except this list
	# "current": [],	# All current panneau count except this list
	# "end": [],		# All end panneau count except this list
	# setLabelPanneaux(paroi0.panneauList, paroiParam['listJoinPan'])
	from Core.Dict.getList import txt2List
	if 'label' in paroiParam.keys():
		print(paroiParam['label'])
		for label in paroiParam['label']:
			label0 = txt2List(label[1])
			# print(label, label0)
			for i, idi in enumerate(txt2List(label[0])):
				paroi0.panneauList[idi-1].label = label0[i]

	# prim (primaire), ferm (fermeture), bar (barrette),  cons (consécutif, par défaut), 
	# dispo (dispositif, pas de cage)
	# none (# aucun type, les cages seront placés jusqu"au bout du panneau)
	if 'typePan' in paroiParam.keys():
		setTypePan(paroi0.panneauList, paroiParam['typePan']) 
		
	# * ==========================================================
	# TODO: Get epaisseur et enrobage (par défaut)
	for pan in paroi0.panneauList:
		pan.coupe = paroiParam['coupeName']
	# for pan in paroi0.panneauList:
	# 	for l, c in paroiParam['coupePan'].items():
	# 		if pan.id in txt2List(l):
	# 			pan.coupe = c
		
	# * ==========================================================
	# TODO: Get epaisseur et enrobage (par défaut)
	for pan in paroi0.panneauList:
		# pan.enrobage = beton1.enrobage
		pan.enrobage = paroiParam['enrobage']
		
		# for key, offsetValue in paroiParam['edgeOffset'].items():
		# 	if newEdge.id in txt2List(key):
		# 		newEdge.offsetAngle(offsetValue)
		# pan.epaisseur = paroi0.epaisseur
		# print(pan.id, pan.coupe)
		# pan.epaisseur = projetParam['coupes'][pan.coupe]['epaisseur']
		pan.epaisseur = paroiParam['epaisseur']

	# * ==========================================================
	# TODO: Appliquer les longueurs spéciales
	# ? {'idList':	[36], 'length': 5.5}
	panLongSpec = paroiParam['panLongSpec']
	if (len(panLongSpec) > 0) & (paroiParam['dxfElements'] == "edges"):
		# * ==========================================================
		# TODO: Mettre à jour la longueur du panneau concerné
		parentList = []
		for val in panLongSpec:
			# * List of all elements with id in val['id']
			panneauList = [x for x in paroi0.panneauList if x.id in val['idList']]
			for pan in panneauList:
				# ? {'idList':	[36], 'length': 5.5},
				pan.length = val['length']
				parentList.append(pan.parent)
		
		# * ==========================================================
		# TODO: Mettre à jour les panneaux dans le même edge:
		for edge in parentList:
			L0 = 0.0
			for child in edge.childrenList:
				# * Longueur totale des "child" depuis le panneau "start"
				L0 += child.length
				child.x = edge.startChild.end.x
				child.y = edge.startChild.end.y
				child.offsetValue = L0 - child.length/2
				child.offset()  
		
	# * ==========================================================
	# TODO: Déplacer les panneaux
	# ? PP: perpendiculaire, P: parallèle
	panDep = paroiParam['panDep']
	if len(panDep) > 0:
		from Paroi.Box.deplacement import deplacement
		for val in panDep:
			# * List of all elements with id in val['id']
			panneauList = [x for x in paroi0.panneauList if x.id in txt2List(val['idList'])]
			for pan in panneauList:
				deplacement(pan, val)
		
	# for key, offsetValue in paroiParam['panOffset'].items():
	# 	panneauList = [x for x in paroi0.panneauList if x.id in txt2List(key)]
	# 	for pan in panneauList:
	# 		pan.offset(offsetValue)

	# * ==========================================================
	# TODO: CSV
	# from Core.Display.getTable import getTable
	# table = getTable(paroi0.panneauList, projetParam['panneauxTable'])
	# csvTxt = '\n'.join([','.join([str(col) for col in row]) for row in table])
	# filecsv = paroiParam['folder'] + '/' + paroiName + '_' + paroiParam['panneaux']
	# with open(filecsv, "w") as f:
	# 	f.write(csvTxt)
	# print("File csv: %s created" % filecsv)
		
	# print(csvTxt)
	# * ==========================================================
	# TODO:  ******************** CAGE ***************************
	# TODO: Pré-dim la longueur des cages aux bouts start et end (par défaut)
	print("\rCages.........................")
	from Paroi.Cage.cage import cage
	for pan in paroi0.panneauList:
		getChildStartEnd(pan, [cage(), cage()])
		updateStartEnd(pan, None)
	for pan in paroi0.panneauList:
		pan.checkStartEndContinu(paroi0.panneauList)    
		
	# * ==========================================================
	# TODO: Personnaliser les cages aux bouts (start et end)
	panList = paroiParam['panList']
	evalObj(panList, paroi0)
	for edge in edges:
		childrenUpdate(edge, panList)  

	# * ==========================================================
	# TODO: Répartir les cages courants
	from Paroi.Cage.getCagesCourants import getCagesCourants
	for pan in paroi0.panneauList:
		childrenList = getCagesCourants(pan, paroiParam['defaultStartEndCages'])
		for child in childrenList:
			cage0 = cage()
			getChildCourant(pan, cage0)
			cage0.x = pan.startChild.end.x
			cage0.y = pan.startChild.end.y
			cage0.length = round(child['L'],3)
			cage0.offset(child['off'])  
		
	# * ==========================================================
	# TODO: Id (get cageList), label des cages
	from Paroi.Cage.setIdCages import setIdCages
	from Paroi.Cage.setLabelCages import setLabelCages
	setIdCages(paroi0.panneauList, paroi0.cageList)
	setLabelCages(paroi0.panneauList, paroiParam['cageSpecialLabel']) 
	
	# print(paroi0.cageList)
	# * ==========================================================
	# TODO: Get epaisseur et enrobage (par défaut)
	for cage in paroi0.cageList:
		cage.epaisseur = cage.parent.epaisseur - 2*cage.parent.enrobage/100

	return paroi0
	