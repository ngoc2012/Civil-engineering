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

def paroiLutecienne(param, paroiName, coupeName, edgeListe):
	import os
	import math

	from tableJson import tableJson
	projetParam = tableJson(param)
	paroiParam = param['panneautage'][paroiName]['coupes'][coupeName]

	from Core.Dict.getList import txt2List
	# ====================================================================================
	# +++++++++++++++++++++++++++++++ RECAPITULATIF ++++++++++++++++++++++++++++++++++++++
	# coupeList = list(set([value for key, value in param['panneautage'][paroiName]['coupePan'].items()]))
	print("Récapitulatif par coupes: ")
	# for coupeName, coupe in projetParam['coupes'].items():

	# print(projetParam['coupes'])
	coupeDict = dict()
	paramRenard = {}
	coupeTxt = ""
	# output = {'coupes': {}}
	import os
	from time import gmtime, strftime

	# paramCoupe = paroiParam
	# paramCoupe['nom'] = coupeName

	# from Parser.Coupe.Rido.donneesRidoJson import donneesRidoJson
	# output[coupeName] = donneesRidoJson(paramCoupe)
	from RIDOLSTdonnees import RIDOLSTdonnees
	from RIDOLSTtables import RIDOLSTtables

	paramLST = RIDOLSTdonnees(paroiParam['folder'] + '/' + coupeName + '.LST')
	phases = RIDOLSTtables(paroiParam['folder'] + '/' + coupeName + '.LST', paramLST)

	# etats = {
	# 	etat: {
	# 		'phasesTxt': paramCoupe[etat],
	# 		'phases': txt2List(paramCoupe[etat])
	# } for etat in ['CARA', 'FOND', 'ACC']}

	# for e, etat in etats.items():
	# 	for p in ['Mmax', 'Mmin', 'Vmax', 'Vmin', 'buteeSol1', 'buteeSol2', 'dMax', 'dTeteMax', 'p1Vmax', 'kranz']:
	# 		# print(etat['phases'])
	# 		if etat['phases'] == [0]:
	# 			etat[p] = 0
	# 		else:
	# 			if p in ['Mmin', 'Vmin', 'kranz']:
	# 				etat[p] = min([phase[p] for phase in phases if (phase['id'] in etat['phases']) & (p in phase.keys())])
	# 			else:
	# 				etat[p] = max([phase[p] for phase in phases if (phase['id'] in etat['phases']) & (p in phase.keys())])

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

	
	# print(param)
	from Pieu.pieuCirc import pieuCirc
	pieux = paroiParam['pieux']
	pieux['diametre'] = paramLST['param']['diaPieu']
	
	niveauVnul = min([phase['niveauVnul'] for phase in phases])
	if 'supEff' not in pieux:
		pieux['supEff'] = niveauVnul
	else:
		if pieux['supEff'] > niveauVnul:
			print('Erreur: niveau supEff imposé: ', pieux['supEff'], ' est plus haut que le niveau d\'effort tranchant nul', niveauVnul)
	if 'sup' not in pieux:
		pieux['sup'] = paramLST['param']['ASpm']

	pieux['inf'] = paramLST['param']['AIpm']
	pieux["paramCe"] = {
        "n": 100.0,
        "m": 1.0,
        "d": paramLST['param']['espPieu']
    }
	# print(pieux["paramCe"])
	newPieu = pieuCirc(pieux)
	
	from BA.Materiaux.materiaux import BAmat
	newPieu.sectionP.materiaux = BAmat(param['materiaux'])
	newPieu.sectionP.materiaux = BAmat(param['materiaux'])

	# print(param['materiaux'])

	newPieu.sectionP.getBarsMini(pieux)	
	newPieu.sectionPmini.getBarsMini(pieux)	

	from BA.Section.Cercle.cercleRepArma import cercleRepArma
	(newPieu.sectionP.dispo.barList, newPieu.sectionP.dispo.barTList) = cercleRepArma(newPieu.sectionP)		
	(newPieu.sectionPmini.dispo.barList, newPieu.sectionPmini.dispo.barTList) = cercleRepArma(newPieu.sectionP)	
	
	# * ===============================================================
	# TODO: Mailler la section
	newPieu.sectionP.maille = newPieu.maillage
	newPieu.sectionP.mailler()
	newPieu.sectionPmini.maille = newPieu.maillage
	newPieu.sectionPmini.mailler()

	# * ===============================================================
	# TODO: Contrainte du béton
	newPieu.fck = param['materiaux']['beton']['fck']

	if "fck_eff" in pieux:
		newPieu.fck_eff = pieux['fck_eff']
		newPieu.sectionP.materiaux.beton.fck = pieux['fck_eff']
		yc = importJson("BA/Materiaux/yc.json")
		for key in yc:
			newPieu.sectionP.materiaux.beton.fcd[key] = pieux['fck_eff']/yc[key]
	else:
		newPieu.getFckEff()
		# print(newPieu.fck, newPieu.fck_eff, newPieu.fcd_eff)
		from BA.Materiaux.beton import setClasseResistance
		newPieu.sectionP.materiaux.beton.fck = newPieu.fck_eff
		newPieu.sectionP.materiaux.beton.fcd = newPieu.fcd_eff
		newPieu.sectionP.materiaux.beton.classeResistance = setClasseResistance(newPieu.fck)
	
	from BA.Section.sectionProp import  inertieBeton, sectionBeton
	Ix, Iy = inertieBeton(newPieu.sectionP.dispo)
	print("§1.0 Diamètre = %.2f m (inf=%.2f, S=%.3f m², Ix = Iy=%.5f m4 (réel=%.5f )(pieu: %.5f))" \
		% (newPieu.sectionP.diametre, newPieu.inf, sectionBeton(newPieu.sectionP.dispo), Ix, \
			math.pi*pow(newPieu.sectionP.diametre/2.0,4)/4.0 , newPieu.inertie))
	print("     Armatures longitudinales minimales (%dHA%d) en tête de pieu" \
		% (len(newPieu.sectionP.dispo.barList), newPieu.sectionP.dispo.barList[0].diametre))
	print("     Armatures longitudinales minimales (%dHA%d) en tête de pieu" \
		% (len(newPieu.sectionPmini.dispo.barList), newPieu.sectionPmini.dispo.barList[0].diametre))
	
	from Charges.charge import charge
	chargeList = [
		charge({
		'etat': "FOND",
		'approche': "COMP",
		'Mx' : 1.35*max(etats['FOND']['Mmax'], -etats['FOND']['Mmin'])*10.0*paramLST['param']['espPieu'],
		}),
		charge({
		'etat': "CARA",
		'approche': "COMP",
		'Mx' : max(etats['FOND']['Mmax'], -etats['FOND']['Mmin'])*10.0*paramLST['param']['espPieu'],
		})
	]

	# print(paramCoupe.keys())
	if "N_CARA" in paroiParam.keys():
		# print("N_CARA")
		for c in chargeList:
			if c.etat == "CARA":
				c.N = paroiParam['N_CARA']*10.0*paramLST['param']['espPieu']
			if c.etat == "FOND":
				c.N = paroiParam['N_CARA']*1.35*10.0*paramLST['param']['espPieu']

	from BA.Pieu.verifArmaPieu import verifArmaPieu
	from BA.bar import diametreBar, diametre, poidsBar
	# * =========================================================
	# TODO: Get armatures minimales
	print(" £0.0 Armatures longitudinales (%dHA%d) en tête de pieu" % (len(newPieu.sectionP.dispo.barList), newPieu.sectionP.dispo.barList[0].diametre))
	# while (not verifArmaPieu(newPieu.sectionP, chargeList)) & (newPieu.sectionP.barLong.diametre < newPieu.diaBarsMax['diaBars'][newPieu.diaBarsMax['diaPieu'].index(newPieu.diametre)]):
	AVP = verifArmaPieu(newPieu.sectionP, chargeList)
	while (not AVP) & (newPieu.sectionP.barLong.diametre < newPieu.diaBarsMax['diaBars'][newPieu.diaBarsMax['diaPieu'].index(newPieu.diametre)]):

		newPieu.sectionP.barLong.diametre = diametreBar(newPieu.sectionP.barLong.diametre + 1)
		print(AVP, newPieu.sectionP.barLong.diametre)
		(newPieu.sectionP.dispo.barList, newPieu.sectionP.dispo.barTList) = cercleRepArma(newPieu.sectionP)
		# print("§1.1 Armatures longitudinales minimales (%dHA%d) en tête de pieu" % (len(newPieu.sectionP.dispo.barList), newPieu.sectionP.dispo.barList[0].diametre))
		AVP = verifArmaPieu(newPieu.sectionP, chargeList)
		if not AVP:
			print("§1.1 La section n'est pas vérifiée avec (%dHA%d) en tête de pieu" \
				% (len(newPieu.sectionP.dispo.barList), newPieu.sectionP.dispo.barList[0].diametre))
	
	if not AVP:
		print("     La section n'est pas vérifiée avec le diamètre %.2f du pieu" % (newPieu.diametre))
		armatures = 'Invalide'
	else:
		armatures = '{:d}HA{:d}'.format(int(len(newPieu.sectionP.dispo.barList)), int(newPieu.sectionP.dispo.barList[0].diametre))
		print("     Le diamètre %.2f est retenu pour le pieu avec les armatures %dHA%d" \
			% (newPieu.diametre, len(newPieu.sectionP.dispo.barList), newPieu.sectionP.dispo.barList[0].diametre))
	
	# from Parser.CSV.rapportCSV import rapportCSV
	# rapportJson = rapportCSV(paroiParam['coucheList'])
	# rapport = dict()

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
	
	# newPieu.getTauxTravail(newPieu.chargeList)
	newPieu.getPortance()

	# * =========================================================
	# Armatures d'efforts tranchants
	VELU = 1.35*max(etats['FOND']['Vmax'], -etats['FOND']['Vmin'])*10.0*paramLST['param']['espPieu']
	# print("VELU=", VELU)
	tau = VELU*4.0/(3.0/4.0*math.pi*newPieu.diametre*newPieu.diametre)/1000.0
	z = 0.8*newPieu.diametre
	phi = 45
	a = pieux['barTrans']['esp']
	brins = 2.0
	As = VELU/z*math.tan(math.radians(phi))/1000/500.0*a*10000/brins
	diaCercle = max(diametreBar(diametre(As*100.0)), 8)
	# print("V =", etats['FOND']['Vmax']*10.0*paramLST['param']['espPieu'], "tau =", tau, "As =", As, 'dia =', diametreBar(diametre(As*100.0)))
	cercles = 'HA{:d} e={:d}cm'.format(int(diaCercle), int(100.0*a))
	Lcercle = math.pi*(newPieu.diametre - 0.075*2) + 0.1

	# * =========================================================
	# Ratio
	ratioPieu = len(newPieu.sectionP.dispo.barList)*poidsBar(newPieu.sectionP.dispo.barList[0].diametre)*pieux['barLong']['ratio']
	ratioPieu += Lcercle*poidsBar(diaCercle)/a*pieux['barTrans']['ratio']
	ratioPieu *= 1.05
	ratioPieu /= math.pi*newPieu.diametre*newPieu.diametre/4.0

	# * =========================================================
	# Planches
	dalleV = ""
	dalleH = ""
	ratioDalle = 0.0

	if paramLST['param']['espPieu'] > paramLST['param']['diaPieu']:
		# Effet d'ombre:
		def Graux(BL):
			n =   [0.24, 0.46, 0.68, 0.84, 0.92, 1.0, 1.0]
			BL0 = [0.0,  0.1,  0.2,  0.3,  0.4,  0.5, 1.0]
			from Core.Table.table import rowInter
			return rowInter(BL, BL0, n)

		# print("p1Vmax FOND:", etats['FOND']['p1Vmax'], "p1Vmax CARA:", etats['CARA']['p1Vmax'], "Graux :", newPieu.diametre/paramLST['param']['espPieu'], Graux(newPieu.diametre/paramLST['param']['espPieu']))
		fctm = 0.3*pow(param['materiaux']['beton']['fck'], 2.0/3.0)
		h = pieux['planche']['epaisseur']
		Amin = 0.26*h*fctm/500.0*10000
		diaV = max(diametreBar(diametre(Amin*pieux['planche']['barV']['esp']*100.0)), 8)

		print("Planche vertical: Amin = {:.1f}, HA{:d} e={:d}cm (A={:.1f}cm²/m)".format(Amin, int(diaV), int(100.0*pieux['planche']['barV']['esp']), math.pi*diaV*diaV/400.0/pieux['planche']['barV']['esp']))

		pELU = 1.35*etats['FOND']['p1Vmax']*Graux(newPieu.diametre/paramLST['param']['espPieu'])
		MELU = pELU*paramLST['param']['espPieu']*paramLST['param']['espPieu']/8.0/100.0
		from BA.Section.armELU import armELU
		As0 = armELU(MELU, 1.0, h, h-0.05, param['materiaux']['beton']['fck']/1.5, 500.0/1.15, 200.0/20.0)

		pELS = etats['CARA']['p1Vmax']*Graux(newPieu.diametre/paramLST['param']['espPieu'])
		MELS = pELS*paramLST['param']['espPieu']*paramLST['param']['espPieu']/8.0/100.0
		from BA.Section.armELS import armELS
		As1 = armELS(MELS, 1.0, h, h-0.05, 0.6*param['materiaux']['beton']['fck'], 300.0, 200.0/10.0)
		
		As = max(As0[0], As1[0], Amin*1.43) # 1.43*0.7 = 1.0
		diaH = max(diametreBar(diametre(As*pieux['planche']['barH']['esp']*100.0)), 8)

		print("Planche horizontal: As = {:.1f}, HA{:d} e={:d}cm (A={:.1f}cm²/m)".format(As, int(diaH), int(100.0*pieux['planche']['barH']['esp']), math.pi*diaH*diaH/400.0/pieux['planche']['barH']['esp']))

		dalleV = "HA{:d} e={:d}cm".format(int(diaV), int(100.0*pieux['planche']['barV']['esp']))
		dalleH = "HA{:d} e={:d}cm".format(int(diaH), int(100.0*pieux['planche']['barH']['esp']))

		ratioDalle = 3.0*poidsBar(diaV)/pieux['planche']['barV']['esp']*pieux['planche']['barV']['ratio']
		ratioDalle += poidsBar(diaH)/pieux['planche']['barH']['esp']*pieux['planche']['barH']['ratio']
		ratioDalle *= 1.05
		ratioDalle /= pieux['planche']['epaisseur']

	DateRIO = os.path.getmtime(paroiParam['folder'] + '/' + coupeName + '.RIO')
	DateLST = os.path.getmtime(paroiParam['folder'] + '/' + coupeName + '.LST')

	if DateRIO > DateLST:
		print("Erreurs: résultats ne sont pas à jours pour la coupe: ", coupeName, " , RIO: ", strftime("%a %d %b %Y %H:%M:%S", gmtime(DateRIO)), " , LST: ", strftime("%a %d %b %Y %H:%M:%S", gmtime(DateLST)))
	
	"""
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

	# phi1 = davidenkoff(T2b)
	# paramRenard['tauxRenard'] = paramRenard['taux1']
	# print("tauxRenard: ", paramRenard['tauxRenard'])
	"""
	def distancePoint(pointList):
		return pow(pow((pointList[0]['x'] - pointList[1]['x']),2)+pow((pointList[0]['y'] - pointList[1]['y']),2), 0.5)
	
	from Pieu.pieuRepartition import pieuRepartition

	dispoPieux = []
	idPieu = 0
	for edgeParam in paroiParam['edgeList']:
		idList = txt2List(edgeParam['idList'])
		for i in txt2List(edgeParam['idList']):
			for coor in pieuRepartition(edgeListe[i-1], edgeParam, paramLST['param']['espPieu']):
				idPieu += 1
				dispoPieux.append({
					'id': idPieu,
					'diametre': paramLST['param']['diaPieu'],
					'Lf': round((paramLST['param']['plateforme'] - paramLST['param']['AIpm'])*1000.0)/1000.0,
					'coupe': coupeName.replace('COUPE',''),
					'x': coor['x'],
					'y': coor['y']
				})

	# edges = [edgeListe[i-1] for i in txt2List(paroiParam['coupes'][coupeName]['edges'])]
	Lcoupe = sum([distancePoint(edge) for edge in edgeListe])
	if len(dispoPieux) > 0:
		nPieux = len(dispoPieux)
	else:
		nPieux = math.ceil(Lcoupe/paramLST['param']['espPieu']) + 1
		
	

	# espTirant = paramLST['param']['espPieu']+0.0
	# if "espTirant" in paramLST['param'].keys():
	# 	# print("paroiLutecienne/paroiLutecienne:espTirant = {:.2f}".format(paramLST['param']['espTirant']))
	# 	# nTirants = math.ceil(Lcoupe/paramLST['param']['espTirant'])
	# 	espTirant = paramLST['param']['espTirant']
	# else:
	# 	nTirants = nPieux + 0

	nTirants = math.ceil(nPieux/2.0)

	tirants = [appui for appui in paramLST['appuis'] if appui['type']=='tirant']

	for tir in tirants:
		tir['nTirants'] = nTirants

	LlLs = '/'.join(["{:.1f}-{:.1f}".format(tir['Lu']-tir['Ls']/2, tir['Ls']) for tir in tirants])
	ntorontPhi = '/'.join(["{:.1f}-{:d}".format(tir['angle'], tir['nToront']) for tir in tirants])
	LscellementTotal = nTirants*sum([tir['Ls'] for tir in tirants])
	LtirantTotal = nTirants*sum([tir['Lu']+tir['Ls']/2 for tir in tirants])
	niveauxTirants = ','.join(["{:.2f}".format(tir['niveau']) for tir in tirants])
	nivSupTirants = ','.join(["{:.2f}".format(tir['niveau'] - (tir['Lu'] - tir['Ls']/2)*math.sin(math.radians(tir['angle']))) for tir in tirants])
	nivInfTirants = ','.join(["{:.2f}".format(tir['niveau'] - (tir['Lu'] + tir['Ls']/2)*math.sin(math.radians(tir['angle']))) for tir in tirants])
	precontrainteTirants = ','.join(["{:.2f}".format(tir['pre']) for tir in tirants])
	
	# Vérification tirants
	Atoront = 150.0	# mm2
	# ftk = 1860.0	# MPa
	f01k = 1670.0	# MPa
	Felastique = Atoront*f01k/10000.0	# t

	effortTirants = '/'.join(["{:.2f}".format(tir['FELU']) for tir in tirants])
	capaTirantsProv = '/'.join(["{:.2f}".format(0.75*Felastique*tir['nToront']) for tir in tirants])
	capaTirantsDef = '/'.join(["{:.2f}".format(0.6*Felastique*tir['nToront']) for tir in tirants])
	
	for tir in tirants:
		tir['capaProvService'] = 0.75*Felastique*tir['nToront']
		tir['capaProvDefinitif'] = 0.6*Felastique*tir['nToront']
	
	from Geotech.tirant import tirant
	# tirant(rapport, tirants[0], "IGU", 0.18)
	typeTirant = "IGU"
	if "typeTirant" in paroiParam.keys():
		typeTirant = paroiParam['typeTirant']


	# capaTirantsSols = ','.join(["{:.2f}".format(tirant(rapport, tir, typeTirant, 0.18)) for tir in tirants])

	for tir in tirants:
		tir['qsTotal'], tir['rapport'] = tirant(rapport, tir, typeTirant, 0.18)

	capaTirantsSols = '/'.join(["{:.2f}".format(tir['qsTotal']) for tir in tirants])


	Vdalle = 0.0
	if paramLST['param']['espPieu'] > paramLST['param']['diaPieu']:
		Vdalle = math.ceil(Lcoupe*pieux['planche']['epaisseur']*(paramLST['param']['ASpm']-paramLST['param']['FF']))

	surcharge = [charge['F'] for charge in paramLST['charges'] if charge['type']=='Caquot']

	# getTirantLine(self, pos, Ll, Ls):
	# 	# Pos des tirants: 1/2 | 1/4, 3/4 | 1/6, 3/6, 5/6
	# 	import math
	# 	# print(pos, Ll, Ls)
	# 	startX = self.start.x + pos*(self.end.x -self.start.x) + self.epaisseur/2.0*math.sin(math.radians(self.rotZ))
	# 	startY = self.start.y + pos*(self.end.y -self.start.y) - self.epaisseur/2.0*math.cos(math.radians(self.rotZ))
	# 	sin = math.sin(math.radians(self.rotZ))
	# 	cos = math.cos(math.radians(self.rotZ))
	# 	startXS = startX + Ll*sin
	# 	startYS = startY - Ll*cos
	# 	Llibre = [(startX, startY), (startXS, startYS)]
	# 	unitePan = {'x': (self.end.x - self.start.x)/self.length, 'y': (self.end.y - self.start.y)/self.length}
	# 	RS = 0.1
	# 	Lscellement = [
	# 		(startXS + RS*unitePan['x'], startYS + RS*unitePan['y']), 
	# 		(startXS + RS*unitePan['x'] + Ls*sin, startYS + RS*unitePan['y'] - Ls*cos),
	# 		(startXS - RS*unitePan['x'] + Ls*sin, startYS - RS*unitePan['y'] - Ls*cos),
	# 		(startXS - RS*unitePan['x'], startYS - RS*unitePan['y']),
	# 		(startXS + RS*unitePan['x'], startYS + RS*unitePan['y'])
	# 		]
	# 	return {
	# 		'Llibre': Llibre,
	# 		'Lscellement': Lscellement
	# 	}

	LpieuTotal = (pieux['plateforme'] - paramLST['param']['AIpm'])*nPieux
	Vforage = math.ceil(LpieuTotal*math.pi*newPieu.diametre*newPieu.diametre/4.0)
	VbetonPieuTotal = math.ceil((paramLST['param']['ASpm'] - paramLST['param']['AIpm'])*nPieux*math.pi*newPieu.diametre*newPieu.diametre/4.0)

	coupeDict =  {
		'GENERAL': {
			'nom': coupeName,
			'LpanneauxTotal(m)': round(Lcoupe),
			'surcharge(t/m2)': surcharge[0],
			'epaisseur': paramLST['param']['Eppm'],
			'plateforme': pieux['plateforme'],
			'TN': paramLST['param']['TN'],
			'ASpm': paramLST['param']['ASpm'],
			'AIpm': paramLST['param']['AIpm'],
			'FF': paramLST['param']['FF'],
			'typeFondation': pieux['typeFondation'],
			'diaPieu': paramLST['param']['diaPieu'],
			'espPieu': paramLST['param']['espPieu'],
		},
		'PIEUX': {
			'nPieux': nPieux,
			'Ltotal(m)': math.ceil(LpieuTotal),
			'VbetonTotal(m3)': VbetonPieuTotal,
			'VforageTotal(m3)': Vforage,
			'arma': armatures,
			'cercles': cercles,
			'ratioPieu(kg/m3)': math.ceil(ratioPieu),
			'Acier(t)': math.ceil(VbetonPieuTotal*math.ceil(ratioPieu)/100.0)/10.0,
		},
		'CAPACITE PORTANTE': {
			'typeFondation': pieux['typeFondation'],
			'Ce': round(newPieu.Ce*1000.0)/1000.0,
			'sup': newPieu.sup,
			'supEff': newPieu.supEff,
			'capaPieu(t/m)': round(10.0*newPieu.val['CARA']['COMP']/10.0/paramLST['param']['espPieu'])/10.0,
		}
	}
	if paroiParam['planche']:
		coupeDict['PLANCHES en BA'] = {
			'dalleV': dalleV,
			'dalleH': dalleH,
			'ratio(kg/m3)': math.ceil(ratioDalle),
			'VbetonTotal(m3)': Vdalle,
			'Acier(t)': math.ceil(Vdalle*math.ceil(ratioDalle)/100.0)/10.0,
		}
	if len(tirants) > 0:
		coupeDict['TIRANTS'] = {
			'nTirants': nTirants,
			'typeTirant': typeTirant,
			# 'espTirant(m)': round(espTirant*1000.0)/1000.0,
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

	output = {
		**paramLST,
		**paramRenard,
		**etats
	}

	output['type'] = "LUT"
	output['nPhases'] = len(phases)
	output['recap'] = coupeDict

	output['etats'] = etats
	output['phases'] = phases
	output['model'] = paramLST

	output['dispoPieux'] = dispoPieux

	output['phasageText'] = phasageText

	# output['tirants'] = [appui for appui in paramLST['appuis'] if appui['type']=='tirant']
	output['tirants'] = tirants
	return output

if __name__ == "__main__":
	param, paroiName = main()
	paroiLutecienne(param, paroiName)