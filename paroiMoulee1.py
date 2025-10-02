# -*- coding: utf-8 -*-

def main():
	
	# projet.py
	# * ========================== PROJET ===========================
	import os
	# currentdir = os.path.dirname(os.path.abspath(inspect.getfile(inspect.currentframe())))

	from importJson import importJson
	# projetList = importJson(currentdir + '\\projet.json')
	import sys
	if len(sys.argv) > 1:
		projetName = sys.argv[1]
	version = ""
	if len(sys.argv) > 2:
		version = sys.argv[2] + '/'

	if len(sys.argv) > 3:
		paroiName = sys.argv[3]

	folder = "C:/Users/mnnguyen/Documents/Gcpm/users/ngoc2012/"

	projetDir = folder + projetName
	projetVerDir = projetDir + '/' + version

	if not os.path.isdir(projetDir):
		print ("Error : dossier %s n'existe pas" % projetDir )
		raise SystemExit(0)
	if not os.path.isdir(projetVerDir):
		print ("Error : dossier %s n'existe pas" % projetVerDir )
		raise SystemExit(0)


	# * ========================== DATA ===========================
	# TODO: Import data
	param = importJson(projetVerDir + 'param.json')
	return param, paroiName

def paroiMoulee(param, paroiName, coupeName, edgeListe):
	import os
	import math

	from tableJson import tableJson
	projetParam = tableJson(param)
	paroiParam = param['panneautage'][paroiName]

	"""
	# * ========================== PANNEAU ===========================
	# TODO: Panneaux, cages, butons
	# * ==============================================================
	folder = paroiParam['folder']
	if paroiParam['dxfElements'] != "edges":
		return False
	# * ==========================================================
	# TODO:  ********************* EDGES *************************
	filename = folder + "/" +  paroiParam['coffrage']
	print("\r Reading file dxf : " + filename)
	if os.path.isfile(filename):
		# * ==========================================================
		# TODO: Get edges from dxf files
		# from Paroi.Edge.getEdgesDXF import getEdgesDXF
		from getEdgesDXF import getEdgesDXF
		edgeListe1 = getEdgesDXF(paroiParam['LpanMin'], filename, paroiParam['dxfLayers'].split('.'), paroiParam['dxfEntities'].split('.'))
		edgeListe = edgeListe1
		print("Nombre de segments :", len(edgeListe))
		from getList import txt2List
		if "edgeOrderList" in paroiParam.keys():
			edgeOrderListe = txt2List(paroiParam["edgeOrderList"])
			# print(edgeOrderListe)
			edgeListe = [edgeListe1[i-1] for i in edgeOrderListe]
	else:
		print ("Error : File " + filename + " doesn't exist.")
		raise SystemExit(0)
		"""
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
	for ben in projetParam['benneList']:
		paroi0.benneList.append(benne(ben)) 

	# * ==========================================================
	# TODO: Edges
	# TODO: offset
	# offsetValue = 0.0
	# offsetValue = paroiParam['paroi']['defaut']['implantation'] + paroiParam['paroi']['defaut']	['inclinaison']*(paroiParam['paroi']['ASpm'] - paroiParam['paroi']['radier']) + paroiParam	['paroi']['epaisseur']/2.0

	data = dict()
	data['paroiName'] = paroiName
	# data['coffrage'] = [{'start': {'x': edge[0].x, 'y': edge[0].y}, 'end': {'x': edge[1].x, 'y': edge[1].y} } for edge in edgeListe]

	data['coffrage'] = [{'start': {'x': edge[0]['x'], 'y': edge[0]['y']}, 'end': {'x': edge[1]['x'], 'y': edge[1]['y']} } for edge in edgeListe]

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
		

	LedgesTotal = 0.0
	for i, edge in enumerate(edges):
		edge.getLength()
		LedgesTotal += edge.length
		
	print("LedgesTotal = ", LedgesTotal)

	paroi0.edgeList = edges
	paroi0.childrenList = edges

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

	for i, edge in enumerate(edges):
		getChildStartEnd(edge, [panneau(), panneau()])
		updateStartEnd(edge, paroiParam['defaultStartEndPan'])  

	# * ==========================================================
	# TODO: Personnaliser les panneaux aux bouts (start et end)
	# edgeList = paroiParam['edgeList']
	evalObj(paroiParam['edgeList'], paroi0, "idList") # Turn text to value
	# print(paroiParam['edgeList'])
	childrenUpdate(paroi0, paroiParam['edgeList'])

	# * ==========================================================
	# TODO: Répartir les panneaux courants des edges
	from Paroi.Box.getChildCourant import getChildCourant
	from Paroi.Edge.getPanCourants import getPanCourants
	for edge in edges:
		childrenList = getPanCourants(edge, paroi0.benneList[0], paroi0.LpanMin)
		for child in childrenList:
			pan = panneau()
			getChildCourant(edge, pan)
			pan.x = edge.startChild.end.x
			pan.y = edge.startChild.end.y
			pan.length = round(child['L'],3)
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
	setLabelPanneaux(paroi0.panneauList, paroiParam['listJoinPan'])
	# prim (primaire), ferm (fermeture), bar (barrette),  cons (consécutif, par défaut), 
	# dispo (dispositif, pas de cage)
	# none (# aucun type, les cages seront placés jusqu"au bout du panneau)
	setTypePan(paroi0.panneauList, paroiParam['typePan']) 
	# * ==========================================================
	# TODO: Get epaisseur et enrobage (par défaut)
	for pan in paroi0.panneauList:
		for l, c in paroiParam['coupePan'].items():
			if pan.id in txt2List(l):
				pan.coupe = c
		
	# * ==========================================================
	# TODO: Get epaisseur et enrobage (par défaut)
	for pan in paroi0.panneauList:
		# pan.enrobage = beton1.enrobage
		pan.enrobage = projetParam['materiaux']['beton']['enrobage']
		
		# for key, offsetValue in paroiParam['edgeOffset'].items():
		# 	if newEdge.id in txt2List(key):
		# 		newEdge.offsetAngle(offsetValue)
		# pan.epaisseur = paroi0.epaisseur
		# print(pan.id, pan.coupe)
		pan.epaisseur = projetParam['coupes'][pan.coupe]['epaisseur']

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
		
	# * ==========================================================
	# TODO: Get epaisseur et enrobage (par défaut)
	for cage in paroi0.cageList:
		cage.epaisseur = cage.parent.epaisseur - 2*cage.parent.enrobage/100

	if 'tirantList' in paroiParam.keys():
		from Core.csvJson import csvJson
		tirantList = csvJson(paroiParam['tirantList'])
		# print(tirantList)
		
	# * =========================== BUTONS ===========================
	# TODO: Disposition des butons et dimensionner
	# * ==============================================================
	from Core.csvJson import csvJson

	litsButon = set()
	if paroiParam['butonnage']:
		if 'butonList' in paroiParam.keys():

			print("\rButons...............................................")
			from Core.getVal import getVal	
			from Paroi.Buton.buton import buton
			from Paroi.Buton.setCoordinate import setCoordinate
			
			butonList = csvJson(paroiParam['butonList'])
			paroi0.butonList = []
			
			import numpy as np
			for but in butonList:
				# print(but)
				lits = txt2List(but['lits'])
				# val = np.float64(0)
				# pyval = val.item()
				# print()
				# print(type(lits[0]))
				# if type(lits[0]) == type(pyval):
				# 	lits[0] = int(lits[0])
				litsButon = litsButon | set(lits)
				for n in range(len(lits)):
					butParam = {
						'start': {'pan': int(but['pan1']), 'face': but['face1'], 'dis': but['dis1'], 'niv': but['niv1']},
						'end': {'pan': int(but['pan2']), 'face': but['face2'], 'dis': but['dis2'], 'niv': but['niv2']}
					}
					
					paroi0.butonList.append(buton(butParam))
					currentButon = paroi0.butonList[-1]
					# * ================================================
					# TODO: set Id, label, lit
					currentButon.id = lits[n]*100 + but['id']
					currentButon.label = 'B' + str(int(currentButon.id))
					currentButon.n = n+1
					# * ================================================
					# TODO: Lit dans RIDO
					currentButon.startBout.lit = int(lits[n])
					currentButon.endBout.lit = int(lits[n])

					# print(lits, butParam, currentButon.startBout.lit, currentButon.endBout.lit)

					# * ================================================
					# TODO: Panneaux
					currentButon.startBout.pan = paroi0.panneauList[int(but['pan1'])-1]
					while len(currentButon.startBout.pan.nButons) < (currentButon.startBout.lit):
						currentButon.startBout.pan.nButons.append(0)
					currentButon.startBout.pan.nButons[currentButon.startBout.lit-1] += 1
					currentButon.endBout.pan = paroi0.panneauList[int(but['pan2'])-1]
					while len(currentButon.endBout.pan.nButons) < (currentButon.endBout.lit):
						currentButon.endBout.pan.nButons.append(0)
					currentButon.endBout.pan.nButons[currentButon.endBout.lit-1] += 1
					setCoordinate(currentButon, paroi0)
					# print(currentButon.startBout.lit, currentButon.startPoint.z, paroi0.panneauList[but['pan2']-1].id, paroi0.panneauList[but['pan2']-1].coupe, currentButon.endBout.lit, currentButon.endPoint.z)
					# * ================================================
					# TODO: Longueur, panneaux, angle
					currentButon.getLength()
					currentButon.getAngles()
					# * ================================================
					# TODO: Efforts et raideurs des butons à partir des fichiers LST Rido
					# @param chargeParam {'etat': 'FOND', 'sens': 'min' ou 'max'}
					# currentButon.startBout.getKP(coupeList, lits[n], {'etat': 'FOND', 'sens': 'min'})
					# currentButon.endBout.getKP(coupeList, lits[n], {'etat': 'FOND', 'sens': 'min'})
					# * ================================================
					# TODO: Dimensionner les platines
					currentButon.startBout.platine.getLength(currentButon.diametre, currentButon.startBout.angle)
					currentButon.endBout.platine.getLength(currentButon.diametre, currentButon.endBout.angle)
					# * ================================================
					# TODO: Valeurs spéciales
					# print(but['end'])
					# if 'perso' in but['start']:
					# 	currentButon.startBout.perso = but['start']['perso']
					# 	# print(currentButon.startBout.perso)
					# if 'perso' in but['end']:
					# 	currentButon.endBout.perso = but['end']['perso']
						# print(currentButon.endBout.perso)
					# * ================================================
					# TODO: Check
					# print currentButon.label
					# print currentButon.startBout.chargeRido
					# print currentButon.startBout.Krido
			
				
			# * ================================================
			# TODO: Get longueur d'influence (après d'avoir le nombre des butons)
			for but in paroi0.butonList:
				# print(but.startBout.perso)
				# print(but.endBout.perso)
				# print(but.startBout.pan.id, currentButon.startBout.lit)
				but.startBout.influence = but.startBout.pan.length / but.startBout.pan.nButons[but.startBout.lit-1]
				but.endBout.influence = but.endBout.pan.length / but.endBout.pan.nButons[but.endBout.lit-1]
				# * ================================================
				# TODO: Valeurs spéciales des butons (exemple: influence)
				# getVal(but.startBout, but.startBout.perso)
				# getVal(but.endBout, but.endBout.perso)

	
	# ====================================================================================
	# +++++++++++++++++++++++++++++++ RECAPITULATIF ++++++++++++++++++++++++++++++++++++++
	coupeList = list(set([pan.coupe for pan in paroi0.panneauList]))
	# print(coupeList)
	print("Récapitulatif par coupes: ")
	# for coupeName, coupe in projetParam['coupes'].items():

	coupeDict = dict()
	coupeTxt = ""
	output = {'coupes': {}}
	import os
	from time import gmtime, strftime

	for coupeName in coupeList:
		paramCoupe = projetParam['coupes'][coupeName]
		paramCoupe['nom'] = coupeName

		if paramCoupe['logiciel'] == 'KREA':
			from Parser.Coupe.Krea.kreaK4P import kreaK4P
			K4P = kreaK4P(paramCoupe, paramCoupe['folder'] + '/' + coupeName + '.K4P')
			from Parser.Coupe.Krea.kreaSYN import kreaSYN
			SYN = kreaSYN(paramCoupe['folder'] + '/' + coupeName + '_SYNTHESE.xml')

			Ltotal = math.ceil(sum([pan.length for pan in paroi0.panneauList if pan.coupe == coupeName]))
			surface = math.ceil(sum([pan.length*(paramCoupe['ASpmr'] - float(K4P['inf'])) for pan in paroi0.panneauList if pan.coupe == coupeName]))
			forage = math.ceil(sum([pan.length*(paramCoupe['ASpmr'] - float(K4P['inf']))*paramCoupe['epaisseur'] for pan in paroi0.panneauList if pan.coupe == coupeName]))
			acier = math.ceil(sum([pan.length*(paramCoupe['ASpmr'] - float(K4P['inf']))*paramCoupe['epaisseur']*paramCoupe['ratio'] for pan in paroi0.panneauList if pan.coupe == coupeName])/1000.0)
			if Ltotal > 0.1:
				print(coupeName, "Epaisseur :", paramCoupe['epaisseur'], "(m), Ratio: ", paramCoupe['ratio'], " (kg/m3), Longueur: ", Ltotal, " (m), Surface: ", surface, " (m2), Volume: ", forage, " (m3), Armatures: ", acier, " (t)" )

			DateK4P = os.path.getmtime(paramCoupe['folder'] + '/' + coupeName + '.K4P')
			DateResultat = os.path.getmtime(paramCoupe['folder'] + '/' + coupeName + '/01-KR_ELS_Wall.txt')

			if DateK4P > DateResultat:
				print("Erreurs: résultats ne sont pas à jours pour la coupe: ", coupeName, " , K4P: ", strftime("%a %d %b %Y %H:%M:%S", gmtime(DateK4P)), " , Résultats: ", strftime("%a %d %b %Y %H:%M:%S", gmtime(DateResultat)))
			
			# ===================== Récap des coupes ============================
			deplacementEnTete = 0.0
			deplacementMax = 0.0
			for i in range(len(SYN['ELS'])):
				if (i+1) in (txt2List(paramCoupe['CARA']) + txt2List(paramCoupe['CARA'])):
					deplacementEnTete = max(deplacementEnTete, float(SYN['ELS'][i]["deplacementEnTete"]))
					deplacementMax = max(deplacementMax, float(SYN['ELS'][i]["deplacementMax"]))

			coupeDict = {
				'coupe': coupeName,
				'epaisseur': paramCoupe['epaisseur'],
				'epaisseurKREA': round(pow(12*float(K4P['EI'])/20000000, 0.3333),2),
				'ASpmKREA': K4P['sup'],
				'AIpmKREA': K4P['inf'],
				'ASpm': paramCoupe['ASpmr'],
				'AIpm': paramCoupe['AIpm'],
				'Ltotal(m)': Ltotal,
				'Surface(m2)': surface,
				'Volume(m3)': forage,
				'Ratio(kg/m3)': paramCoupe['ratio'],
				'Acier(t)': acier,
				'Déplacement tête': deplacementEnTete,
				'Déplacement maximal': deplacementMax,
				'Butée': round(float(SYN['butee']), 2),
				'Kranz': round(float(SYN['kranz']), 2),
				'DateK4P': strftime("%a %d %b %Y %H:%M:%S", gmtime(DateK4P)),
				'DateResultat': strftime("%a %d %b %Y %H:%M:%S", gmtime(DateResultat)),
			}

			# print(paramCoupe['folder'] + '/' + coupeName + '_SYNTHESE.xml', coupeDict)

			coupeTxt += ','.join([str(item) for key, item in coupeDict.items()]) + '\n'

			K4P['nTirants'] = 0
			K4P['Ltirant'] = 0.0
			K4P['Lscellement'] = 0.0
			# for appui in (K4P['tirants'] + K4P['butons']):
			# 	# appui.append()
			# 	K4P['Ltirant'] += appui['Lu'] + appui['Ls']/2.0
			# 	K4P['Lscellement'] += appui['Ls']
			# 	appui['coupe'] = coupeName
			# 	txtCsv += ','.join([str(item) for key, item in appui.items()]) + '\n'
			for appui in K4P['tirants']:
				K4P['Ltirant'] += appui['Lu'] + appui['Ls']/2.0
				K4P['Lscellement'] += appui['Ls']
			output[coupeName] = K4P

		if paramCoupe['logiciel'] == 'RIDO':
			# from Parser.Coupe.Rido.donneesRidoJson import donneesRidoJson
			# output[coupeName] = donneesRidoJson(paramCoupe)
			from RIDOLSTdonnees import RIDOLSTdonnees
			from RIDOLSTtables import RIDOLSTtables

			paramLST = RIDOLSTdonnees(paramCoupe['folder'] + '/' + coupeName + '.LST')
			phases = RIDOLSTtables(paramCoupe['folder'] + '/' + coupeName + '.LST', paramLST)

			etats = {
				etat: {
					'phasesTxt': paramCoupe[etat],
					'phases': txt2List(paramCoupe[etat])
			} for etat in ['CARA', 'FOND', 'ACC']}

			for e, etat in etats.items():
				
				for p in ['Mmax', 'Mmin', 'Vmax', 'buteeSol1', 'buteeSol2', 'dMax', 'dTeteMax']:
					# print(etat['phases'])
					if etat['phases'] == [0]:
						etat[p] = 0
					else:
						etat[p] = max([phase[p] for phase in phases if (phase['id'] in etat['phases']) & (p in phase.keys())])

			Ltotal = math.ceil(sum([pan.length for pan in paroi0.panneauList if pan.coupe == coupeName]))
			surface = math.ceil(sum([pan.length*(paramCoupe['ASpmr'] - float(paramLST['param']['AIpm'])) for pan in paroi0.panneauList if pan.coupe == coupeName]))
			forage = math.ceil(sum([pan.length*(paramCoupe['ASpmr'] - float(paramLST['param']['AIpm']))*paramLST['param']['Eppm'] for pan in paroi0.panneauList if pan.coupe == coupeName]))
			acier = math.ceil(sum([pan.length*(paramCoupe['ASpmr'] - float(paramLST['param']['AIpm']))*paramLST['param']['Eppm']*paramCoupe['ratio'] for pan in paroi0.panneauList if pan.coupe == coupeName])/1000.0)
			if Ltotal > 0.1:
				print(coupeName, "Epaisseur :", paramLST['param']['Eppm'], "(m), Ratio: ", paramCoupe['ratio'], " (kg/m3), Longueur: ", Ltotal, " (m), Surface: ", surface, " (m2), Volume: ", forage, " (m3), Armatures: ", acier, " (t)" )

			DateRIO = os.path.getmtime(paramCoupe['folder'] + '/' + coupeName + '.RIO')
			DateLST = os.path.getmtime(paramCoupe['folder'] + '/' + coupeName + '.LST')

			if DateRIO > DateLST:
				print("Erreurs: résultats ne sont pas à jours pour la coupe: ", coupeName, " , RIO: ", strftime("%a %d %b %Y %H:%M:%S", gmtime(DateRIO)), " , LST: ", strftime("%a %d %b %Y %H:%M:%S", gmtime(DateLST)))
			
			from Geotech.renard import perteCharge, renard
			u = perteCharge({
				'd': paramLST['param']['TN'] - paramLST['param']['FF'],
				't': paramLST['param']['FF'] - paramLST['param']['AIpm'],
				'D': paramLST['param']['FF'] - paramLST['param']['AIpm'] + paroiParam['stabilite']['Dprenard']
			})
			
			# print(paramLST['couches'])
			paramRenard = renard(paramLST['couches'], {
				'zh': paramLST['param']['FF'],
				'zf': paramLST['param']['AIpm'],
				'zw1': paramLST['param']['EC'],
				'zw2': paramLST['param']['FF'] - 1.0,
				'i1': 1.0 - u['exacte'],
				'i2': u['exacte'],
				'gammaE': 1.0,
			})
			
			from Geotech.davidenkoff import davidenkoff
			d1 = paramLST['param']['TN'] - paramLST['param']['AIpm']
			d2 = paramLST['param']['FF'] - paramLST['param']['AIpm']
			T1 = d1 + paroiParam['stabilite']['Dprenard']
			T2 = d2 + paroiParam['stabilite']['Dprenard']
			b = paroiParam['stabilite']['debit']['B']/2

			phi1 = davidenkoff(T2b)
			# paramRenard['tauxRenard'] = paramRenard['taux1']
			# print("tauxRenard: ", paramRenard['tauxRenard'])

			coupeDict = {
				'nom': coupeName,
				'epaisseur': paramLST['param']['Eppm'],
				# 'ASpm': paramCoupe['ASpmr'],
				'ASpm': paramLST['param']['ASpm'],
				'AIpm': paramLST['param']['AIpm'],
				'FF': paramLST['param']['FF'],
				'Ltotal(m)': Ltotal,
				'Surface(m2)': surface,
				'Volume(m3)': forage,
				'Ratio(kg/m3)': paramCoupe['ratio'],
				'Acier(t)': acier,
				'Renard': paramRenard['taux1']
			}

			output['coupes'][coupeName] = {
				**paramLST,
				**coupeDict,
				**paramRenard,
				**etats
			}

			
	coupeTxt = ','.join([key for key, item in coupeDict.items()]) + '\n' + coupeTxt
	filename = paroiParam['folder'] + '/' + paroiName + '_coupes_output.csv'
	with open(filename, "w") as f:
		f.write(coupeTxt)
	print("File csv: %s created" % filename)

	# ===================== Récap par épaisseur ============================
	epTxt = ""
	epDict = dict()
	print("Récapitulatif par épaisseur: ")
	setEpaisseur = list(set([pan.epaisseur for pan in paroi0.panneauList]))
	for ep in setEpaisseur:
		if paramCoupe['logiciel'] == 'KREA':
			Ltotal = math.ceil(sum([pan.length for pan in paroi0.panneauList if pan.epaisseur == ep]))
			surface = math.ceil(sum([pan.length*(projetParam['coupes'][pan.coupe]['ASpm'] - projetParam['coupes'][pan.coupe]['AIpm']) for pan in paroi0.panneauList if pan.epaisseur == ep]))
			forage = math.ceil(sum([pan.length*(projetParam['coupes'][pan.coupe]['ASpm'] - projetParam['coupes'][pan.coupe]['AIpm'])*projetParam['coupes'][pan.coupe]['epaisseur'] for pan in paroi0.panneauList if pan.epaisseur == ep]))
			acier = math.ceil(sum([pan.length*(projetParam['coupes'][pan.coupe]['ASpm'] - projetParam['coupes'][pan.coupe]['AIpm'])*projetParam['coupes'][pan.coupe]['epaisseur']*projetParam['coupes'][pan.coupe]['ratio'] for pan in paroi0.panneauList if pan.epaisseur == ep])/1000.0)
			if Ltotal > 0.1:
				print("Epaisseur :", ep, "(m), Longueur: ", Ltotal, " (m), Surface: ", surface, " (m2), Volume: ", forage, " (m3), Armatures: ", acier, " (t)" )
		
		elif paramCoupe['logiciel'] == 'RIDO':
			Ltotal = math.ceil(sum([pan.length for pan in paroi0.panneauList if pan.epaisseur == ep]))
			surface = math.ceil(sum([pan.length*(projetParam['coupes'][pan.coupe]['ASpm'] - projetParam['coupes'][pan.coupe]['AIpm']) for pan in paroi0.panneauList if pan.epaisseur == ep]))
			forage = math.ceil(sum([pan.length*(projetParam['coupes'][pan.coupe]['ASpm'] - projetParam['coupes'][pan.coupe]['AIpm'])*projetParam['coupes'][pan.coupe]['epaisseur'] for pan in paroi0.panneauList if pan.epaisseur == ep]))
			acier = math.ceil(sum([pan.length*(projetParam['coupes'][pan.coupe]['ASpm'] - projetParam['coupes'][pan.coupe]['AIpm'])*projetParam['coupes'][pan.coupe]['epaisseur']*projetParam['coupes'][pan.coupe]['ratio'] for pan in paroi0.panneauList if pan.epaisseur == ep])/1000.0)
			if Ltotal > 0.1:
				print("Epaisseur :", ep, "(m), Longueur: ", Ltotal, " (m), Surface: ", surface, " (m2), Volume: ", forage, " (m3), Armatures: ", acier, " (t)" )

		epDict = {
			'Epaisseur': ep,
			'Ltotal(m)': Ltotal,
			'Surface(m2)': surface,
			'Volume(m3)': forage,
			'Acier(t)': acier,
			'Ratio(kg/m3)': math.ceil(1000.0*acier/forage),
		}
		epTxt += ','.join([str(item) for key, item in epDict.items()]) + '\n'

	epTxt = ','.join([key for key, item in epDict.items()]) + '\n' + epTxt
	filename = paroiParam['folder'] + '/' + paroiName + '_epaisseurs_output.csv'
	with open(filename, "w") as f:
		f.write(epTxt)
	print("File csv: %s created" % filename)

	
	data['edges'] = [{'id': edge.id, 'start': {'x': edge.start.x, 'y': edge.start.y}, 'end': {'x': 	edge.end.x, 'y': edge.end.y} } for edge in paroi0.edgeList]
	data['type'] = 'PMP'
	data['panneaux'] = []
	Xmin = paroi0.edgeList[0].start.x
	Ymin = paroi0.edgeList[0].start.y
	Xmax = paroi0.edgeList[0].start.x
	Ymax = paroi0.edgeList[0].start.y

	
	Ltirant = 0.0
	Lscellement = 0.0
	nTirantsTotal = 0
	for pan in paroi0.panneauList:
		paramCoupe = projetParam['coupes'][pan.coupe]

		tirant0 = []
		nTirants = 0
		"""
		if len(output[pan.coupe]['tirants']) > 0:
			nTirants = math.ceil(pan.length/paramCoupe['appuiInfluence'])
			# print(nTirants)
			nTirantsTotal += nTirants*len(output[pan.coupe]['tirants'])

			Ltirant += nTirants*output[pan.coupe]['Ltirant']
			Lscellement += nTirants*output[pan.coupe]['Lscellement']

			stepx = (pan.end.x - pan.start.x)/2/nTirants
			stepy = (pan.end.y - pan.start.y)/2/nTirants

			L = pan.epaisseur*2.0
			tirant0.append(pan.start.x + stepx - L/2.0*math.sin(math.radians(pan.rotZ)))
			tirant0.append(pan.start.y + stepy + L/2.0*math.cos(math.radians(pan.rotZ)))
			tirant0.append(pan.start.x + stepx + L/2.0*math.sin(math.radians(pan.rotZ)))
			tirant0.append(pan.start.y + stepy - L/2.0*math.cos(math.radians(pan.rotZ)))

			for i in range(nTirants-1):
				tirant0.append(pan.start.x + stepx + (i+1)*2*stepx - L/2.0*math.sin(math.radians(pan.rotZ)))
				tirant0.append(pan.start.y + stepy + (i+1)*2*stepy + L/2.0*math.cos(math.radians(pan.rotZ)))
				tirant0.append(pan.start.x + stepx + (i+1)*2*stepx + L/2.0*math.sin(math.radians(pan.rotZ)))
				tirant0.append(pan.start.y + stepy + (i+1)*2*stepy - L/2.0*math.cos(math.radians(pan.rotZ)))

		output[pan.coupe]['nTirants'] += nTirants
		"""
		data['panneaux'].append({
			'id': pan.id,
			'label': pan.label,
			'coupe': pan.coupe,
			'x': pan.x,
			'y': pan.y,
			'rotZ': pan.rotZ,
			'typePan': pan.typePan, # cons, prim, ferm
			'tirants': tirant0,
			'poly': pan.getPolyline()
		})
		# print(tirant)
		
		for i in range(4):
			Xmin = min(data['panneaux'][-1]['poly'][2*i], Xmin)
			Xmax = max(data['panneaux'][-1]['poly'][2*i], Xmax)
			Ymin = min(data['panneaux'][-1]['poly'][2*i+1], Ymin)
			Ymax = max(data['panneaux'][-1]['poly'][2*i+1], Ymax)
		
	print("Longueur totale des tirants: ", Ltirant)
	print("Longueur totale de scellement: ", Lscellement)
	print("Nombre total des tirants: ", nTirantsTotal)
	
	"""
	# ===================== Récap des appuis ============================
	appuiCsv = ""
	for coupeName in coupeList:
		paramCoupe = projetParam['coupes'][coupeName]
		for appui in (output[coupeName]['tirants'] + output[coupeName]['butons']):
			appui['nTirants'] = 0
			appui['nToronts'] = 0
			appui['Kreel'] = 0.0
			if appui['Lu'] > 0.0:
				appui['nTirants'] = output[coupeName]['nTirants']
				appui['nToronts'] = math.ceil(appui['FELS']*paramCoupe['appuiInfluence']/187.9)
				# print(coupeName, appui['FELS'], paramCoupe['appuiInfluence'], appui['nToronts'])
				appui['Kreel'] = round(appui['nToronts']*150*195/paramCoupe['appuiInfluence']/appui['Lu'],0) # 150mm² 195 GPa => (kN/m)/m
			appui['coupe'] = coupeName
			appuiCsv += ','.join([str(item) for key, item in appui.items()]) + '\n'

	appuiCsv = ','.join([key for key, item in appui.items()]) + '\n' + appuiCsv

	filename = paroiParam['folder'] + '/' + paroiName + '_appuis_output.csv'
	with open(filename, "w") as f:
		f.write(appuiCsv)
	print("File csv: %s created" % filename)

	"""
	# ====================================================================
	data['cages'] = []
	for pan in paroi0.cageList:
		data['cages'].append({
			'id': pan.id,
			'label': pan.label,
			'x': pan.x,
			'y': pan.y,
			'poly': pan.getPolyline()
		})
		
	data['butons'] = dict()
	output['butonList'] = []

	# print(output['coupes'][paroi0.butonList[0].startBout.pan.coupe]['appuis'])

	if paroiParam['butonnage']:
		from Paroi.Buton.dimButon import dimButon
		
		butonCsv = ""
		butonList = []
		for lit in litsButon:
			lit = int(lit)
			data['butons'][lit] = []
			for but in paroi0.butonList:
				if (but.startBout.lit == lit) | (but.endBout.lit == lit):
					if paramCoupe['logiciel'] == 'RIDO':
						# print(lit, appui['lit'], appui['type'], appui['provisoire']) 
						# startBout = [appui for appui in output['coupes'][but.startBout.pan.coupe]['appuis'] if (appui['type']=='buton') & appui['provisoire']][but.startBout.lit-1]
						# endBout = [appui for appui in output['coupes'][but.endBout.pan.coupe]['appuis'] if (appui['type']=='buton') & appui['provisoire']][but.startBout.lit-1]
						startBout = [appui for appui in output['coupes'][but.startBout.pan.coupe]['appuis'] if (appui['lit']==lit) & (appui['type']=='buton') & appui['provisoire']][0]
						endBout = [appui for appui in output['coupes'][but.endBout.pan.coupe]['appuis'] if (appui['lit']==lit) & (appui['type']=='buton') & appui['provisoire']][0]
					else:
						startBout = output['coupes'][but.startBout.pan.coupe]['butons'][but.startBout.lit-1]
						endBout = output['coupes'][but.endBout.pan.coupe]['butons'][but.endBout.lit-1]

					butonDict = {
						'label': but.label,
						'length': but.length,
						'start': {'x': but.startPoint.x, 'y': but.startPoint.y, 'niveau': startBout['niveau'], 'pre': startBout['pre']},
						'end': {'x': but.endPoint.x, 'y': but.endPoint.y, 'niveau': endBout['niveau'], 'pre': endBout['pre']},
						'D': 1.0,
						'section': "",
						'Lpg': 1.5,
						'Lpd': 1.5,
						'ep': 0.1
					}

					# print(butonDict)

					if 'butons_input' in paroiParam.keys():
						butons_input = csvJson(paroiParam['butons_input'])
						for b in butons_input:
							if b['label'] == butonDict['label']:
								butonDict['D'] = b['d']/1000.0
								butonDict['Lpg'] = b['Lpg']/1000.0
								butonDict['Lpd'] = b['Lpd']/1000.0
								butonDict['section'] = b['section']
					
					butonDict['poly'] = []
					butonDict['platine'] = []

					# Startpoint
					from Geometre.core import dot2Ddict, angle2Ddict
					vBut = {'x': but.endPoint.x - but.startPoint.x, 'y': but.endPoint.y - but.startPoint.y}
					vPan1 = {'x': but.startBout.pan.end.x - but.startBout.pan.start.x, 'y': but.startBout.pan.end.y - but.startBout.pan.start.y}
					vPan2 = {'x': but.endBout.pan.end.x - but.endBout.pan.start.x, 'y': but.endBout.pan.end.y - but.endBout.pan.start.y}

					rotZ1 = angle2Ddict({'x':1.0, 'y':0.0}, vPan1)
					rotZ2 = angle2Ddict({'x':1.0, 'y':0.0}, vPan2)

					# Butons sur la face latérale
					if but.start['face'] == 0.0:
						# print("1 --> ",vBut, vPan1)
						dStart = butonDict['D']/2/math.cos(angle2Ddict(vBut, vPan1))
						v1 = {'x': -dStart*math.sin(rotZ1), 'y': -dStart*math.cos(rotZ1)}
						v2 = {'x': dStart*math.sin(rotZ1), 'y': dStart*math.cos(rotZ1)}
						rotZ1 += 0.5*math.pi
					else:
						dStart = butonDict['D']/2/math.sin(angle2Ddict(vBut, vPan1))
						v1 = {'x': dStart*math.cos(rotZ1), 'y': -dStart*math.sin(rotZ1)}
						v2 = {'x': -dStart*math.cos(rotZ1), 'y': dStart*math.sin(rotZ1)}

					if but.end['face'] == 0.0:
						dEnd = butonDict['D']/2/math.cos(angle2Ddict(vBut, vPan2))
						v3 = {'x': -dEnd*math.sin(rotZ2), 'y': -dEnd*math.cos(rotZ2)}
						v4 = {'x': dEnd*math.sin(rotZ2), 'y': dEnd*math.cos(rotZ2)}
						rotZ2 += 0.5*math.pi
					else:
						dEnd = butonDict['D']/2/math.sin(angle2Ddict(vBut, vPan2))
						v3 = {'x': dEnd*math.cos(rotZ2), 'y': -dEnd*math.sin(rotZ2)}
						v4 = {'x': -dEnd*math.cos(rotZ2), 'y': dEnd*math.sin(rotZ2)}

					if abs(angle2Ddict({'x': but.startPoint.x + v1['x'] - (but.endPoint.x + v3['x']), 'y': but.startPoint.y + v1['y'] - (but.endPoint.y + v3['y'])},
					{'x': but.startPoint.x + v2['x'] - (but.endPoint.x + v4['x']), 'y': but.startPoint.y + v2['y'] - (but.endPoint.y + v4['y'])})) < 0.01:
						butonDict['poly'] += [but.startPoint.x + v1['x'], but.startPoint.y + v1['y']]
						butonDict['poly'] += [but.endPoint.x + v3['x'], but.endPoint.y + v3['y']]
						butonDict['poly'] += [but.startPoint.x + v2['x'], but.startPoint.y + v2['y']]
						butonDict['poly'] += [but.endPoint.x + v4['x'], but.endPoint.y + v4['y']]
					else:
						butonDict['poly'] += [but.startPoint.x + v1['x'], but.startPoint.y + v1['y']]
						butonDict['poly'] += [but.endPoint.x + v4['x'], but.endPoint.y + v4['y']]
						butonDict['poly'] += [but.startPoint.x + v2['x'], but.startPoint.y + v2['y']]
						butonDict['poly'] += [but.endPoint.x + v3['x'], but.endPoint.y + v3['y']]


					for p, Lp, rotZ in zip([but.startPoint, but.endPoint], [butonDict['Lpg'], butonDict['Lpd']], [rotZ1, rotZ2]):
						ep = {'x': -butonDict['ep']*math.sin(rotZ), 'y': butonDict['ep']*math.cos(rotZ)}
						if dot2Ddict(ep, {'x': but.startPoint.x/2 + but.endPoint.x/2 - p.x, 'y': but.startPoint.y/2 + but.endPoint.y/2 - p.y}) < 0.0:
							ep['x'] = -ep['x']
							ep['y'] = -ep['y']
						butonDict['platine'].append(p.x - Lp/2.0*math.cos(rotZ) - ep['x'])
						butonDict['platine'].append(p.y - Lp/2.0*math.sin(rotZ) - ep['y'])
						butonDict['platine'].append(butonDict['platine'][-2] + ep['x'])
						butonDict['platine'].append(butonDict['platine'][-2] + ep['y'])
						butonDict['platine'].append(butonDict['platine'][-2] + Lp*math.cos(rotZ))
						butonDict['platine'].append(butonDict['platine'][-2] + Lp*math.sin(rotZ))
						butonDict['platine'].append(butonDict['platine'][-2] - ep['x'])
						butonDict['platine'].append(butonDict['platine'][-2] - ep['y'])
					
					# dimButonDict = dimButon({
					# 	'label': but.label,
					# 	'L': but.length,
					# 	'panG': but.startBout.pan.childrenList[0].label,
					# 	'panD': but.endBout.pan.childrenList[0].label,
					# 	'alphaG': but.startBout.angle,
					# 	'alphaD': but.endBout.angle,
					# 	'eG': but.startBout.influence,
					# 	'eD': but.endBout.influence,
					# 	'pG': output[but.startBout.pan.coupe]['butons'][lit-1]['FELU']/10.0,
					# 	'pD': output[but.endBout.pan.coupe]['butons'][lit-1]['FELU']/10.0,
					# 	'Kg': output[but.startBout.pan.coupe]['butons'][lit-1]['K']/10.0,
					# 	'Kd': output[but.endBout.pan.coupe]['butons'][lit-1]['K']/10.0,
					# }, projetParam['materiaux'][])

					data['butons'][lit].append(butonDict)
					if paramCoupe['logiciel'] == 'RIDO':
						
						butonList.append({
							'label': but.label,
							'lit': lit,
							'length': str(round(but.length,2)),
							'pan1': but.startBout.pan.label,
							'pan2': but.endBout.pan.label,
							'angle1': str(round(but.startBout.angle,2)),
							'angle2': str(round(but.endBout.angle,2)),
							'influence1': str(round(but.startBout.influence,2)),
							'influence2': str(round(but.endBout.influence,2)),
							'FELU1': abs([appui for appui in output['coupes'][but.startBout.pan.coupe]['appuis'] if (appui['lit']==lit) & (appui['type']=='buton') & appui['provisoire']][0]['FELU']),
							'FELU2': abs([appui for appui in output['coupes'][but.endBout.pan.coupe]['appuis'] if (appui['lit']==lit) & (appui['type']=='buton') & appui['provisoire']][0]['FELU']),
							'K1': [appui for appui in output['coupes'][but.startBout.pan.coupe]['appuis'] if (appui['lit']==lit) & (appui['type']=='buton') & appui['provisoire']][0]['K'],
							'K2': [appui for appui in output['coupes'][but.endBout.pan.coupe]['appuis'] if (appui['lit']==lit) & (appui['type']=='buton') & appui['provisoire']][0]['K'],
							'coupe1': but.startBout.pan.coupe,
							'coupe2': but.endBout.pan.coupe,
						})

					else:
						butonList.append({
							'label': but.label,
							'lit': lit,
							'length': str(round(but.length,2)),
							'pan1': but.startBout.pan.label,
							'pan2': but.endBout.pan.label,
							'angle1': str(round(but.startBout.angle,2)),
							'angle2': str(round(but.endBout.angle,2)),
							'influence1': str(round(but.startBout.influence,2)),
							'influence2': str(round(but.endBout.influence,2)),
							'FELU1': output['coupes'][but.startBout.pan.coupe]['butons'][lit-1]['FELU']/10.0,
							'FELU2': output['coupes'][but.endBout.pan.coupe]['butons'][lit-1]['FELU']/10.0,
							'K1': output['coupes'][but.startBout.pan.coupe]['butons'][lit-1]['K']/10.0,
							'K2': output['coupes'][but.endBout.pan.coupe]['butons'][lit-1]['K']/10.0,
							'coupe1': but.startBout.pan.coupe,
							'coupe2': but.endBout.pan.coupe,
						})
					
					butonCsv += ','.join([str(item) for key, item in butonList[-1].items()]) + '\n'

		output['butonList'] = butonList
		# butonCsv = ','.join([key for key, item in butonList.items()]) + '\n' + butonCsv
		
		filename = paroiParam['folder'] + '/' + paroiName + '_butons_output.csv'
		with open(filename, "w") as f:
			f.write(butonCsv)
		print("File csv: %s created" % filename)

	data['canvas'] = {
		'x': {
			'max': Xmax,
			'min': Xmin
		},
		'y': {
			'max': Ymax,
			'min': Ymin
		}
	}
	from Paroi.dxfPM import dxfPM
	filedxf = paroiParam['folder'] + '/' + paroiParam['dxfFilename']
	dxfPM(data, filedxf, {'dxfLayOff': paroiParam['dxfLayOff'].split('.')})



	coupeDict = {
		'nom': coupeName,
		'type': "LUT",
		'LongueurTotale(m)': round(Lcoupe),
		'surcharge': surcharge[0],
		'epaisseur': paramLST['param']['Eppm'],
		'plateforme': pieux['plateforme'],
		'TN': paramLST['param']['TN'],
		'ASpm': paramLST['param']['ASpm'],
		'AIpm': paramLST['param']['AIpm'],
		'FF': paramLST['param']['FF'],
		'nTirants': nTirants,
		"typeTirant": typeTirant,
		'espTirant': round(espTirant*1000.0)/1000.0,
		'nLitsTirant': len(tirants),
		'niveauxTirants': niveauxTirants,
		'Ll-Ls': LlLs,
		'nivSupTirants': nivSupTirants,
		'nivInfTirants': nivInfTirants,
		'phi-nToront': ntorontPhi,
		'precontrainteTirants(t)': precontrainteTirants,
		'LscellementTotal(m)': LscellementTotal,
		'LtirantTotal(m)': LtirantTotal,
		'effortTirants': effortTirants,
		'capaTirantsProv': capaTirantsProv,
		'capaTirantsDef': capaTirantsDef,
		'capaTirantsSols': capaTirantsSols,
		'nPhases': len(phases),
	}

	output = {
		**paramLST,
		**coupeDict,
		**paramRenard,
		**etats
	}

	output['dispoPieux'] = dispoPieux


	# return output
	return output
	# print(data['canvas'])
	# print(exportCSV.columns)

if __name__ == "__main__":
	param, paroiName = main()
	paroiMoulee(param, paroiName)