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

	"""
	# * ========================== PANNEAU ===========================
	# TODO: Panneaux, cages, butons
	# * ==============================================================
	folder = param['panneautage'][paroiName]['rido']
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

	return param, paroiName

from getEtats import getEtats

def getNiveauTranchantNul(intial, etats, phases):
	niveauTranchantNul = intial
	for e, etat in etats.items():
		if e in ["CARA", 'EB', 'EC', 'EH', 'EE']:
			for phase in phases:
				if phase['id'] in etat['phases']:
					niveauTranchantNul = min(niveauTranchantNul, phase['niveauVnul'])
	return niveauTranchantNul

def getRapport(coucheList):
	rapport = dict()
	from readCsv import readCsvList
	from Geotech.couche import couche
	from Geotech.couche import getInfCouche
	lesTypeSols = ["argile-limons",   "sable-grave", "craie", "marnes-et-calcaire-marneux","roche-alteree-et-fragmentee"]
	for sondage in coucheList.keys():
		rapport[sondage] = []
		for coucheParam in readCsvList(coucheList[sondage], startLine=3):
			coucheParam['typeSol'] = lesTypeSols[coucheParam['typeSol']-1]
			coucheParam['ancrage'] = coucheParam['ancrage'] != 0
			# print(coucheParam)
			couche1 = couche(coucheParam)
			rapport[sondage].append(couche1)
		getInfCouche(rapport[sondage])

	return rapport

def paroiMoulee(param, paroiParam, paroiName, coupeName, edgeListe, phases, paramLST, chargeList):
	import os
	import math

	from tableJson import tableJson
	projetParam = tableJson(param)
	# paroiParam = param['panneautage'][paroiName]['coupes'][coupeName]
	#paroiParam = {
	#	**param['panneautage'][paroiName]['coupes'][coupeName],
	#	**paroiParam,
	#}

	from Core.Dict.getList import txt2List, list2txt
	
	# def phaseTxt(phase):
	# 	return 'Phase' + str(phase['id']) + ": " + phase['description']

	etats, phasage = getEtats(paroiParam, phases)
	niveauTranchantNul = getNiveauTranchantNul(paramLST['param']['ASpm'], etats, phases)
	
	for etat in ['CARA', 'FOND', 'ACC']:
		for appui in paramLST['appuis']:
			appui[etat] = 0.0
	
	# for phase in phases:
	# 	print(phase['id'], phase['dMax'])

	# phases[-1]['appuis'].append({
    #     'id': tableRow[15],
    #     'niveau': niveau,
    #     'charge': float(tableRow[16]),
    #     'deplacement': float(lastRow[1]),
    #     'K': 0.0
    # })
	for e, etat in etats.items():
		if e in ['EB', 'EC', 'EH', 'EE']:
			e = 'CARA'
		for phase in phases:
			if phase['id'] in etat['phases']:
				for appui1 in phase['appuis']:
					for appui2 in paramLST['appuis']:
						if appui1['id'] == appui2['id']:
							appui2[e] = min(appui2[e], appui1['charge'])
				# phasage['service']['Phase ' + str(phase['id'])] = phase['description']
				# niveauTranchantNul = min(niveauTranchantNul, phase['niveauVnul'])

	from getPhasageText import getPhasageText
	phasageText = getPhasageText(phasage)

	# \paragraph{Phase service :}\mbox{}\\
	from Parser.Coupe.Rido.coupeRIDOdict import coupeRIDO
	coupeRIDOsolli = coupeRIDO(paramLST, phases, etats, paramLST['param']['Eppm'])

	# print(coupeRIDOsolli)

	data = dict()
	data['paroiName'] = paroiName
	data['coffrage'] = [{'start': {'x': edge[0]['x'], 'y': edge[0]['y']}, 'end': {'x': edge[1]['x'], 'y': edge[1]['y']} } for edge in edgeListe]
	
	from panneautage import panneautage
	paroiParam = {
		**paroiParam,
		**{
			'coupeName': coupeName,
			'benneListJson': projetParam['benneList'],
			'enrobage': projetParam['materiaux']['beton']['enrobage'],
			'epaisseur': paramLST['param']['Eppm'],
			'dxfElements': param['panneautage'][paroiName]['dxfElements']
		}
	}
	
	#paroi0 = panneautage(param, paroiParam, edgeListe)
	from Paroi.Paroi.paroi import paroi
	paroi0 = paroi(paroiParam)
	
	# if paroiParam['verifSection']:

	# 	from dispoArmaSectionT import dispoArmaSectionT
	# dispoArma = dispoArmaSectionT([a for a in armaDispo if a['Coupe'] == coupeName], B, h, ep, projetParam['materiaux']['beton']['enrobage']/100.0, 12.0)

	def mailleR(B, h, maille = 0.1):
		import math
		nx1 = math.ceil(B/maille)
		xi1 = B/nx1
		ny1 = math.ceil(h/maille)
		yi1 = h/ny1
		elements = []
		si1 = xi1*yi1
		for ix in range(nx1):
			for iy in range(ny1):
				elements.append({'x': (ix + 0.5)*xi1, 'y': (iy + 0.5)*yi1, 'section': si1})

		return elements

	def mecaProp(elements):
		surface = sum([e['section'] for e in elements])
		cdg = {
			'x': sum([e['x']*e['section'] for e in elements])/surface,
			'y': sum([e['y']*e['section'] for e in elements])/surface
		}
		inertie = {
			'x': sum([pow(e['x'] - cdg['x'], 2)*e['section'] for e in elements])/surface,
			'y': sum([pow(e['y'] - cdg['y'], 2)*e['section'] for e in elements])/surface
		}
		return {'surface': surface, 'cdg': cdg, 'inertie': inertie}

	coupe = {}

	from BA.Materiaux.fckEff import getFckEff
	coupe['fckEff'] = getFckEff({
		'fck': projetParam['materiaux']['beton']['fck'],
		'typeFondation': 'FB',
		'B': paramLST['param']['Eppm'],
		'L': paramLST['param']['plateforme']-paramLST['param']['AIpm'],
		'arme': True,
		'controleRenforce': False
	})

	if paroiParam['verifSection']:
		print("Vérification des sections rectangles:")
		
		# Disposition des armatures
		def dispoArmaSectionR(dispo, ep, enrobage):
			from BA.bar import encombrBar
			nMax = max([a['n'] for a in paroiParam['arma']])
			B = nMax/round(nMax)
			dHA = B/round(nMax)
			dispoArma = []
			x0 = 0.0
			xi = B/round(nMax)
			for a in paroiParam['arma']:
				if a['Cote'] == "T":
					dispoArma += [{
						**a,
						**{
							'x': x0 + (i+0.5)*xi,
							'y': enrobage + encombrBar(a['HA'])/2000.0,
							'section': math.pi*a['HA']*a['HA']/4.0/1000000.0
						}
					} for i in range(round(nMax))]
				
				elif a['Cote'] == "F":
					dispoArma += [{
						**a,
						**{
							'x': x0 + (i+0.5)*xi,
							'y': ep - (enrobage + encombrBar(a['HA'])/2000.0),
							'section': math.pi*a['HA']*a['HA']/4.0/1000000.0
						}
					} for i in range(round(nMax))]
			
			for i, b in enumerate(dispoArma):
				b['id'] = i+1
				b['fa'] = {etat: 0.0 for etat in ['FOND', 'CARA', 'ACC', 'QP']}
				b['effectif'] = 1.0

			return dispoArma, B
		
		from BA.bar import encombrBar

		dispoArma, B = dispoArmaSectionR(paroiParam['arma'], paramLST['param']['Eppm'], projetParam['materiaux']['beton']['enrobage']/100.0 + encombrBar(12.0)/1000.0)

		from BA.Materiaux.beton import setFck
		# print(mecaProp(mailleT(B, h, ep)))
		elements = mailleR(B, paramLST['param']['Eppm'])
		section = mecaProp(elements)
		# print(B, paramLST['param']['Eppm'], section)
		# for a in dispoArma:
		# 	print(a)

		section['beton'] = elements
		section['arma'] = dispoArma
		section['materiaux'] = {
			# 'beton': getDictObj(beton0, ['fcd', 'n', 'k', 'ecu1', 'ecu2', 'ec1', 'ec2']),
			'beton': {**coupe['fckEff'], **setFck(coupe['fckEff']['fck'])},
			'arma': projetParam['materiaux']['arma']
		}
		for p in ['Eb', 'diagramme']:
			section['materiaux']['beton'][p] = projetParam['materiaux']['beton'][p]

		from Parser.Coupe.Rido.coupeRIDOdict import coupeRIDO
		solli = coupeRIDO(paramLST, phases, etats, paramLST['param']['Eppm'])
		
		section['boucle'] = 200
		from BA.Section.verifDict import verifDict
		from BA.Paroi.getSectionEffectif import getSectionEffectif

		recouvrement = projetParam['materiaux']['recouvrement']

		
		from BA.Section.armELU import armELU
		from BA.Section.armELS import armELS

		unite = 10.0
		for etatName, etat in solli.items():
			HAlist= set([a['HA'] for a in dispoArma])

			solli[etatName]['fa'] = {'terre': [], 'fouille': [], 'min': {str(a): 0.0 for a in HAlist}}
			solli[etatName]['fb'] = {'terre': [], 'fouille': [], 'max': 0.0}
			solli[etatName]['eb'] = {'terre': [], 'fouille': [], 'max': 0.0}
			solli[etatName]['Af'] = []
			solli[etatName]['At'] = []

			if etatName == "FOND":
				coef = 1.35
			else:
				coef = 1.00

			for i, m in enumerate(etat['MmaxDecale']):
				for a in dispoArma:
					# getSectionEffectif(niveau, nivSup, nivInf, Lf)
					Lf = recouvrement['n'][recouvrement['phi'].index(a['HA'])]*a['HA']/1000.0
					a['effectif'] = getSectionEffectif(etat['niveau'][i], a['sup'], a['inf'], Lf)

				out = verifDict(section, charge={
					'etat': etatName,
					'Mx': coef*m*10.0*B,
					'My': 0.0,
					'N': 0.0
				})
				
				for i, a in enumerate(dispoArma):
					a['fa'][etatName] = min(a['fa'][etatName], round(out['fa'][i]*10.0)/10.0)
					solli[etatName]['fa']['min'][str(a['HA'])] = min(solli[etatName]['fa']['min'][str(a['HA'])], out['faMin'])
					solli[etatName]['fb']['max'] = max(solli[etatName]['fb']['max'], out['fbMax'])
					solli[etatName]['eb']['max'] = max(solli[etatName]['eb']['max'], out['ebMax'])
				
				solli[etatName]['fa']['terre'].append(out['faMin'])
				solli[etatName]['fb']['terre'].append(out['fbMax'])
				solli[etatName]['eb']['terre'].append(out['ebMax'])

				# print(m, etat['MminDecale'][i])
				out = verifDict(section, charge={
					'etat': etatName,
					'Mx': coef*etat['MminDecale'][i]*10.0*B,
					'My': 0.0,
					'N': 0.0
				})

				for i, a in enumerate(dispoArma):
					a['fa'][etatName] = min(a['fa'][etatName], round(out['fa'][i]*10.0)/10.0)
					solli[etatName]['fa']['min'][str(a['HA'])] = min(solli[etatName]['fa']['min'][str(a['HA'])], out['faMin'])
					solli[etatName]['fb']['max'] = max(solli[etatName]['fb']['max'], out['fbMax'])
					solli[etatName]['eb']['max'] = max(solli[etatName]['eb']['max'], out['ebMax'])
				
				solli[etatName]['fa']['fouille'].append(out['faMin'])
				solli[etatName]['fb']['fouille'].append(out['fbMax'])
				solli[etatName]['eb']['fouille'].append(out['ebMax'])

				# Hafouille = [a for a in paroiParam['arma'] if (a['sup'] > etat['niveau'][i]) & (a['inf'] < etat['niveau'][i])]
				# diaFmax = max([a['HA'] for a in Hafouille])
				# # Moment minimal: armatures côté fouille
				# if (-coupeRIDOsolli[etatName]['MminDecale'][i]*unite) > 0.1:
				# 	if etatName in ["FOND", "ACC"]:
				# 		(A, Ap) = armELU(-coupeRIDOsolli[etatName]['MminDecale'][i]*unite/1000.0, 
				# 			1.0, 
				# 			paramLST['param']['Eppm'], 
				# 			paramLST['param']['Eppm'] - projetParam['materiaux']['beton']['enrobage']/100.0 - encombrBar(12.0)/1000.0 - encombrBar(diaF['max'])/2000.0, 
				# 			coupe['fckEff']['fcd'][etatName], 
				# 			projetParam['materiaux']['arma']['fyd'][etatName],
				# 			paramCoupe['EaEb']
				# 		)
					
				# 	if etatName in ["CARA", "QP", "FREQ"]:
				# 		(A, Ap) = armELS(-coupeRIDOsolli[etatName]['MminDecale'][i]*unite/1000.0,
				# 			1.0, 
				# 			paramLST['param']['Eppm'], 
				# 			paramLST['param']['Eppm'] - projetParam['materiaux']['beton']['enrobage']/100.0 - encombrBar(paramCoupe['diaTrans'])/1000.0 - encombrBar(diaF['max'])/2000.0, 
				# 			0.6*coupe['fckEff']['fck'], 
				# 			# saDTU(diametre, fck, fe=500.0, aggressive = False, niveau = "EB", printTAB = False)
				# 			# diametre: diametre minimal de la bar
				# 			saDTU(diaF['min'], coupe['fckEff']['fck'], projetParam['materiaux']['arma']['fyk'], aggressive = False, niveau = "EB", printTAB = False),
				# 			paramCoupe['EaEb']
				# 		)
					
				# 	etat['Af'][i] = max(etat['Af'][i], A)
				# 	etat['At'][i] = min(etat['At'][i], -Ap)
				# 	solli[etatName]['Af'].append(A)
				# 	solli[etatName]['Af'].append(A)
				# else:
				# 	solli[etatName]['Af'].append(0.0)
				# # Moment maximal: armatures côté terre
				# if (coupeRIDOsolli[etatName]['MmaxDecale'][i]*unite) > 0.1:
				# 	if etatName in ["FOND", "ACC"]:
				# 		(A, Ap) = armELU(coupeRIDOsolli[etatName]['MmaxDecale'][i]*unite/1000.0, 
				# 			1.0, 
				# 			paramLST['param']['Eppm'], 
				# 			paramLST['param']['Eppm'] - projetParam['materiaux']['beton']['enrobage']/100.0 - encombrBar(paramCoupe['diaTrans'])/1000.0 - encombrBar(diaT['max'])/2000.0, 
				# 			coupe['fckEff']['fcd'][etatName], 
				# 			projetParam['materiaux']['arma']['fyd'][etatName],
				# 			paramCoupe['EaEb']
				# 		)
					
				# 	if etatName in ["CARA", "QP", "FREQ"]:
				# 		(A, Ap) = armELS(coupeRIDOsolli[etatName]['MmaxDecale'][i]*unite/1000.0,
				# 			1.0, 
				# 			paramLST['param']['Eppm'], 
				# 			paramLST['param']['Eppm'] - projetParam['materiaux']['beton']['enrobage']/100.0 - encombrBar(paramCoupe['diaTrans'])/1000.0 - encombrBar(diaT['max'])/2000.0, 
				# 			0.6*coupe['fckEff']['fck'], 
				# 			# saDTU(diametre, fck, fe=500.0, aggressive = False, niveau = "EB", printTAB = False)
				# 			# diametre: diametre minimal de la bar
				# 			saDTU(diaF['min'], coupe['fckEff']['fck'], projetParam['materiaux']['arma']['fyk'], aggressive = False, niveau = "EB", printTAB = False),
				# 			paramCoupe['EaEb']
				# 		)
					
				# 	etat['At'][i] = min(etat['At'][i], -A)
				# 	etat['Af'][i] = max(etat['Af'][i], Ap)

		# from BA.Paroi.armaRido import calculArmaRido
		# from BA.Paroi.DispoParoi.dispoParoi import dispoParoi
		# from BA.Paroi.coupe import plotEtatListDict, enveloppeArma, plotContrainte
		# from BA.Paroi.verifArmaRido import verifArmaRido
		# from BA.Paroi.Coupe.plotEtatArm import plotEtatArm
		# from BA.Paroi.Coupe.plotXib import plotXib

		from Parser.Coupe.Rido.plotEtatListDict import plotEtatList
		from Parser.Coupe.Rido.plotContrainteDict import plotContrainteA, plotContrainteB
		from Parser.Coupe.Rido.plotXibDict import plotXib

		plotEtatList(solli, coupeName, param['panneautage'][paroiName]['rido'] + "/" + coupeName + "_M.pdf", show=False)
		plotContrainteA(solli, coupeName, param['panneautage'][paroiName]['rido'] + "/" + coupeName + "_sa.pdf",  show=False)
		plotContrainteB(solli, coupeName, param['panneautage'][paroiName]['rido'] + "/" + coupeName + "_sb.pdf",  show=False)
		plotXib(solli, coupeName, param['panneautage'][paroiName]['rido'] + "/" + coupeName + "_eb.pdf",  show=False)

	# for etatName, etat in etats.items():
	# 	if etatName in paramCoupe.keys():
	# 		etat['niveau'] = coupeRIDOsolli[etatName]['niveau']
	# 		etat['outputT'] = []
	# 		etat['Af'] = []
	# 		etat['At'] = []
	# 		etat['Amin'] = Amin
	# 		for i, niveau in enumerate(coupeRIDOsolli[etatName]['niveau']):

	# 			etat['Af'].append(0.0)
	# 			etat['At'].append(0.0)

	# 			diaF = diabarList(niveau, arma['barListF'])
	# 			diaT = diabarList(niveau, arma['barListT'])

	# 			cote = ""
				

	# ====================================================================================
	# +++++++++++++++++++++++++++++++ RECAPITULATIF ++++++++++++++++++++++++++++++++++++++
	coupeList = list(set([pan.coupe for pan in paroi0.panneauList]))
	# print(coupeList)
	# print("Récapitulatif par coupes: ")

	coupeDict = dict()
	coupeTxt = ""
	output = {'coupes': {}}
	import os
	from time import gmtime, strftime

	Ltotal = math.ceil(sum([pan.length for pan in paroi0.panneauList]))
	surface = math.ceil(sum([pan.length*(paramLST['param']['plateforme'] - paramLST['param']['AIpmH']) for pan in paroi0.panneauList]))
	forage = math.ceil(sum([pan.length*(paramLST['param']['plateforme'] - paramLST['param']['AIpmH'])*paramLST['param']['Eppm'] for pan in paroi0.panneauList]))
	acier = math.ceil(sum([pan.length*(paramLST['param']['ASpm'] - float(paramLST['param']['AIpm']))*paramLST['param']['Eppm']*paroiParam['ratio'] for pan in paroi0.panneauList])/1000.0)
	# if Ltotal > 0.1:
	# 	print(coupeName, "Epaisseur :", paramLST['param']['Eppm'], "(m), Ratio: ", paroiParam['ratio'], " (kg/m3), Longueur: ", Ltotal, " (m), Surface: ", surface, " (m2), Volume: ", forage, " (m3), Armatures: ", acier, " (t)" )

	DateRIO = os.path.getmtime(param['panneautage'][paroiName]['rido'] + '/' + coupeName + '.RIO')
	DateLST = os.path.getmtime(param['panneautage'][paroiName]['rido'] + '/' + coupeName + '.LST')

	if DateRIO > DateLST:
		print("Erreurs: résultats ne sont pas à jours pour la coupe: ", coupeName, " , RIO: ", strftime("%a %d %b %Y %H:%M:%S", gmtime(DateRIO)), " , LST: ", strftime("%a %d %b %Y %H:%M:%S", gmtime(DateLST)))
	
	
	stabilite = param['stabilite'][paroiParam['stabiliteType']]
	from Geotech.renard import perteCharge, renard
	u = perteCharge({
		'd': paramLST['param']['TN'] - paramLST['param']['FF'],
		't': paramLST['param']['FF'] - paramLST['param']['AIpm'],
		'D': paramLST['param']['FF'] - paramLST['param']['AIpm'] + stabilite['Dprenard']
	})
	
	surcharge = [charge['F'] for charge in paramLST['charges'] if (charge['type']=='Caquot') | (charge['type']=='Graux')]
	if len(surcharge) == 0:
		surcharge0 = 0.0
	else:
		surcharge0 = surcharge[0]

	if paroiParam['Renard']:
		# print(paramLST['couches'])
		paramRenard = renard(paramLST['couches'], {
			'zh': paramLST['param']['FF'],
			'zf': paramLST['param']['AIpmH'],
			'zw1': paramLST['param']['EC'],
			'zw2': paramLST['param']['FF'] - 1.0,
			# 'i1': 1.0 - u['exacte'],
			# 'i2': u['exacte'],
			'u': u[stabilite['perte']],
			'gammaE': 1.0,
			'surcharge': surcharge0
		})

	if paroiParam['Boulance']:
		from Geotech.boulance import boulance
		paramBoulance = boulance(paramLST['couches'], {
			'zh': paramLST['param']['FF'],
			'zf': paramLST['param']['AIpmH'],
			'zw1': paramLST['param']['EC'],
			'zw2': paramLST['param']['FF'] - 1.0,
			# 'i1': 1.0 - u['exacte'],
			# 'i2': u['exacte'],
			'u': u[stabilite['perte']],
			'gammaE': 1.0,
			'surcharge': surcharge0
		})
	
	if "debit" in stabilite.keys():
		from Geotech.davidenkoff import davidenkoff, debit
		d1 = paramLST['param']['TN'] - paramLST['param']['AIpmH']
		d2 = paramLST['param']['FF'] - paramLST['param']['AIpmH']
		T1 = d1 + stabilite['Dprenard']
		T2 = d2 + stabilite['Dprenard']
		b = stabilite['debit']['B']/2

		phi1, phi2 = davidenkoff(d1/T1, d2/T2, T2/b)

		niveauEAU = paramLST['param']['EC']
		if "E" in stabilite['debit'].keys():
			niveauEAU = paramLST['param'][stabilite['debit']["E"]]

		paramDavidenkoff = {
			**{
			'd1': d1,
			'T1': T1,
			'd1/T1': round(d1/T1*1000.0)/1000.0,
			'd2': d2,
			'T2': T2,
			'd2/T2': round(d2/T2*1000.0)/1000.0,
			'b': b,
			'T2/b': round(T2/b*1000.0)/1000.0,
			'phi1': round(phi1*1000.0)/1000.0,
			'phi2': round(phi2*1000.0)/1000.0,
			"niveauEAU": niveauEAU,
			'H': round((niveauEAU - paramLST['param']['FF'])*1000.0)/1000.0,
			'substratum': paramLST['param']['AIpmH'] - (T1 - d1)
			# 'substratum': paramLST['param']['AIpm'] - (T1 - d1)
		},
		** stabilite['debit'],
		}

		paramDavidenkoff['debit(m3/h)'] = round(debit(paramDavidenkoff)*10.0)/10.0

	output = {
		**paramLST,
		**coupeDict,
		# **paramRenard,
		**etats
	}

	# data['edges'] = [{'id': edge.id, 'start': {'x': edge.start.x, 'y': edge.start.y}, 'end': {'x': 	edge.end.x, 'y': edge.end.y} } for edge in paroi0.edgeList]
	data['type'] = 'PMP'
	data['panneaux'] = []
	# Xmin = paroi0.edgeList[0].start.x
	# Ymin = paroi0.edgeList[0].start.y
	# Xmax = paroi0.edgeList[0].start.x
	# Ymax = paroi0.edgeList[0].start.y

	
	Ltirant = 0.0
	Lscellement = 0.0
	nTirantsTotal = 0
	tirants = [appui for appui in paramLST['appuis'] if appui['type']=='tirant']
	for pan in paroi0.panneauList:
		# paramCoupe = projetParam['coupes'][pan.coupe]

		polyTirants = []
		for i, tir in enumerate(tirants):
			poly = []
			nTirants = math.ceil(pan.length/tir['espacement'])
			cos = math.cos(math.radians(tir['angle']))
			for n in range(nTirants):
				poly.append(pan.getTirantLine((2*n+1)/nTirants/2.0, (tir['Lu']-tir['Ls']/2)*cos, tir['Ls']*cos, param['panneautage'][paroiName]['coteTirant']))
			polyTirants.append(poly)

		data['panneaux'].append({
			**{
			'id': pan.id,
			'label': pan.label,
			'length': pan.length,
			'coupe': pan.coupe,
			'type': paroiParam['type'],
			'x': pan.x,
			'y': pan.y,
			'start': {'x': pan.start.x, 'y': pan.start.y},
			'end': {'x': pan.end.x, 'y': pan.end.y},
			'rotZ': pan.rotZ,
			# 'typePan': pan.typePan, # cons, prim, ferm
			'typePan': 'cons', # cons, prim, ferm
			'appuis': paramLST['appuis'],
			'polyTirants': polyTirants,
			'poly': pan.getPolyline(),
			'param': paramLST,
			'fckEff': coupe['fckEff']
			},
			**paramLST['param']
		})
		# print(tirant)
		
		# for i in range(4):
		# 	Xmin = min(data['panneaux'][-1]['poly'][2*i], Xmin)
		# 	Xmax = max(data['panneaux'][-1]['poly'][2*i], Xmax)
		# 	Ymin = min(data['panneaux'][-1]['poly'][2*i+1], Ymin)
		# 	Ymax = max(data['panneaux'][-1]['poly'][2*i+1], Ymax)
		
	# print("Longueur totale des tirants: ", Ltirant)
	# print("Longueur totale de scellement: ", Lscellement)
	# print("Nombre total des tirants: ", nTirantsTotal)
	
	txt = "Id,Length\n"
	for pan in paroi0.panneauList:
		txt += str(pan.id) + ',' + str(pan.length) + '\n'
	filename = paroiParam['coupeFolder'] + '/' + paroiName + '_pans_output.csv'
	with open(filename, "w") as f:
		f.write(txt)
	print("File csv: %s created" % filename)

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

	filename = param['panneautage'][paroiName]['rido'] + '/' + paroiName + '_appuis_output.csv'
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
			'length': pan.length,
			'x': pan.x,
			'y': pan.y,
			'poly': pan.getPolyline()
		})
		
	data['butons'] = dict()
	output['butonList'] = []
	output['errors'] = []
	output['avertissments'] = []

	# print(output['coupes'][paroi0.butonList[0].startBout.pan.coupe]['appuis'])

	# data['canvas'] = {
	# 	'x': {
	# 		'max': Xmax,
	# 		'min': Xmin
	# 	},
	# 	'y': {
	# 		'max': Ymax,
	# 		'min': Ymin
	# 	}
	# }

	rapport = getRapport(paroiParam['coucheList'])
	# rapport = getRapport(paroiParam['sondages'])

	import math
	# print(paramLST['appuis'])
	tirants = [appui for appui in paramLST['appuis'] if appui['type']=='tirant']
	if len(tirants) > 0:
		nTirants = [0 for t in tirants]
		for pan in paroi0.panneauList:
			for i, tir in enumerate(tirants):
				nTirants[i] += math.ceil(pan.length/tir['espacement'])
		
		
		LlLs = '/'.join(["{:.1f}-{:.1f}".format(tir['Lu']-tir['Ls']/2, tir['Ls']) for tir in tirants])
		ntorontPhi = '/'.join(["{:.1f}-{:d}".format(tir['angle'], tir['nToront']) for tir in tirants])
		LscellementTotal = sum([n*tir['Ls'] for n, tir in zip(nTirants, tirants)])
		LtirantTotal = sum([n*(tir['Lu']+tir['Ls']/2) for n, tir in zip(nTirants, tirants)])
		espTirant = '/'.join(["{:.2f}".format(tir['espacement']) for tir in tirants])
		niveauxTirants = '/'.join(["{:.2f}".format(tir['niveau']) for tir in tirants])
		nivSupTirants = '/'.join(["{:.2f}".format(tir['niveau'] - (tir['Lu'] - tir['Ls']/2)*math.sin(math.radians(tir['angle']))) for tir in tirants])
		nivInfTirants = '/'.join(["{:.2f}".format(tir['niveau'] - (tir['Lu'] + tir['Ls']/2)*math.sin(math.radians(tir['angle']))) for tir in tirants])
		precontrainteTirants = '/'.join(["{:.2f}".format(tir['pre']) for tir in tirants])
		
		for i, tir in enumerate(tirants):
			tir['nTirants'] = nTirants[i]
		

		# Vérification tirants
		Atoront = 150.0	# mm2
		ftk = 1860.0	# MPa
		f01k = 1670.0	# MPa
		Felastique = Atoront*f01k/10000.0	# t
		#Felastique = Atoront*ftk/10000.0	# t

		effortTirants = '/'.join(["{:.2f}".format(tir['FELU']) for tir in tirants])
		capaTirantsProv = '/'.join(["{:.2f}".format(0.75*Felastique*tir['nToront']) for tir in tirants])
		capaTirantsDef = '/'.join(["{:.2f}".format(0.6*Felastique*tir['nToront']) for tir in tirants])
		
		for i, tir in enumerate(tirants):
			tir['capaProvService'] = 0.75*Felastique*tir['nToront']
			tir['capaProvDefinitif'] = 0.6*Felastique*tir['nToront']
			print(abs(tir['FELU']), tir['capaProvService'])

			if (abs(tir['FELU']) > tir['capaProvService']):
				output['errors'].append("Effort tirant du lit " + str(i+1) + " (" + str(abs(tir['FELU'])) + ") dépasse la limite (acier) " + str(tir['capaProvService']))
				print("Effort tirant du lit " + str(i+1) + " (" + str(abs(tir['FELU'])) + ") dépasse la limite (acier) " + str(tir['capaProvService']))
			
			if (abs(tir['FELU']) <= 0.75*Felastique*(tir['nToront']-1)):
				output['avertissments'].append("Effort tirant du lit " + str(i+1) + " (" + str(abs(tir['FELU'])) + ") n'est pas optimisé, la limite élastique (" + str(tir['nToront']-1) + " toronts): " + str(0.75*Felastique*(tir['nToront']-1)))

		# from Parser.CSV.rapportCSV import rapportCSV
		# rapportJson = rapportCSV(paroiParam['coucheList'])

		from Geotech.tirant import tirant
		typeTirant = "IGU"
		if "typeTirant" in paroiParam.keys():
			typeTirant = paroiParam['typeTirant']
		diaTirant = 0.18
		if "diaTirant" in paroiParam.keys():
			diaTirant = paroiParam['diaTirant']


		for i, tir in enumerate(tirants):
			# print(tir['Lu'], tir['Ls'])
			tir['qsTotal'], tir['rapport'] = tirant(rapport, tir, typeTirant, diaTirant)

			# print(tir['FELU'], tir['qsTotal'])
			if (abs(tir['FELU']) > tir['qsTotal']):
				output['errors'].append("Effort tirant du lit " + str(i+1) + " (" + str(abs(tir['FELU'])) + ") dépasse la limite (sols) " + str(tir['qsTotal']))
			if (abs(tir['FELU']) < 0.9*tir['qsTotal']):
				output['avertissments'].append("Effort tirant du lit " + str(i+1) + " (" + str(abs(tir['FELU'])) + ") n'est pas optimisé, la limite (sols): " + str(tir['qsTotal']))
			if (abs(tir['FELU']) < (abs(tir['pre']) + 10.0)):
				output['avertissments'].append("La précontrainte ("+ str(tir['pre']) + ") du tirant du lit " + str(i+1) + " (" + str(abs(tir['FELU'])) + ") n'est pas optimisé")
			
			if (abs(tir['FELU']) > (abs(tir['pre']) + 10.0)):
				output['avertissments'].append("La précontrainte ("+ str(tir['pre']) + ") du tirant du lit " + str(i+1) + " (" + str(abs(tir['FELU'])) + ") est trop faible")

			if (tir['Lu']-tir['Ls']/2) < 5.0:
				print("Longueur libre du tirant du lit " + str(i+1) + " ("+ str(tir['Lu']-tir['Ls']/2) + ") est inférieure à 5m")
				output['avertissments'].append("Longueur libre du tirant du lit " + str(i+1) + " ("+ str(tir['Lu']-tir['Ls']/2) + ") est inférieure à 5m")


		capaTirantsSols = '/'.join(["{:.2f}".format(tir['qsTotal']) for tir in tirants])

		# output = {
		# 	**output,
		# 	**{
		# 	'nTirants': sum(nTirants),
		# 	"typeTirant": typeTirant,
		# 	'espTirant': espTirant,
		# 	'nLitsTirant': len(tirants),
		# 	'niveauxTirants': niveauxTirants,
		# 	'Ll-Ls': LlLs,
		# 	'nivSupTirants': nivSupTirants,
		# 	'nivInfTirants': nivInfTirants,
		# 	'phi-nToront': ntorontPhi,
		# 	'precontrainteTirants(t)': precontrainteTirants,
		# 	'LscellementTotal(m)': LscellementTotal,
		# 	'LtirantTotal(m)': LtirantTotal,
		# 	'effortTirants': effortTirants,
		# 	'capaTirantsProv': capaTirantsProv,
		# 	'capaTirantsDef': capaTirantsDef,
		# 	'capaTirantsSols': capaTirantsSols,
		# }}

	for appui in paramLST['appuis']:
		if appui['type']=='buton':
			if (abs(appui['FELU']) < (abs(appui['pre']) + 5.0)):
				output['avertissments'].append("La précontrainte ("+ str(appui['pre']) + ") du buton du lit " + str(appui['lit']) + " (" + str(abs(appui['FELU'])) + ") n'est pas optimisé")

			if (abs(appui['FELU']) > (abs(appui['pre']) + 10.0)):
				output['avertissments'].append("La précontrainte ("+ str(appui['pre']) + ") du buton du lit " + str(appui['lit']) + " (" + str(abs(appui['FELU'])) + ") est trop faible")
			
			for appui0 in paramLST['appuis']:
				if (appui0['type']=='dalle') & (appui0['montage'] < appui['demontage']) & (appui0['niveau'] > appui['niveau']):
					output['avertissments'].append("La dalle au niveau " + str(appui0['niveau']) + " est mise en oeuvre (en phase "+ str(appui0['montage']) + ") avant le démontage du buton au niveau " + str(appui['niveau']) + " (en phase" + str(appui['demontage']) + ")")
	# Calcul armatures
	from BA.Paroi.calculArmaRIDODict import calculArmaRIDO
	paroiParam['unite'] = paramLST['param']['unite']
	# print(etats)
	# etats = calculArmaRIDO(projetParam, paroiParam, coupeName, paramLST, etats, coupeRIDOsolli)

	# ===================================================
	# Capacité portante
	from Pieu.pieuCirc import pieuCirc

	newPieu = pieuCirc({
		"typeFondation" : "FB",
        "norme": "EC",
        "pointe": True,
		"diametre": paramLST['param']['Eppm'],
        "plateforme": paramLST['param']['plateforme'],
        "sup": paramLST['param']['ASpm'],
        "supEff": min(niveauTranchantNul, paramLST['param']['FF'] - 0.5),
		"inf": paramLST['param']['AIpmH'],
        "defautImpl" : 0.1,     
        "defautIncl" : 0.02,
        "controleRenforce" : False,
        "nivAncrageMini": paramLST['param']['FF'] - 1.0,
        "sondages": list(paroiParam['coucheList'].keys()),
        "maillage": 100.0,
        "mailleNiveau": 0.1,
        "tauxMax": 0.98,
        "arma": True,
        "barTrans": {
            "diaTaux": 0.4,
            "espTaux": 15.0
        },
        "excentrement": 0.0,
        "portance": True,
        "diaMini": False
	})

	newPieu.section = paramLST['param']['Eppm']
	newPieu.perimetre = 2.0

	newPieu.rapport = rapport
	for sondage in newPieu.sondages:
		newPieu.coucheList = rapport[sondage]
		for c in newPieu.coucheList:
			c.getParam(newPieu)
	
	newPieu.getPortance()
	chargeList0 = []
	from Charges.charge import charge
	for c in chargeList:
		if (c['etat'] in ['EB', 'EH']):
			c['etat'] = 'CARA'
		if (c['etat'] == 'EE'):
			c['etat'] = 'ACC'
		chargeList0.append(charge(c))
	newPieu.getTauxTravail(chargeList0)

	# print(chargeList)
	if newPieu.tauxTravail > 1.0:
		while newPieu.tauxTravail > 1.0:
			newPieu.inf -= 0.1
			newPieu.tauxTravail = 0.0
			# newPieu.getPortance()
			newPieu.getTauxTravail(chargeList0)
			# print(newPieu.inf, newPieu.tauxTravail, newPieu.val['CARA']['TRAC'])
			# print(newPieu.val)

		print("**************** Niveau bas pour la portance :", coupeName, newPieu.inf)
		newPieu.inf = paramLST['param']['AIpmH']
		newPieu.getPortance()
		newPieu.getTauxTravail(chargeList0)

	# print("inf =", newPieu.inf, ", taux = ", newPieu.tauxTravail, ", supEff = ", newPieu.supEff)
	newPieu.fck = param['materiaux']['beton']['fck']
	newPieu.getFckEff()

	# print(newPieu.fck_eff)
	Vbeton = math.ceil(sum([pan.length*(paramLST['param']['ASpm'] - paramLST['param']['AIpmH'])*paramLST['param']['Eppm'] for pan in paroi0.panneauList]))
	# acier = math.ceil(Vbeton*paroiParam['ratio']/1000.0)
	# print(newPieu.fck_eff)
	Amin = 16.7*(paramLST['param']['Eppm'] - param['materiaux']['beton']['enrobage']/100.0 - 0.015)

	if len(surcharge) > 0:
		surcharge0 = surcharge[0]
	else:
		surcharge0 = 0.0

	coupeDict =  {
		'GENERAL': {
			'nom': coupeName,
			'nom1': paroiParam['coupeName1'],
			'Lcoupe(m)': round(Ltotal),
			'Surcharge(t/m2)': surcharge0,
			'Epaisseur(m)': paramLST['param']['Eppm'],
			'Plateforme': paramLST['param']['plateforme'],
			'TN': paramLST['param']['TN'],
			'ASpm': paramLST['param']['ASpm'],
			'AIpm': paramLST['param']['AIpm'],
			'AIpmH': paramLST['param']['AIpmH'],
			'FF': paramLST['param']['FF'],
			'EB': paramLST['param']['EB'],
			'EC': paramLST['param']['EC'],
			'EH': paramLST['param']['EH'],
			'EE': paramLST['param']['EE'],
			'Hparoi(m)': round((paramLST['param']['ASpm'] - paramLST['param']['AIpmH'])*100.0)/100.0,
			'Profondeur de fouille (m)': round((paramLST['param']['plateforme'] - paramLST['param']['FF'])*100.0)/100.0,
			'nPanneaux': len(paroi0.panneauList),
			#'LpanMax(m)': max([pan.length for pan in paroi0.panneauList]),
			#'VpanMax(m3)': round(max([pan.length for pan in paroi0.panneauList])*paramLST['param']['Eppm']*(paramLST['param']['plateforme'] - min(paramLST['param']['AIpm'], paramLST['param']['AIpmH']))*10.0)/10.0,
			#'LpanTotal(m)': round(sum([pan.length for pan in paroi0.panneauList])*10.0)/10.0,
			#'Surface(m2)': surface,
			#'Volume(m3)': forage,
			#'VolumeBeton(m3)': Vbeton,
			#'Ratio(kg/m3)': paroiParam['ratio'],
			#'Acier(t)': acier,
			'Amin(cm2/m)': Amin,
			'Vmax': 1.35*max(etats['FOND']['Vmax'], -etats['FOND']['Vmin']),
			'VRdc': max(0.23*pow(newPieu.fck_eff,0.5), 0.12*(1+pow(200/(paramLST['param']['Eppm']-0.1)/100,0.5))*pow(100*0.00167*newPieu.fck_eff,1/3))*(paramLST['param']['Eppm']-0.1)*100.0
			# 'x': sum([pan.length*pan.x for pan in paroi0.panneauList])/Ltotal,
			# 'y': sum([pan.length*pan.y for pan in paroi0.panneauList])/Ltotal,
		},
		'GRADIENT HYDRAULIQUE': {
			'u_infinie': round(u['exacte']*1000.0)/1000.0,
			'u_finie(*)': round(u['finie']*1000.0)/1000.0,
		}	
	}

	# print(coupeDict['GENERAL']['Vmax'])

	# forage = math.ceil(sum([pan.length*(paramLST['param']['plateforme'] - float(paramLST['param']['AIpm']))*paramLST['param']['Eppm'] for pan in paroi0.panneauList]))
	# acier = math.ceil(sum([pan.length*(paramLST['param']['ASpm'] - float(paramLST['param']['AIpm']))*paramLST['param']['Eppm']*paroiParam['ratio'] for pan in paroi0.panneauList])/1000.0)

	if paroiParam['Renard']:
		coupeDict['RENARD'] = {
			'i1': round((1 - u['exacte'])*1000.0)/1000.0,
			'i2': round(u['exacte']*1000.0)/1000.0,
			'EC': paramLST['param']['EC'],
			'qdst_surcharge': round(paramRenard['qdst']['surcharge']*100.0)/100.0,
			'qdst_eau': round(paramRenard['qdst']['eau']*100.0)/100.0,
			'qdst_sol': round(paramRenard['qdst']['sol']*100.0)/100.0,
			'qdst_total': round(paramRenard['qdst']['total']*100.0)/100.0,
			'sv2k': round(paramRenard['sv2k']*100.0)/100.0,
			'phi': paramRenard['coucheBas']['phi'],
			'C': paramRenard['coucheBas']['C'],
			'Nq': round(paramRenard['Nq']*100.0)/100.0,
			'NqC': round(paramRenard['NqC']*100.0)/100.0,
			'qstb1': round(paramRenard['qstb1']*10.0)/10.0,
			'taux': round(paramRenard['taux1']*1000.0)/1000.0,
		}

	if paroiParam['Boulance']:
		coupeDict['BOULANCE'] = {
			'u': round(u['exacte']*1000.0)/1000.0,
			'zw1': round(paramBoulance['zw1']*100.0)/100.0,
			'zw2': round(paramBoulance['zw2']*100.0)/100.0,
			'qdst': round(paramBoulance['qdst']*100.0)/100.0,
			'sv2k': round(paramBoulance['sv2k']*100.0)/100.0,
			'taux': round(paramBoulance['taux']*1000.0)/1000.0,
		}

	if "debit" in stabilite.keys():
		coupeDict['DEBIT'] = paramDavidenkoff
	
	coupeDict['CAPACITE PORTANTE'] = {
		'typeFondation': "FB",
		'Ce': newPieu.Ce,
		'sup': newPieu.sup,
		'niveauTranchantNul': niveauTranchantNul,
		'supEff': round(newPieu.supEff*100.0)/100.0,
		'sondages': '|'.join(paroiParam['coucheList']),
		'capaPieu(t/m)CARA': round(newPieu.val['CARA']['COMP']/10.0*10.0)/10.0,
		'capaPieu(t/m)FOND': round(newPieu.val['FOND']['COMP']/10.0*10.0)/10.0,
	}

	if len(tirants) > 0:
		# print(nTirants)
		coupeDict['TIRANTS'] = {
			'nTirants': '/'.join([str(n) for n in nTirants]),
			'typeTirant': typeTirant,
			'espTirant(m)': espTirant,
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
			'sondages': '|'.join(paroiParam['coucheList']),
			'capaTirantsSols': capaTirantsSols,
			'diaTirant': diaTirant,
		}

		# coupeDict['VERIFICATION LIERNE'] = {
		# 	'lierneProfils': ','.join(['2x' + l for l in lierneProfils]),
		# 	'sAcier': ','.join(["{:.2f}".format(l) for l in sAcierLiernes]),
		# 	'derversement': ','.join(["{:.2f}".format(l) for l in deversLiernes]),
		# 	# 'nuance': 'S' + str(getNuance(max(sAcierLiernes)*max(deversLiernes))),
		# 	'nuance': 'S' + str(paramCoupe['lierne']),
		# 	'Ltotal': round(LtotalLiernes*100.0)/100.0,
		# 	'poidsTotal(t)': round(poidsLiernes*100.0)/100.0
		# }
	
	
	# print(paroiParam)
	# print(coupeDict.keys())
	# print(newPieu)
	# print(data['butons'])
	output['panneautage'] = data
	output['type'] = "PMP"
	output['nPhases'] = len(phases)
	output['recap'] = coupeDict
	output['chargeList'] = chargeList
	if paroiParam['Renard']:
		output['renard'] = paramRenard['couches']
	if paroiParam['Boulance']:
		output['boulance'] = paramBoulance['couches']
	# output['graph'] = paroiParam['graph']
	from importJson import importJson
	output['graphStyle'] = importJson(param['panneautage'][paroiName]['graphStyle'])
	output['etats'] = etats
	output['phases'] = phases
	output['model'] = paramLST
	output['paroiParam'] = paroiParam
	# print(paroiParam.keys())
	
	output['materiaux'] = projetParam['materiaux']
	from BA.Materiaux.beton import setClasseResistance
	output['materiaux']['beton']['classeResistance'] = setClasseResistance(projetParam['materiaux']['beton']['fck'])
	output['phasage'] = phasage
	output['phasageText'] = phasageText
	output['portance'] = [newPieu]
	
	#for appui in paramLST['appuis']:
	#	if appui['type'] == 'dalle':
	#		print(appui['niveau'], appui['K'])
	#		appui['KL'] = 0.5*appui['K']

	#print(paramLST['appuis'])
	# output['appuis'] = paramLST['appuis']		
	output['dalles'] = [appui for appui in paramLST['appuis'] if appui['type']=='dalle']
	#print(output['dalles'])
	output['butons'] = [appui for appui in paramLST['appuis'] if appui['type']=='buton']
	# print(output['butons'])
	output['tirants'] = tirants
	output['appuisText'] = ""
	if len(output['tirants']) > 0: 
		output['appuisText'] = str(len(output['tirants'])) + " lits de tirants"
	if len(output['butons']) > 0:
		if len(output['butons']) > 0:
			output['appuisText'] = " et "
		output['appuisText'] = str(len(output['butons'])) + " lits de butons métalliques provisoires"

	appuisNiveaux = [appui['niveau'] for appui in paramLST['appuis'] if (appui['type']=='buton') | (appui['type']=='tirant')]
	output['appuisNiveaux'] = ', '.join([str(n) for n in appuisNiveaux])

	output['recapTxt'] = r"\begin{itemize}"
	output['recapTxt'] += "\item Déplacement maximal en tête (" + str(paramLST['param']['ASpm']) + ") de la paroi: " + str(etats['FOND']['dTeteMax']) + "mm ;\n"
	output['recapTxt'] += "\item Déplacement maximal de la paroi: " + str(etats['FOND']['dMax']) + "mm ;\n"
	output['recapTxt'] += "\item Butée de sols maximale: " + str(etats['FOND']['buteeSol2']) + " ;\n"

	#print("paroiMoulee", str(paroiParam['deplacements']).split(';'))
	#if paroiParam['deplacements'] != 'X':
	#	for d in str(paroiParam['deplacements']).split(';'):
	#		output['recapTxt'] += "Déplacement au niveau " + d + " de la paroi en phase de service: $" + str(etats['CARA']['dTeteMax']) + "$mm \\\\ \n"

	output['conclusion'] = {}
	if "CARA" in etats:
		if 'dTeteMax' in etats['CARA']:
			output['recapTxt'] += "Déplacement maximal en tête (" + str(paramLST['param']['ASpm']) + ") de la paroi en phase de service: $" + str(etats['CARA']['dTeteMax']) + "$mm \\\\ \n"
			output['recapTxt'] += "Déplacement maximal de la paroi en phase de service: $" + str(etats['CARA']['dMax']) + "mm  \\\\ \n"
			output['recapTxt'] += "Butée de sols en phase de service: " + str(etats['CARA']['buteeSol2']) + "\\\\ \n"

			output['conclusion']['dTeteMaxCARA'] = round(etats['CARA']['dTeteMax']*10.0)/10.0
			output['conclusion']['dMaxCARA'] = round(etats['CARA']['dMax']*10.0)/10.0
			output['conclusion']['buteeCARA'] = etats['CARA']['buteeSol2']
			output['conclusion']['contrainteBeton'] = 0.0
			output['conclusion']['contrainteBetonMax'] = 0.0
	
	if "EH" in etats:
		if 'dTeteMax' in etats['EH']:
			output['recapTxt'] += "\item Déplacement maximal en tête (" + str(paramLST['param']['ASpm']) + ") de la paroi en phase de service: " + str(max(etats['EH']['dTeteMax'], etats['EB']['dTeteMax'])) + "mm ;\n"
			output['recapTxt'] += "\item Déplacement maximal de la paroi en phase de service: " + str(max(etats['EH']['dMax'],etats['EB']['dMax'])) + "mm ;\n"
			output['recapTxt'] += "\item Butée de sols en phase de service: " + str(max(etats['EH']['buteeSol2'], etats['EB']['buteeSol2'])) + ". \n"

			output['conclusion']['dTeteMaxCARA'] = round(max(etats['EH']['dTeteMax'], etats['EB']['dTeteMax'])*10.0)/10.0
			output['conclusion']['dMaxCARA'] = round(max(etats['EH']['dMax'], etats['EB']['dMax'])*10.0)/10.0
			output['conclusion']['buteeCARA'] = max(etats['EH']['buteeSol2'], etats['EB']['buteeSol2'])
			output['conclusion']['contrainteBeton'] = 0.0
			output['conclusion']['contrainteBetonMax'] = 0.0
			if 'rayon' in paroiParam.keys():
				output['conclusion']['contrainteBeton'] = output['conclusion']['dMaxCARA']/1000.0*20000.0/paroiParam['rayon']
				output['conclusion']['contrainteBetonMax'] = coupe['fckEff']['fck']*0.3

	output['recapTxt'] += r"\end{itemize}"

	output['conclusion']['dTeteMaxFOND'] = round(etats['FOND']['dTeteMax']*10.0)/10.0
	output['conclusion']['dMaxFOND'] = round(etats['FOND']['dMax']*10.0)/10.0
	output['conclusion']['buteeFOND'] = etats['FOND']['buteeSol2']
	

	# print("paroiMoulee", output['etats'].keys())
	# print("paroiMoulee", output['etats'])
	#print("paroiMoulee", output['errors'])
	#print("paroiMoulee", output.keys())
	#print("paroiMoulee", output['recap'])
	return output

if __name__ == "__main__":
	param, paroiName = main()
	paroiMoulee(param, paroiName)
