# -*- coding: utf-8 -*-

# * ========================== PROJET PAROI ===========================
def projetParoi():
	# * ========================== LISTE DES PROJETS ===========================
	import os, inspect
	currentdir = os.path.dirname(os.path.abspath(inspect.getfile(inspect.currentframe())))
	
	from Core.importJson import importJson
	projetList = importJson(currentdir + '\\projet.json')

	import sys
	if len(sys.argv) > 1:
		projetName = sys.argv[1]

	version = ""
	if len(sys.argv) > 2:
		version = sys.argv[2] + '/'

	# if projetName in projetList.keys():
	# 	projetDir = projetList[projetName] + '\\'
	# 	# projExist = False
	# 	# for proj in projetList:
	# 	#     if proj['name'] == projetName:
	# 	#         projetDir = proj['dir'] + '\\'
	# 	#         projExist = True

	# 	# if not projExist:
	# else:
	# 	print ("Error : projet %s n'existe pas" % projetName )
	# 	raise SystemExit(0)
	# 	return False

	projExist = False
	for proj in projetList:
		if proj['name'] == projetName:
			projetDir = proj['dir'] + '/'
			projetVerDir = proj['dir'] + '/' + version
			projExist = True

	if not projExist:
		print ("Error : projet %s n'existe pas" % projetName )
		raise SystemExit(0)

	import sys
	sys.path.append(projetDir)
	# from importlib import import_module

	# from os.path import isfile
	# from os import pardir
	# from os.path import join, dirname, abspath, isfile
	# projetDir = abspath(join(dirname(abspath(__file__)), pardir)) + '\\Input\\' + projetName + '\\'

	# * ========================== DATA ===========================
	# TODO: Import data
	paroiParam = importJson(projetVerDir + 'paroiParam.json')
	# ? palier: Palier du diagramme d"acier: horizontal, incline
	# ? Ea: module d"Young d"acier (GPa)
	# ? fyd: (MPa)
	# ? diagramme: parabole-rectangle / bilineaire / rectangle / analyse-structurale
	# ? Eb: NF P 94-282 §6.4.1 (7) et (8)

	# * ========================== DATA ===========================
	# TODO: Paramètres de sols
	if paroiParam['output']['portance']:
		from Parser.rapportCSV import rapportCSV
		rapportCSV(paroiParam['coucheList'])


	# from BA.materiaux import BA
	# materiaux = BA(paroiParam['materiaux']['BA'])

	from Paroi.Paroi.paroi import paroi
	paroi0 = paroi(paroiParam['paroi'])

	from BA.Materiaux.materiaux import BAmat
	paroi0.materiaux = BAmat(paroiParam['materiaux']['BA'])

	# * ==========================================================
	# TODO: Benne
	from Paroi.Panneau.benne import benne
	for ben in paroiParam['benneList']:
		paroi0.benneList.append(benne(ben)) 

	classListing = ["point"]
	listingTxt = "{\n"
	# * ========================== PANNEAU ===========================
	# TODO: Panneaux, cages, butons
	# * ==============================================================
	if paroiParam['output']['panneau']:
		if paroiParam['dxf']['dxfElements'] == "edges":
			# * ==========================================================
			# TODO:  ********************* EDGES *************************
			# * ==========================================================  
			# * ==========================================================
			# TODO: Lire le fichier dxf
			if 'fileDXFname' not in paroiParam.keys():
				fileDXFname = projetVerDir + "plans\\" + projetName + '.dxf'
			else:
				fileDXFname = paroiParam['fileDXFname']
				
			print("\r Reading file dxf : " + fileDXFname)
			if os.path.isfile(fileDXFname):
				# * ==========================================================
				# TODO: Get edges from dxf files
				from Paroi.Edge.getEdgesDXF import getEdgesDXF
				getEdgesDXF(paroi0, fileDXFname, paroiParam['dxf']['dxfLayers'], paroiParam['dxf']['dxfEntities'])
				edges = paroi0.childrenList
			else:
				print ("Error : File " + fileDXFname.replace("//", "\\") + " doesn't exist.")
				raise SystemExit(0)

			# LedgesTotal = 0.0
			# for edge in edges:
			# 	LedgesTotal += edge.length
			# print("LedgesTotal = ", LedgesTotal)

			paroi0.edgeList = edges
			# * ==========================================================
			# TODO: Write egdes to listing
			from Core.Json.listObj2json import listObj2json
			listingTxt += listObj2json(edges, "edges", classListing)
			listingTxt += ',\n'

			# * ==========================================================
			# TODO:  ******************** PANNEAU ************************
			# * ==========================================================  
			# * ==========================================================
			# TODO: Pré-dim la longueur des panneaux aux bouts start et end (par défaut)
			print("\rPanneaux................")
			from Paroi.Box.updateStartEnd import updateStartEnd
			from Paroi.Box.childrenUpdate import childrenUpdate
			from Paroi.Box.getChildStartEnd import getChildStartEnd
			from Paroi.Panneau.panneau import panneau
			defaultStartEndPan = paroiParam['defaultStartEndPan']
			from Core.evalObj import evalObj
			evalObj(defaultStartEndPan, paroi0)
			for edge in edges:
				getChildStartEnd(edge, [panneau(), panneau()])
				# ? 'startChild': { 'length': benne.LP+benne.LMmoy, 'offsetValue': -eps/2},	'endChild': {'length': benne.LP-eps, 'offsetValue': -eps/2}
				updateStartEnd(edge, defaultStartEndPan)  
				# print(edge.length)  

			edgeList = paroiParam['edgeList']
			evalObj(edgeList, paroi0)
			# * ==========================================================
			# TODO: Personnaliser les panneaux aux bouts (start et end)
			childrenUpdate(paroi0, edgeList)      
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
			setIdPanneaux(paroi0.childrenList, paroi0.panneauList)

		if paroiParam['dxf']['dxfElements'] == "panneaux":
			next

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
			pan.enrobage = paroi0.materiaux.beton.enrobage
			pan.epaisseur = paroi0.epaisseur    
		# * ==========================================================
		# TODO: Appliquer les longueurs spéciales
		# ? {'idList':	[36], 'length': 5.5}
		panLongSpec = paroiParam['panLongSpec']
		if (len(panLongSpec) > 0) & (paroiParam['dxf']['dxfElements'] == "edges"):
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
				panneauList = [x for x in paroi0.panneauList if x.id in val['idList']]
				for pan in panneauList:
					deplacement(pan, val)   
		
		# * ==========================================================
		# TODO: Write panneaux to listing
		listingTxt += listObj2json(paroi0.panneauList, classListing)
		listingTxt += ',\n'

		# * ==========================================================
		# TODO:  ******************** CAGE ***************************
		# * ==========================================================  
		# * ==========================================================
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
		# panModule = __import__('Input.' + projetName + '.panneau', globals(), locals(), ['panList'], -1)
		# panModule = __import__('panneau', globals(), locals(), ['panList'], 0)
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
		
		# * ==========================================================
		# TODO: Write cages to listing
		listingTxt += listObj2json(paroi0.cageList, classListing)
		if paroiParam['output']['buton']:
			listingTxt += ','
		listingTxt += '\n'


	# * ======================= RIDO - KREA ==========================
	# TODO: Résultats des fichiers LST Rido et calculer les armatures
	# * ==============================================================
	if paroiParam['output']['rido']:
		# * ==========================================================
		# TODO: Récupérer les résultats dans les fichiers LST
		print("\rRécupérer les résultats dans les modèles de calcul (RIDO, KREA...)...........")
		
		# for dispo in dispoParoiList:
		# 	for coupeName in dispo['coupeList']:
				
		for coupeName, coupeParam in paroiParam['coupes'].items():
			if coupeParam['calcul']:
				print(coupeName)
				if coupeParam['logiciel'] == "RIDO":
					from Parser.Coupe.Rido.coupeRIDO import coupeRIDO
					newCoupe = coupeRIDO(coupeParam)
					newCoupe.name = coupeName
					newCoupe.codesParam = []
					newCoupe.section = None
					
				elif coupeParam['logiciel'] == "KREA":
					from Parser.Coupe.Krea.coupeKREA import coupeKREA
					newCoupe = coupeKREA(coupeParam)
					newCoupe.name = coupeName
					newCoupe.getEtatList()
					
					# * ==========================================================
					# TODO: Calculer les armatures des panneaux
					if paroiParam['output']['arma']:
						print("\rCalculer les armatures de la coupe: ", newCoupe.name)
						from BA.Paroi.armaDispose import armaDispose
						from BA.Paroi.calculArmaKREA import calculArmaKREA

						
						armaDispose(newCoupe, paroiParam['armaDipose'])
						calculArmaKREA(newCoupe, coupeParam, BAmat(paroiParam['materiaux']['BA']), coupeParam['arma'])

				paroi0.coupeList[coupeName] = newCoupe
				
			# dispoParoiList = paroiParam['dispoParoiList']
			
			# print("\rCalculer les armatures des panneaux.................")
			# from BA.Paroi.armaParoi import armaParoi
			# armaParoi(dispoParoiList, paroi0.coupeList)

	# * =========================== COUPES ===========================
	# TODO: Coupes des panneaux et butons
	# * ==============================================================
	if paroiParam['output']['rido'] & paroiParam['output']['panneau']:
		# * ==========================================================
		# TODO: Coupe des panneaux
		for li in paroiParam['coupeCalculList']:
			for panId in li['panneaux']:
				if panId <= len(paroi0.panneauList):
					# * ==========================================================
					# TODO: Appliquer le nom de coupe des panneaux
					pan = paroi0.panneauList[panId-1]
					pan.coupe = li['coupe']
					# * ==========================================================
					# TODO: Get nombre de lits des appuis des panneaux
					coupe = paroi0.coupeList[pan.coupe[0]]
					# coupe = coupeList[pan.coupe]
					pan.litAppuiButons = coupe.litButons
					# print(pan.litAppuiButons)
					for i in range(len(pan.litAppuiButons)):
						pan.nButons.append(0)

	# * =========================== BUTONS ===========================
	# TODO: Disposition des butons et dimensionner
	# * ==============================================================
	if paroiParam['output']['rido'] & paroiParam['output']['panneau'] & paroiParam['output']['buton']:

		print("\rButons...............................................")
		from Core.getVal import getVal	
		from Paroi.Buton.buton import buton
		from Paroi.Buton.setCoordinate import setCoordinate
		
		# for coupe in coupeList:
		# 	print(coupe.name)
		# 	for appui in coupe.param.appuis:
		# 		print(appui.niveau)
		# 		for etat in coupe.etatsLimite:
		# 			for charge in appui.charge:
		# 				print(etat['name'], etat['coef'], charge['val'])
		
		id = 0
		for but in paroiParam['butonList']:
			id += 1
			for n in range(len(but['start']['lits'])):
				paroi0.butonList.append(buton(but))
				currentButon = paroi0.butonList[len(paroi0.butonList)-1]
				# * ================================================
				# TODO: set Id, label, lit
				currentButon.id = but['start']['lits'][n]*100 + id
				currentButon.label = 'B' + str(currentButon.id)
				currentButon.n = n+1
				# * ================================================
				# TODO: Lit dans RIDO
				currentButon.startBout.lit = but['start']['lits'][n]
				currentButon.endBout.lit = but['end']['lits'][n]
				# * ================================================
				# TODO: Panneaux
				currentButon.startBout.pan = paroi0.panneauList[but['start']['pan']-1]
				currentButon.startBout.pan.nButons[currentButon.startBout.lit-1] += 1
				currentButon.endBout.pan = paroi0.panneauList[but['end']['pan']-1]
				currentButon.endBout.pan.nButons[currentButon.endBout.lit-1] += 1
				setCoordinate(currentButon, paroi0, coupeList)
				# print(currentButon.startBout.lit, currentButon.startPoint.z, paroi0.panneauList[but['end']['pan']-1].id, paroi0.panneauList[but['end']['pan']-1].coupe, currentButon.endBout.lit, currentButon.endPoint.z)
				# * ================================================
				# TODO: Longueur, panneaux, angle
				currentButon.getLength()
				currentButon.getAngles()
				# * ================================================
				# TODO: Efforts et raideurs des butons à partir des fichiers LST Rido
				# @param chargeParam {'etat': 'FOND', 'sens': 'min' ou 'max'}
				currentButon.startBout.getKP(coupeList, but['start']['lits'][n], {'etat': 'FOND', 'sens': 'min'})
				currentButon.endBout.getKP(coupeList, but['end']['lits'][n], {'etat': 'FOND', 'sens': 'min'})
				# * ================================================
				# TODO: Dimensionner les platines
				currentButon.startBout.platine.getLength(currentButon.diametre, currentButon.startBout.angle)
				currentButon.endBout.platine.getLength(currentButon.diametre, currentButon.endBout.angle)
				# * ================================================
				# TODO: Valeurs spéciales
				# print(but['end'])
				if 'perso' in but['start']:
					currentButon.startBout.perso = but['start']['perso']
					# print(currentButon.startBout.perso)
				if 'perso' in but['end']:
					currentButon.endBout.perso = but['end']['perso']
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
			but.startBout.influence = but.startBout.pan.length / but.startBout.pan.nButons[currentButon.startBout.lit-1]
			but.endBout.influence = but.endBout.pan.length / but.endBout.pan.nButons[currentButon.endBout.lit-1]
			# * ================================================
			# TODO: Valeurs spéciales des butons (exemple: influence)
			getVal(but.startBout, but.startBout.perso)
			getVal(but.endBout, but.endBout.perso)
		
		# * ================================================
		# TODO: Dimensionner les butons
		from Paroi.Buton.dimButon import dimButon
		butonTableNote = dimButon(paroi0.butonList)

		from Core.Display.getTable import getTable
		table = getTable(butonTableNote, paroiParam['displayButonTable'])
		from Core.Json.table2json import table2json
		table2json(table, paroiParam['displayButonTable']['intro'], projetVerDir + 'tables\\butonPredim.json')
		from Parser.table2ODS import table2ODS
		table2ODS(table, projetVerDir + 'tables\\butonPredim.ods', "butonPredim")

		if paroiParam['displayButonTable']['show']:
			from Core.Display.displayCLI import displayCLI
			displayCLI(butonTableNote, [paroiParam['displayButonTable']])
			

		if paroiParam['output']['notes']:
			from Paroi.Buton.butonsTable import butonsTable
			
			from threading import Thread
			thread = Thread(target=butonsTable(butonTableNote, projetVerDir + 'notes\\NoteButons\\files\\') )
			thread.start()

		listingTxt += listObj2json(paroi0.butonList, classListing)
		listingTxt += '\n'

	# * ==========================================================
	# TODO:  *************** Listing elements ********************
	# * ==========================================================
	if paroiParam['output']['listing']:
		listingTxt += "\n}"
		with open(projetVerDir + 'tables\\listing.json', 'w') as out:
			out.write(listingTxt)	
		
	# * ======================= PORTANCE =====================
	# TODO: Vérification de portance de paroi
	# * ======================================================
	if paroiParam['output']['portance']:
		
		print("\rPortance...")
		if paroiParam['output']['panneau']:
			next
		else:
			next
		# from Input.readDxfMaubeuge import getDdcDxf
		# getDdcDxf = getDdcDxf()
		# getDdcDxf.readDXF(paroi0.panneauList, -0.26, 0.26)
		# # * =========================================	
		# # TODO: Répartir les charges
		# getDdcDxf.getDDCpanneaux(paroi0.panneauList)
		
		# # * =========================================
		# # TODO: Get pourcentage effective
		# for pan in paroi0.panneauList:
		# 	pass
		# 	# pan.getEffective(projet.portanceEffective)
			
		# for pan in paroi0.panneauList:
		# 	pan.fondation.optimiLongueur()
		# 	pan.AIpm = pan.fondation.inf


	# * ======================= FREECAD =====================
	# TODO: Plan FreeCAD
	if 'fileFCname' not in paroiParam.keys():
		fileFCname = projetVerDir + "plans\\" + projetName + '.FCStd'
	else:
		fileFCname = paroiParam['fileFCname']
	
	if not os.path.isfile(fileFCname):
		from FreeCADmods.loadFC import loadFC
		loadFC()
		import FreeCAD # , Arch

		# * ================================================
		# TODO: Creating FreeCAD file
		from FreeCADmods.createFCstd import createFCstd
		createFCstd(fileFCname)


	# * ======================= Résultats ==========================
	# TODO: Afficher les résultats
	# * ============================================================
	if paroiParam['output']['panneau'] & paroiParam['output']['results']:
		displayResults = paroiParam['displayResults']
		from Core.Display.getTable import getTable
		table = getTable(paroi0, displayResults[0])
		from Core.Json.table2json import table2json
		table2json(table, displayResults[0]['intro'], projetVerDir + 'tables\\resultsTable.json')
		from Parser.table2ODS import table2ODS
		table2ODS(table, projetVerDir + 'tables\\resultsTable.ods', "resultsTable")

		from Core.Display.displayCLI import displayCLI
		displayCLI(paroi0, displayResults)
		

	# * ======================= TEX - PDF =========================
	# TODO: Notes de calculs
	# * ===========================================================
	if paroiParam['output']['notes']:
		from Note.Tex.note import note
		for note1 in paroiParam['notes']['list']:
			noteClasse = note(note1)
			if 'dir' not in note1.keys():
				noteClasse.dir =  'notes/' + note1['nom']

			noteClasse.termes = importJson(noteClasse.dir + '/' + note1['termes'])
			noteClasse.delimiters = paroiParam['notes']['delimiters']
			noteClasse.param = note1['param']
			noteClasse.projet = paroi0
			noteClasse.getPdf()

	# if paroiParam['output']['notes']:
	# 	from Note.Tex.note import note
	# 	for note1 in paroiParam['notes']:
	# 		if note1['compile']:
	# 			noteClasse = note(note1)
	# 			if paroiParam['output']['panneau']:
	# 				noteClasse.paroi = paroi0
	# 			if 'dir' not in note1.keys():
	# 				noteClasse.dir = projetVerDir + note1['nom']
	# 			# noteClasse.nom = note1
	# 			# noteClasse.dir = projetVerDir + note1
	# 			# noteClasse.chapitres = note2['chapitres']             
	# 			# Import termes
	# 			noteClasse.termes = importJson(noteClasse.dir + '\\' + note1['termes'])
	# 			noteClasse.getPdf()

	print("Fin des calculs de la paroi")

	return True