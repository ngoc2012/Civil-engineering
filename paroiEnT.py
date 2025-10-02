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

def paroiEnT(param, paroiName, coupeName, edgeListe):
	import os
	import math

	from tableJson import tableJson
	projetParam = tableJson(param)
	paroiParam = param['panneautage'][paroiName]['coupes'][coupeName]

	from RIDOLSTdonnees import RIDOLSTdonnees
	from RIDOLSTtables import RIDOLSTtables

	paramLST = RIDOLSTdonnees(paroiParam['folder'] + '/' + coupeName + '.LST')
	phases = RIDOLSTtables(paroiParam['folder'] + '/' + coupeName + '.LST', paramLST)
	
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

	# print(etats)
	niveauTranchantNul = paramLST['param']['ASpm']
	for e, etat in etats.items():

		if e == "CARA":
			for phase in phases:
				if phase['id'] in etat['phases']:
					phasage['service']['Phase ' + str(phase['id'])] = phase['description']
					niveauTranchantNul = min(niveauTranchantNul, phase['niveauVnul'])

		
		elif e == 'FOND':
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

	data = dict()
	data['paroiName'] = paroiName
	data['coffrage'] = [{'start': {'x': edge[0]['x'], 'y': edge[0]['y']}, 'end': {'x': edge[1]['x'], 'y': edge[1]['y']} } for edge in edgeListe]
	
	paroiParam = {
		**paroiParam,
		**{
			'benneListJson': projetParam['benneList'],
			'enrobage': projetParam['materiaux']['beton']['enrobage'],
			'epaisseur': paramLST['param']['Eppm'],
			'dxfElements': param['panneautage'][paroiName]['dxfElements']
		}
	}

	def distancePoint(pointList):
		return pow(pow((pointList[0]['x'] - pointList[1]['x']),2)+pow((pointList[0]['y'] - pointList[1]['y']),2), 0.5)
	
	


	# .append({
	# 	**{
	# 	'id': pan.id,
	# 	'label': pan.label,
	# 	'length': pan.length,
	# 	'coupe': pan.coupe,
	# 	'type': paroiParam['type'],
	# 	'x': pan.x,
	# 	'y': pan.y,
	# 	'rotZ': pan.rotZ,
	# 	'typePan': pan.typePan, # cons, prim, ferm
	# 	'appuis': paramLST['appuis'],
	# 	'polyTirants': polyTirants,
	# 	'poly': pan.getPolyline(),
	# 	'param': paramLST
	# 	},
	# 	**paramLST['param']
	# })

	
	DateRIO = os.path.getmtime(paroiParam['folder'] + '/' + coupeName + '.RIO')
	DateLST = os.path.getmtime(paroiParam['folder'] + '/' + coupeName + '.LST')

	if DateRIO > DateLST:
		from time import gmtime, strftime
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
		# **coupeDict,
		# **paramRenard,
		**etats
	}

	# ====================================================================
	data['cages'] = []
	# for pan in panneaux:
	# 	data['cages'].append({
	# 		'id': pan["id"],
	# 		# 'label': pan["label"],
	# 		# 'length': pan.length,
	# 		# 'x': pan.x,
	# 		# 'y': pan.y,
	# 		# 'poly': pan.getPolyline()
	# 	})
		
	data['butons'] = dict()
	output['butonList'] = []

	# print(output['coupes'][paroi0.butonList[0].startBout.pan.coupe]['appuis'])

	import math
	tirants = [appui for appui in paramLST['appuis'] if appui['type']=='tirant']
	if len(tirants) > 0:
		nTirants = [0 for t in tirants]
		for pan in panneaux:
			for i, tir in enumerate(tirants):
				nTirants[i] += math.ceil(pan['B']/tir['espacement'])
			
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

	# Calcul armatures
	# from BA.Paroi.calculArmaRIDODict import calculArmaRIDO
	# paroiParam['unite'] = paramLST['param']['unite']
	# etats = calculArmaRIDO(projetParam, paroiParam, coupeName, paramLST, etats, coupeRIDOsolli)

	# unité de la coupe de calcul
	unite = 1.0
	if paramLST['param']['unite'] == 't':
		unite = 10.0

	from BA.Materiaux.saDTU import saDTU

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
	# print("FckEff = ", coupe['fckEff'])
	# from BA.Materiaux.beton import beton
	# beton0 = beton(projetParam['materiaux']['beton'])
	
	# print("Contrainte béton fcd à FOND : ", coupe['fckEff']['fcd']['FOND'])

	# from BA.Paroi.armaDisposeDict import armaDispose
	# arma = armaDispose(coupeName, projetParam['armaDipose'])
	# print(arma)
	

	def getDictObj(o, attr):
		d = {}
		for a in attr:
			d[a] = getattr(o, a)
		return d

	def mailleT(B, h, ep, maille = 0.1):
		import math
		nx1 = math.ceil(B/maille)
		xi1 = B/nx1
		ny1 = math.ceil(ep/maille)
		yi1 = ep/ny1
		elements = []
		si1 = xi1*yi1
		for ix in range(nx1):
			for iy in range(ny1):
				elements.append({'x': (ix + 0.5)*xi1, 'y': (iy + 0.5)*yi1, 'section': si1})
		
		nx2 = math.ceil(ep/maille)
		xi2 = ep/nx2
		ny2 = math.ceil(h/maille)
		yi2 = h/ny2
		si2 = xi2*yi2
		for ix in range(nx2):
			for iy in range(ny2):
				elements.append({'x': B/2 - ep/2 + (ix + 0.5)*xi2, 'y': ep + (iy + 0.5)*yi2, 'section': si2})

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

	B = paramLST['param']['B']
	h = paramLST['param']['h']
	ep = paramLST['param']['Eppm']

	from dispoArmaSectionT import dispoArmaSectionT
	dispoArma = dispoArmaSectionT(paroiParam['arma'], B, h, ep, projetParam['materiaux']['beton']['enrobage']/100.0, 12.0)

	solli = []
	if paroiParam['verifSection']:
		
		print("Vérification des section en T:")
		from BA.Materiaux.beton import setFck
		# print(mecaProp(mailleT(B, h, ep)))
		elements = mailleT(B, h, ep)
		section = mecaProp(elements)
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
		solli = coupeRIDO(paramLST, phases, etats, ep + h)
		
		# print(solli.keys())
		# print(coupeRIDOsolli['CARA']['MmaxDecale'])

		section['boucle'] = 200
		from BA.Section.verifDict import verifDict
		from BA.Paroi.getSectionEffectif import getSectionEffectif

		recouvrement = projetParam['materiaux']['recouvrement']

		for etatName, etat in solli.items():
			

			HAlist= set([a['HA'] for a in dispoArma])

			solli[etatName]['Mterre'] = []
			solli[etatName]['Mfouille'] = []
			solli[etatName]['fa'] = {'terre': [], 'fouille': [], 'min': {str(a): 0.0 for a in HAlist}}
			solli[etatName]['fb'] = {'terre': [], 'fouille': [], 'max': 0.0}
			solli[etatName]['eb'] = {'terre': [], 'fouille': [], 'max': 0.0}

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
					# solli[etatName]['fa']['min'][str(a['HA'])] = min(solli[etatName]['fa']['min'][str(a['HA'])], out['faMin'])
					solli[etatName]['fb']['max'] = max(solli[etatName]['fb']['max'], out['fbMax'])
					solli[etatName]['eb']['max'] = max(solli[etatName]['eb']['max'], out['ebMax'])
				
				solli[etatName]['Mterre'].append(coef*m*10.0*B)
				solli[etatName]['fa']['terre'].append(out['faMin'])
				solli[etatName]['fb']['terre'].append(out['fbMax'])
				solli[etatName]['eb']['terre'].append(out['ebMax'])

				out = verifDict(section, charge={
					'etat': etatName,
					'Mx': coef*etat['MminDecale'][i]*10.0*B,
					'My': 0.0,
					'N': 0.0
				})

				for i, a in enumerate(dispoArma):
					a['fa'][etatName] = min(a['fa'][etatName], round(out['fa'][i]*10.0)/10.0)
					# solli[etatName]['fa']['min'][str(a['HA'])] = min(solli[etatName]['fa']['min'][str(a['HA'])], out['faMin'])
					solli[etatName]['fb']['max'] = max(solli[etatName]['fb']['max'], out['fbMax'])
					solli[etatName]['eb']['max'] = max(solli[etatName]['eb']['max'], out['ebMax'])
				
				solli[etatName]['Mfouille'].append(coef*etat['MminDecale'][i]*10.0*B)
				solli[etatName]['fa']['fouille'].append(out['faMin'])
				solli[etatName]['fb']['fouille'].append(out['fbMax'])
				solli[etatName]['eb']['fouille'].append(out['ebMax'])

		for etatName, etat in solli.items():
			print(etatName, solli[etatName]['fa']['min'], solli[etatName]['fb']['max'], solli[etatName]['eb']['max'])

		# print("vérif arma section", dispoArma[0]['HA'], dispoArma[0]['section']*100.0*100.0)

		from BA.Section.dxfSection import dxfSection
		dxfSection({
			'beton': [(0, 0), (B, 0), (B, ep), (B/2.0 + ep/2.0, ep), (B/2.0 + ep/2.0, ep+h), (B/2.0 - ep/2.0, ep+h), (B/2.0 - ep/2.0, ep), (0, ep), (0, 0)],
			'arma': dispoArma,
			'elements': elements,
		}, paroiParam['folder'] + "/" + coupeName + "_section.dxf", {'dxfLayOff': "ID.HA".split('.')})

		# from BA.Paroi.armaRido import calculArmaRido
		# from BA.Paroi.DispoParoi.dispoParoi import dispoParoi
		# from BA.Paroi.coupe import plotEtatListDict, enveloppeArma, plotContrainte
		# from BA.Paroi.verifArmaRido import verifArmaRido
		# from BA.Paroi.Coupe.plotEtatArm import plotEtatArm
		# from BA.Paroi.Coupe.plotXib import plotXib

		from Parser.Coupe.Rido.plotEtatListDict import plotEtatList
		from Parser.Coupe.Rido.plotContrainteDict import plotContrainteA, plotContrainteB
		from Parser.Coupe.Rido.plotXibDict import plotXib

		plotEtatList(solli, coupeName, paroiParam['folder'] + "/" + coupeName + "_M.pdf", show=False)
		plotContrainteA(solli, coupeName, paroiParam['folder'] + "/" + coupeName + "_sa.pdf",  show=False)
		plotContrainteB(solli, coupeName, paroiParam['folder'] + "/" + coupeName + "_sb.pdf",  show=False)
		plotXib(solli, coupeName, paroiParam['folder'] + "/" + coupeName + "_eb.pdf",  show=False)

	from Core.Dict.getList import txt2List
	etatsLimite = dict()
	# for etatName in ['CARA', 'FOND', 'ACC']:
	# 	if paramCoupe[etatName] != 0:
	# 		etatsLimite[etatName] = txt2List(paramCoupe[etatName])

	# paramCoupe['diaTrans'] = 8
	# paramCoupe['EaEb'] = 15.0	# Eq 6.4.1.4 NF P 94-282

	# from BA.armaSection import verif
	# from BA.Paroi.getSectionEffectif import getSectionEffectif

	# for etatName, etat in etats.items():
	# 	if etatName in paramCoupe.keys():

	from Paroi.paroiEnTRepartition import paroiEnTRepartition

	# [(0, 0), (B, 0), (B, ep), (B/2.0 + ep/2.0, ep), (B/2.0 + ep/2.0, ep+h), (B/2.0 - ep/2.0, ep+h), (B/2.0 - ep/2.0, ep), (0, ep), (0, 0)]
	def distance(start, end):
		return pow(pow(start['x'] - end['x'], 2) + pow(start['y'] - end['y'], 2), 0.5)

	def rectangle(B, h, start, vecteur):
		perpen = {'x': -vecteur['y'], 'y': vecteur['x']}
		return [
			(start['x'], start['y']),
			(start['x'] + B*vecteur['x'], start['y'] + B*vecteur['y']),
			(start['x'] + B*vecteur['x'] + h*perpen['x'], start['y'] + B*vecteur['y'] + h*perpen['y']),
			(start['x'] + h*perpen['x'], start['y'] + h*perpen['y']),
			(start['x'], start['y'])
		]

	data['panneaux'] = []
	idPieu = 0
	for edgeParam in paroiParam['edgeList']:
		idList = txt2List(edgeParam['idList'])
		for i in txt2List(edgeParam['idList']):
			# print(edgeListe[i-1])
			# print()
			for coor in paroiEnTRepartition(edgeListe[i-1], edgeParam, projetParam['benneList'][0]['LP']):
				vecteur = {
					'x': (coor['end']['x'] - coor['start']['x'])/distance(coor['start'],coor['end']),
					'y': (coor['end']['y'] - coor['start']['y'])/distance(coor['start'],coor['end']),
				}
				
				centre = {
					'x': coor['start']['x'] + B/2.0*vecteur['x'] - ep/2.0*vecteur['y'],
					'y': coor['start']['y'] + B/2.0*vecteur['y'] + ep/2.0*vecteur['x'],
				}

				startPoly2 = {
					'x': coor['start']['x'] + (B/2 - ep/2)*vecteur['x'] - ep*vecteur['y'],
					'y': coor['start']['y'] + (B/2 - ep/2)*vecteur['y'] + ep*vecteur['x'],
				}

				idPieu += 1
				data['panneaux'].append({
					**coor,
					**{
					'id': idPieu,
					'type': paroiParam['type'],
					'typePan': 'cons',
					'label': idPieu,
					'epaisseur': paramLST['param']['Eppm'],
					'length': paramLST['param']['B'],
					'B': paramLST['param']['B'],
					'h': paramLST['param']['h'],
					'panneau1': rectangle(B, ep, coor['start'], vecteur),
					'panneau2': rectangle(ep, h, startPoly2, vecteur),
					'coupe': coupeName,
					'appuis': paramLST['appuis'],
					'param': paramLST
					},
					**centre,
					**paramLST['param'],
				})

	from Core.Dict.getList import txt2List
	if 'label' in paroiParam.keys():
		for label in paroiParam['label']:
			label0 = txt2List(label[1])
			# print(label, label0)
			for i, idi in enumerate(txt2List(label[0])):
				data['panneaux'][idi-1]['label'] = label0[i]

	# edges = [edgeListe[i-1] for i in txt2List(paroiParam['edges'])]
	# Lcoupe = sum([distancePoint(edge) for edge in edges])
	# if len(data['panneaux']) > 0:
	# 	nPanneaux = len(data['panneaux'])
	# else:
	# 	nPanneaux = math.ceil(Lcoupe/paramLST['param']['espPieu']) + 1

	# Poids d'armatures
	acier = 0
	for a in dispoArma:
		acier += a['section']*7850*(a['sup'] - a['inf'])

	Ltotal = len(data['panneaux'])*(paramLST['param']['B'] + paramLST['param']['h'])
	surface = Ltotal*(paramLST['param']['plateforme'] - float(paramLST['param']['AIpm']))
	forage = Ltotal*(paramLST['param']['plateforme'] - float(paramLST['param']['AIpm']))*paramLST['param']['Eppm']
	# acier = forage*paroiParam['ratio']
	acier *= len(data['panneaux'])*1.15

	print("Ratio: ", round(10.0*acier/(Ltotal*(paramLST['param']['ASpm'] - paramLST['param']['AIpm'])*paramLST['param']['Eppm']))/10.0)

	# if Ltotal > 0.1:
	# 	print(coupeName, "Epaisseur :", paramLST['param']['Eppm'], "(m), Ratio: ", paroiParam['ratio'], " (kg/m3), Longueur: ", Ltotal, " (m), Surface: ", surface, " (m2), Volume: ", forage, " (m3), Armatures: ", acier, " (t)" )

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

	# from Parser.CSV.rapportCSV import rapportCSV
	# rapportJson = rapportCSV(paroiParam['coucheList'])
	# rapport = dict()

	# "coucheList": {
    #     "SP1": "C:/Users/mnnguyen/Documents/Gcpm/users/ngoc2012/Rouen-Rondeaux/Ind0/SP1.csv"
    # },

	# from Geotech.couche import couche
	# from Geotech.couche import getInfCouche
	# for key in rapportJson.keys():
	# 	sondage1 = []
	# 	for coucheParam in rapportJson[key]:
	# 		# print(coucheParam)
	# 		couche1 = couche(coucheParam)
	# 		sondage1.append(couche1)
	# 	getInfCouche(sondage1)
	# 	rapport[key] = sondage1
	
	rapport = dict()
	from readCsv import readCsvList
	from Geotech.couche import couche
	from Geotech.couche import getInfCouche
	lesTypeSols = ["argile-limons",   "sable-grave", "craie", "marnes-et-calcaire-marneux","roche-alteree-et-fragmentee"]
	for sondage in paroiParam['coucheList'].keys():
		rapport[sondage] = []
		for coucheParam in readCsvList(paroiParam['coucheList'][sondage], startLine=3):
			coucheParam['typeSol'] = lesTypeSols[coucheParam['typeSol']-1]
			coucheParam['ancrage'] = coucheParam['ancrage'] != 0
			# print(coucheParam)
			couche1 = couche(coucheParam)
			rapport[sondage].append(couche1)
		getInfCouche(rapport[sondage])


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
			'Hparoi(m)': paramLST['param']['ASpm'] - paramLST['param']['AIpm'],
			'Profondeur de fouille (m)': round((paramLST['param']['plateforme'] - paramLST['param']['FF'])*100.0)/100.0,
			'nPanneaux': len(data['panneaux']),
			'Lpan(m)': paramLST['param']['B'] + paramLST['param']['h'],
			'Vpan(m3)': forage/len(data['panneaux']),
			'LpanTotal(m)': Ltotal,
			'Surface(m2)': surface,
			'Volume(m3)': forage,
			'VolumeBeton(m3)': forage,
			'Ratio(kg/m3)': paroiParam['ratio'],
			'Acier(t)': round(acier/100.0)/10.0,
			# 'x': sum([pan['length']*pan['x'] for pan in data['panneaux']])/sum([pan['length'] for pan in data['panneaux']]),
			# 'y': sum([pan['length']*pan['y'] for pan in data['panneaux']])/sum([pan['length'] for pan in data['panneaux']]),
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
		'capaPieu(t/m)': round(newPieu.val['CARA']['COMP']/10.0*10.0)/10.0,
	}

	if len(tirants) > 0:
		coupeDict['TIRANTS'] = {
			'nTirants': nTirants,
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
	# print(data['panneaux'])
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

	for appui in paramLST['appuis']:
		if appui['type'] == 'dalle':
			appui['Kc'] = 2.0*appui['K']

	output['dalles'] = [appui for appui in paramLST['appuis'] if appui['type']=='dalle']
	output['tirants'] = [appui for appui in paramLST['appuis'] if appui['type']=='tirant']
	# for phase in phases:
	# 	print(phase['appuis'])
	# print(etats)

	# print(output['recap']['RENARD'])
	# print(output['phasage']['provisoire'])

	output['recapTxt'] = ""
	output['recapTxt'] += "Déplacement maximal en tête de la paroi: " + str(etats['FOND']['dTeteMax']) + "mm \\\\ \n"
	output['recapTxt'] += "Déplacement maximal au ventre de la paroi: " + str(etats['FOND']['dMax']) + "mm \\\\ \n"
	output['recapTxt'] += "Butée de sols en phase provisoire: " + str(etats['FOND']['buteeSol2']) + "\\\\ \n"
	if "CARA" in etats:
		if 'dTeteMax' in etats['CARA']:
			output['recapTxt'] += "Déplacement maximal en tête de la paroi en phase de service: " + str(etats['CARA']['dTeteMax']) + "mm \\\\ \n"
			output['recapTxt'] += "Déplacement maximal au ventre de la paroi: " + str(etats['CARA']['dMax']) + "mm  \\\\ \n"
			output['recapTxt'] += "Butée de sols en phase de service: " + str(etats['CARA']['buteeSol2']) + "\\\\ \n"

	output['recapFa'] ={}
	output['recapFa']['HA'] = list(set([a['HA'] for a in dispoArma]))
	output['recapFa']['fa'] = []

	for HA in output['recapFa']['HA']:
		output['recapFa']['fa'].append(min([a['fa']['CARA'] for a in dispoArma if a['HA'] == HA]))

	# output['recapTxt2'] = " \n"
	# output['recapTxt2'] += r"\begin{table}[h!]" + "\n"
	# output['recapTxt2'] += r"\centering" + "\n"
	# output['recapTxt2'] += r"\begin{tabular}{|c|c|c|c|} " + "\n"
	# output['recapTxt2'] += r"    \hline" + "\n"
	# output['recapTxt2'] += r"	HA & $\sigma_b$ \\" + "\n"
	# output['recapTxt2'] += r"	  & (MPa) \\" + "\n"
	# output['recapTxt2'] += r"    \hline" + "\n"
	# for HA, fa in solli['CARA']['fa']['min'].items():
	# 	output['recapTxt2'] += "	" + HA + "& $" + str(round(-fa*10.0)/10.0) + r"$\\" + "\n"
	# 	output['recapTxt2'] += r"    \hline" + "\n"
	# output['recapTxt2'] += r"    \end{tabular}" + "\n"
	# output['recapTxt2'] += r"\caption{Classification des fondations}" + "\n"
	# output['recapTxt2'] += r"\end{table}" + "\n"

	output['solli'] = solli

	return output

if __name__ == "__main__":
	param, paroiName = main()
	paroiEnT(param, paroiName)