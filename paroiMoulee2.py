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

	return param, paroiName

def paroiMoulee(param, paroiName, coupeName, edgeListe, phases, paramLST):
	import os
	import math

	from tableJson import tableJson
	projetParam = tableJson(param)
	paroiParam = param['panneautage'][paroiName]['coupes'][coupeName]

	from Core.Dict.getList import txt2List, list2txt
	etats = {
		etat: {
			'phasesTxt': list2txt(paroiParam[etat]),
			'phases': paroiParam[etat],
			'niveau': [],
	} for etat in ['CARA', 'FOND', 'ACC'] if etat in paroiParam.keys()}

	phasage = {'provisoire' : {}, 'service': {}, 'service ultime': {}, 'accidentel': {}}

	def phaseTxt(phase):
		return 'Phase' + str(phase['id']) + ": " + phase['description']

	# \paragraph{Phase travaux :}\mbox{}\\

	# {{phasageProvisoire}}

	# \paragraph{Phase service :}\mbox{}\\

	# {{phasageService}}

	# \paragraph{Phase service ultime :}\mbox{}\\

	# {{phasageServiceUltime}}

	# print(etats)
	niveauTranchantNul = paramLST['param']['ASpm']
	for e, etat in etats.items():

		if e == "CARA":
			for phase in phases:
				if phase['id'] in etat['phases']:
					phasage['service']['Phase ' + str(phase['id'])] = phase['description']
					niveauTranchantNul = min(niveauTranchantNul, phase['niveauVnul'])

		
		elif e == 'FOND':
			# print(etats['CARA']['phases'])
			if len(etats['CARA']['phases']) == 0:
				for phase in phases:
					if (phase['id'] in etat['phases']):
						phasage['provisoire']['Phase ' + str(phase['id'])] = phase['description']
			else:
				for phase in phases:
					if (phase['id'] in etat['phases']) & (phase['id'] < min(etats['CARA']['phases'])):
						phasage['provisoire']['Phase ' + str(phase['id'])] = phase['description']
				for phase in phases:
					if (phase['id'] in etat['phases']) & (phase['id'] > max(etats['CARA']['phases'])):
						phasage['service ultime']['Phase ' + str(phase['id'])] = phase['description']

		if e == "ACC":
			for phase in phases:
				if phase['id'] in etat['phases']:
					phasage['accidentel']['Phase ' + str(phase['id'])] = phase['description']

		for p in ['Mmax', 'Mmin', 'Vmax', 'Vmin', 'buteeSol1', 'buteeSol2', 'dMax', 'dTeteMax', 'p1Vmax', 'kranz']:
			# print(etat['phases'])
			if etat['phases'] == [0]:
				etat[p] = 0
			else:
				phases0 = [phase[p] for phase in phases if (phase['id'] in etat['phases']) & (p in phase.keys())]
				if len(phases0) > 0:
					if p in ['Mmin', 'Vmin', 'kranz']:
						etat[p] = min(phases0)
					else:
						etat[p] = max(phases0)
		
		# for p in [phase for phase in phases if (phase['id'] in etat['phases'])]:
		# 	etat['niveau'] += list(p['table'].keys())
		
		# etat['niveau'] = sorted(list(set(etat['niveau'])), reverse=True)
		# print(etat['niveau'])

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
	paroi0 = panneautage(paroiParam, edgeListe)
	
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

	"""
	if paramCoupe['logiciel'] == 'KREA':
		from Parser.Coupe.Krea.kreaK4P import kreaK4P
		K4P = kreaK4P(paramCoupe, paramCoupe['folder'] + '/' + coupeName + '.K4P')
		from Parser.Coupe.Krea.kreaSYN import kreaSYN
		SYN = kreaSYN(paramCoupe['folder'] + '/' + coupeName + '_SYNTHESE.xml')

		Ltotal = math.ceil(sum([pan.length for pan in paroi0.panneauList if pan.coupe == coupeName]))
		surface = math.ceil(sum([pan.length*(paramLST['param']['plateforme'] - float(K4P['inf'])) for pan in paroi0.panneauList if pan.coupe == coupeName]))
		forage = math.ceil(sum([pan.length*(paramLST['param']['plateforme'] - float(K4P['inf']))*paramCoupe['epaisseur'] for pan in paroi0.panneauList if pan.coupe == coupeName]))
		acier = math.ceil(sum([pan.length*(paramLST['param']['plateforme'] - float(K4P['inf']))*paramCoupe['epaisseur']*paramCoupe['ratio'] for pan in paroi0.panneauList if pan.coupe == coupeName])/1000.0)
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
			'ASpm': paramLST['param']['plateforme'],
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
	"""
	# if True:
	# from Parser.Coupe.Rido.donneesRidoJson import donneesRidoJson
	# output[coupeName] = donneesRidoJson(paramCoupe)
	# from RIDOLSTdonnees import RIDOLSTdonnees
	# from RIDOLSTtables import RIDOLSTtables

	# paramLST = RIDOLSTdonnees(paroiParam['folder'] + '/' + coupeName + '.LST')
	# phases = RIDOLSTtables(paroiParam['folder'] + '/' + coupeName + '.LST', paramLST)

	# etats = {
	# 	etat: {
	# 		'phasesTxt': paroiParam[etat],
	# 		'phases': txt2List(paroiParam[etat])
	# } for etat in ['CARA', 'FOND', 'ACC']}

	# for e, etat in etats.items():
		
	# 	for p in ['Mmax', 'Mmin', 'Vmax', 'buteeSol1', 'buteeSol2', 'dMax', 'dTeteMax']:
	# 		# print(etat['phases'])
	# 		if etat['phases'] == [0]:
	# 			etat[p] = 0
	# 		else:
	# 			etat[p] = max([phase[p] for phase in phases if (phase['id'] in etat['phases']) & (p in phase.keys())])

	Ltotal = math.ceil(sum([pan.length for pan in paroi0.panneauList]))
	surface = math.ceil(sum([pan.length*(paramLST['param']['plateforme'] - float(paramLST['param']['AIpm'])) for pan in paroi0.panneauList]))
	forage = math.ceil(sum([pan.length*(paramLST['param']['plateforme'] - float(paramLST['param']['AIpm']))*paramLST['param']['Eppm'] for pan in paroi0.panneauList]))
	acier = math.ceil(sum([pan.length*(paramLST['param']['ASpm'] - float(paramLST['param']['AIpm']))*paramLST['param']['Eppm']*paroiParam['ratio'] for pan in paroi0.panneauList])/1000.0)
	# if Ltotal > 0.1:
	# 	print(coupeName, "Epaisseur :", paramLST['param']['Eppm'], "(m), Ratio: ", paroiParam['ratio'], " (kg/m3), Longueur: ", Ltotal, " (m), Surface: ", surface, " (m2), Volume: ", forage, " (m3), Armatures: ", acier, " (t)" )

	DateRIO = os.path.getmtime(paroiParam['folder'] + '/' + coupeName + '.RIO')
	DateLST = os.path.getmtime(paroiParam['folder'] + '/' + coupeName + '.LST')

	if DateRIO > DateLST:
		print("Erreurs: résultats ne sont pas à jours pour la coupe: ", coupeName, " , RIO: ", strftime("%a %d %b %Y %H:%M:%S", gmtime(DateRIO)), " , LST: ", strftime("%a %d %b %Y %H:%M:%S", gmtime(DateLST)))
	
	
	from Geotech.renard import perteCharge, renard
	u = perteCharge({
		'd': paramLST['param']['TN'] - paramLST['param']['FF'],
		't': paramLST['param']['FF'] - paramLST['param']['AIpm'],
		'D': paramLST['param']['FF'] - paramLST['param']['AIpm'] + paroiParam['stabilite']['Dprenard']
	})
	
	surcharge = [charge['F'] for charge in paramLST['charges'] if charge['type']=='Caquot']

	if paroiParam['Renard']:
		# print(paramLST['couches'])
		paramRenard = renard(paramLST['couches'], {
			'zh': paramLST['param']['FF'],
			'zf': paramLST['param']['AIpm'],
			'zw1': paramLST['param']['EC'],
			'zw2': paramLST['param']['FF'] - 1.0,
			# 'i1': 1.0 - u['exacte'],
			# 'i2': u['exacte'],
			'u': u[paroiParam['stabilite']['perte']],
			'gammaE': 1.0,
			'surcharge': surcharge[0]
		})

	if paroiParam['Boulance']:
		from Geotech.boulance import boulance
		paramBoulance = boulance(paramLST['couches'], {
			'zh': paramLST['param']['FF'],
			'zf': paramLST['param']['AIpm'],
			'zw1': paramLST['param']['EC'],
			'zw2': paramLST['param']['FF'] - 1.0,
			# 'i1': 1.0 - u['exacte'],
			# 'i2': u['exacte'],
			'u': u[paroiParam['stabilite']['perte']],
			'gammaE': 1.0,
			'surcharge': surcharge[0]
		})
	
	if "debit" in paroiParam['stabilite'].keys():
		from Geotech.davidenkoff import davidenkoff, debit
		d1 = paramLST['param']['TN'] - paramLST['param']['AIpm']
		d2 = paramLST['param']['FF'] - paramLST['param']['AIpm']
		T1 = d1 + paroiParam['stabilite']['Dprenard']
		T2 = d2 + paroiParam['stabilite']['Dprenard']
		b = paroiParam['stabilite']['debit']['B']/2

		phi1, phi2 = davidenkoff(d1/T1, d2/T2, T2/b)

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
			'H': paramLST['param']['EC'] - paramLST['param']['FF'],
			'substratum': paramLST['param']['AIpm'] - (T1 - d1)
		},
		** paroiParam['stabilite']['debit'],
		}

		paramDavidenkoff['debit(m3/h)'] = round(debit(paramDavidenkoff)*10.0)/10.0

	output = {
		**paramLST,
		**coupeDict,
		# **paramRenard,
		**etats
	}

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
	tirants = [appui for appui in paramLST['appuis'] if appui['type']=='tirant']
	for pan in paroi0.panneauList:
		# paramCoupe = projetParam['coupes'][pan.coupe]

		polyTirants = []
		for i, tir in enumerate(tirants):
			poly = []
			nTirants = math.ceil(pan.length/tir['espacement'])
			cos = math.cos(math.radians(tir['angle']))
			for n in range(nTirants):
				poly.append(pan.getTirantLine((2*n+1)/nTirants/2.0, (tir['Lu']-tir['Ls']/2)*cos, tir['Ls']*cos))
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
			'typePan': pan.typePan, # cons, prim, ferm
			'appuis': paramLST['appuis'],
			'polyTirants': polyTirants,
			'poly': pan.getPolyline(),
			'param': paramLST
			},
			**paramLST['param']
		})
		# print(tirant)
		
		for i in range(4):
			Xmin = min(data['panneaux'][-1]['poly'][2*i], Xmin)
			Xmax = max(data['panneaux'][-1]['poly'][2*i], Xmax)
			Ymin = min(data['panneaux'][-1]['poly'][2*i+1], Ymin)
			Ymax = max(data['panneaux'][-1]['poly'][2*i+1], Ymax)
		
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
			'length': pan.length,
			'x': pan.x,
			'y': pan.y,
			'poly': pan.getPolyline()
		})
		
	data['butons'] = dict()
	output['butonList'] = []

	# print(output['coupes'][paroi0.butonList[0].startBout.pan.coupe]['appuis'])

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

	import math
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
		
		# Vérification tirants
		Atoront = 150.0	# mm
		# ftk = 1860.0	# MPa
		f01k = 1670.0	# MPa
		Felastique = Atoront*f01k/10000.0	# t

		effortTirants = '/'.join(["{:.2f}".format(tir['FELU']) for tir in tirants])
		capaTirantsProv = '/'.join(["{:.2f}".format(0.75*Felastique*tir['nToront']) for tir in tirants])
		capaTirantsDef = '/'.join(["{:.2f}".format(0.6*Felastique*tir['nToront']) for tir in tirants])
		
		from Parser.CSV.rapportCSV import rapportCSV
		rapportJson = rapportCSV(paroiParam['coucheList'])
		rapport = dict()

		from Geotech.couche import couche
		from Geotech.couche import getInfCouche
		for key in rapportJson.keys():
			sondage1 = []
			for coucheParam in rapportJson[key]:
				couche1 = couche(coucheParam)
				sondage1.append(couche1)
			getInfCouche(sondage1)
			rapport[key] = sondage1

		from Geotech.tirant import tirant
		typeTirant = "IGU"
		if "typeTirant" in paroiParam.keys():
			typeTirant = paroiParam['typeTirant']
		capaTirantsSols = '/'.join(["{:.2f}".format(tirant(rapport, tir, typeTirant, 0.18)) for tir in tirants])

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
		"inf": paramLST['param']['AIpm'],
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

	from Parser.CSV.rapportCSV import rapportCSV
	rapportJson = rapportCSV(paroiParam['coucheList'])
	rapport = dict()

	# "coucheList": {
    #     "SP1": "C:/Users/mnnguyen/Documents/Gcpm/users/ngoc2012/Rouen-Rondeaux/Ind0/SP1.csv"
    # },

	from Geotech.couche import couche
	from Geotech.couche import getInfCouche
	for key in rapportJson.keys():
		sondage1 = []
		for coucheParam in rapportJson[key]:
			# print(coucheParam)
			couche1 = couche(coucheParam)
			sondage1.append(couche1)
		getInfCouche(sondage1)
		rapport[key] = sondage1
	
	newPieu.rapport = rapport
	for sondage in newPieu.sondages:
		newPieu.coucheList = rapport[sondage]
		for c in newPieu.coucheList:
			c.getParam(newPieu)
	
	newPieu.getPortance()

	newPieu.fck = param['materiaux']['beton']['fck']
	newPieu.getFckEff()

	coupeDict =  {
		'GENERAL': {
			'nom': coupeName,
			'Lcoupe(m)': round(Ltotal),
			'Surcharge(t/m2)': surcharge[0],
			'Epaisseur(m)': paramLST['param']['Eppm'],
			'Plateforme': paramLST['param']['plateforme'],
			'TN': paramLST['param']['TN'],
			'ASpm': paramLST['param']['ASpm'],
			'AIpm': paramLST['param']['AIpm'],
			'FF': paramLST['param']['FF'],
			'EB': paramLST['param']['EB'],
			'EC': paramLST['param']['EC'],
			'EH': paramLST['param']['EH'],
			'EE': paramLST['param']['EE'],
			'Hparoi(m)': round((paramLST['param']['ASpm'] - paramLST['param']['AIpm'])*100.0)/100.0,
			'Profondeur de fouille (m)': round((paramLST['param']['plateforme'] - paramLST['param']['FF'])*100.0)/100.0,
			'nPanneaux': len(paroi0.panneauList),
			'LpanMax(m)': max([pan.length for pan in paroi0.panneauList]),
			'VpanMax(m3)': round(max([pan.length for pan in paroi0.panneauList])*paramLST['param']['Eppm']*(paramLST['param']['plateforme'] - paramLST['param']['AIpm'])*10.0)/10.0,
			'LpanTotal(m)': round(sum([pan.length for pan in paroi0.panneauList])*10.0)/10.0,
			'Surface(m2)': surface,
			'Volume(m3)': forage,
			'Ratio(kg/m3)': paroiParam['ratio'],
			'Acier(t)': acier,
		},
		'GRADIENT HYDRAULIQUE': {
			'u_infinie': round(u['exacte']*1000.0)/1000.0,
			'u_finie(*)': round(u['finie']*1000.0)/1000.0,
		}	
	}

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

	if "debit" in paroiParam['stabilite'].keys():
		coupeDict['DEBIT'] = paramDavidenkoff
	
	coupeDict['CAPACITE PORTANTE'] = {
		'typeFondation': "FB",
		'Ce': newPieu.Ce,
		'sup': newPieu.sup,
		'niveauTranchantNul': niveauTranchantNul,
		'supEff': round(newPieu.supEff*100.0)/100.0,
		'sondages': '|'.join(paroiParam['coucheList']),
		'capaPieu(t/m)': round(newPieu.val['CARA']['COMP']/10.0*10.0)/10.0,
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
	

	# print(data['butons'])
	output['panneautage'] = data
	output['type'] = "PMP"
	output['nPhases'] = len(phases)
	output['recap'] = coupeDict
	if paroiParam['Renard']:
		output['renard'] = paramRenard['couches']
	if paroiParam['Boulance']:
		output['boulance'] = paramBoulance['couches']
	# output['graph'] = paroiParam['graph']
	from importJson import importJson
	output['graphStyle'] = importJson(paroiParam['graphStyle'])
	output['etats'] = etats
	output['phases'] = phases
	output['model'] = paramLST
	
	output['materiaux'] = projetParam['materiaux']
	from BA.Materiaux.beton import setClasseResistance
	output['materiaux']['beton']['classeResistance'] = setClasseResistance(projetParam['materiaux']['beton']['fck'])
	output['phasage'] = phasage
	output['phasageText'] = phasageText
	output['portance'] = [newPieu]
	# for phase in phases:
	# 	print(phase['appuis'])
	# print(etats)

	# print(output['recap']['RENARD'])
	# print(output['phasage']['provisoire'])
	for appui in paramLST['appuis']:
		if appui['type'] == 'dalle':
			appui['Kc'] = 2.0*appui['K']
			
	output['dalle'] = [appui for appui in paramLST['appuis'] if appui['type']=='dalle']
	
	return output

if __name__ == "__main__":
	param, paroiName = main()
	paroiMoulee(param, paroiName)