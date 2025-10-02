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

from getEtats import getEtats

def paroiBerlinoise(param, paroiParam, paroiName, coupeName, edgeListe, phases, paramLST, chargeList):
	import os
	import math

	from tableJson import tableJson
	projetParam = tableJson(param)
	# paroiParam = param['panneautage'][paroiName]['coupes'][coupeName]
	#paroiParam = {
	#	**param['panneautage'][paroiName]['coupes'][coupeName],
	#	**paroiParam,
	#}

	from Core.Dict.getList import txt2List
	# ====================================================================================
	# +++++++++++++++++++++++++++++++ RECAPITULATIF ++++++++++++++++++++++++++++++++++++++
	coupeDict = dict()
	paramRenard = {}
	coupeTxt = ""

	import os
	from time import gmtime, strftime

	#paramCoupe = paroiParam['coupes'][coupeName]
	#paramCoupe['nom'] = coupeName

	from Pieu.pieuCirc import pieuCirc
	#pieux = paroiParam['pieux']
	pieux = param['pieux'][paroiParam['pieuxType']]
	pieux['diametre'] = paramLST['param']['diaPieu']

	# niveauVnul = min([phase['niveauVnul'] for phase in phases])
	# if 'supEff' not in pieux:
	# 	pieux['supEff'] = niveauVnul
	# else:
	# 	if pieux['supEff'] > niveauVnul:
	# 		print('Erreur: niveau supEff imposé: ', pieux['supEff'], ' est plus haut que le niveau d\'effort tranchant nul', niveauVnul)
	# if 'sup' not in pieux:
	# 	pieux['sup'] = paramLST['param']['ASpm']
	phasage = {'provisoire' : {}, 'service': {}, 'service ultime': {}, 'accidentel': {}}

	from paroiMoulee import getNiveauTranchantNul
	etats, phasage = getEtats(paroiParam, phases)
	niveauTranchantNul = getNiveauTranchantNul(paramLST['param']['ASpm'], etats, phases)

	phasage = {'provisoire' : {}, 'service': {}, 'service ultime': {}, 'accidentel': {}}
	from getPhasageText import getPhasageText
	phasageText = getPhasageText(phasage)
	
	pieux['inf'] = paramLST['param']['AIpm']
	pieux["paramCe"] = {
        "n": 100.0,
        "m": 1.0,
        "d": paramLST['param']['espPieu']
    }
	pieux["sondages"] = paroiParam['sondage'].split('-')
	print(pieux["sondages"])
	#pieux["sondages"] = list(paramCoupe['coucheList'].keys())
	newPieu = pieuCirc(pieux)

	# from Parser.CSV.rapportCSV import rapportCSV
	# rapportJson = rapportCSV(param['coucheList'])
	# rapport = dict()

	# from Geotech.couche import couche
	# from Geotech.couche import getInfCouche
	# for key in rapportJson.keys():
	# 	if key in newPieu.sondages:
	# 		sondage1 = []
	# 		for coucheParam in rapportJson[key]:
	# 			# print(coucheParam)
	# 			couche1 = couche(coucheParam)
	# 			sondage1.append(couche1)
	# 		getInfCouche(sondage1)
	# 		rapport[key] = sondage1
	
	from paroiMoulee import getRapport
	rapport = getRapport(paroiParam['coucheList'])

	newPieu.rapport = rapport
	for sondage in newPieu.sondages:
		newPieu.coucheList = rapport[sondage]
		for c in newPieu.coucheList:
			c.getParam(newPieu)
	
	newPieu.getTauxTravail(newPieu.chargeList)
	
	from Geotech.butee import butee
	
	for p in phases:
		p['buteePfSol2'] = 0.0
		niveauTerre2 = paramLST['param']['ASpm']
		i = 0
		for niv, val in p['table'].items():
			if val['sol2']['kh'] == 0:
				i += 1
		niveauTerre2 = [niv for niv, val in p['table'].items()][i]
		
		# print(p["id"], niveauTerre2, paramLST['param']['AIpm'], 4.0*paramLST['param']['diaPieu'])
		buteeAdmissible = butee(rapport, niveauTerre2, paramLST['param']['AIpm'], 4.0*paramLST['param']['diaPieu'])

		p['buteePfSol2'] = max(p['buteePfSol2'], round(p["buteeTotalSol2"]/buteeAdmissible*1.5*100.0)/100.0)
		# print(p["id"], "buteeTotalSol2", p["buteeTotalSol2"], buteeAdmissible, "niveauTerre2", niveauTerre2)

	#etats = {
	#	etat: {
	#		'phasesTxt': paramCoupe[etat],
	#		'phases': txt2List(paramCoupe[etat])
	#} for etat in ['CARA', 'FOND', 'ACC']}

	#for e, etat in etats.items():
	#	for p in ['Mmax', 'Mmin', 'Nmax', 'Nmin', 'Vmax', 'buteeSol1', 'buteeSol2', 'buteePfSol2', 'dMax', 'dTeteMax', 'p1Vmax', 'kranz']:
	#		# print(etat['phases'])
	#		if etat['phases'] == [0]:
	#			etat[p] = 0
	#		else:
	#			phases0 = [phase[p] for phase in phases if (phase['id'] in etat['phases']) & (p in phase.keys())]
	#			if len(phases0) == 0:
	#				etat[p] = 0.0
	#			else:
	#				if p in ['Mmin', 'kranz']:
	#					etat[p] = min(phases0)
	#				else:
	#					etat[p] = max(phases0)

	# * =========================================================
	# Planches
	from BA.bar import diametreBar, diametre, poidsBar
	from Paroi.Berlinoise.divers import Graux

	# print("p1Vmax FOND:", etats['FOND']['p1Vmax'], "p1Vmax CARA:", etats['CARA']['p1Vmax'], "Graux :", paramLST['param']['diaPieu']/paramLST['param']['espPieu'], Graux(paramLST['param']['diaPieu']/paramLST['param']['espPieu']))
	fctm = 0.3*pow(param['materiaux']['beton']['fck'], 2.0/3.0)
	h = pieux['planche']['epaisseur']
	Amin = 0.26*h*fctm/500.0*10000
	diaV = max(diametreBar(diametre(Amin*pieux['planche']['barV']['esp']*100.0)), 8)

	print("Planche vertical: Amin = {:.1f}, HA{:d} e={:d}cm (A={:.1f}cm²/m)".format(Amin, int(diaV), int(100.0*pieux['planche']['barV']['esp']), math.pi*diaV*diaV/400.0/pieux['planche']['barV']['esp']))

	pELU = 1.35*etats['FOND']['p1Vmax']*Graux(paramLST['param']['diaPieu']/paramLST['param']['espPieu'])
	MELU = pELU*paramLST['param']['espPieu']*paramLST['param']['espPieu']/8.0/100.0
	from BA.Section.armELU import armELU
	As0 = armELU(MELU, 1.0, h, h-0.05, param['materiaux']['beton']['fck']/1.5, 500.0/1.15, 200.0/20.0)

	As1 = (0.0, 0.0)
	if "CARA" in etats.keys():
		if etats['CARA']['p1Vmax'] > 0:
			pELS = etats['CARA']['p1Vmax']*Graux(paramLST['param']['diaPieu']/paramLST['param']['espPieu'])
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

	#DateRIO = os.path.getmtime(paroiParam['folder'] + '/' + coupeName + '.RIO')
	#DateLST = os.path.getmtime(paroiParam['folder'] + '/' + coupeName + '.LST')

	#if DateRIO > DateLST:
	#	print("Erreurs: résultats ne sont pas à jours pour la coupe: ", coupeName, " , RIO: ", strftime("%a %d %b %Y %H:%M:%S", gmtime(DateRIO)), " , LST: ", strftime("%a %d %b %Y %H:%M:%S", gmtime(DateLST)))
	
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
	idListTotal = []
	for edgeParam in [p for p in param['panneautage'][paroiName]['edgeList'] if p['coupe'] == coupeName]:
		idList = txt2List(edgeParam['idList'])
		idListTotal += idList
		for i in txt2List(edgeParam['idList']):
			# print(i, edgeListe[i-1], edgeParam)
			for coor in pieuRepartition(edgeListe[i-1], edgeParam, paramLST['param']['espPieu']):
				idPieu += 1
				dispoPieux.append({
					'id': idPieu,
					'paroi': paroiParam['type'],
					'type': 'prim',
					'diametre': paramLST['param']['diaPieu'],
					'coupe': coupeName,
					'x': coor['x'],
					'y': coor['y'],
					'Lf': paramLST['param']['plateforme'] - paramLST['param']['AIpm']
				})
	# print(txt2List(paroiParam['coupes'][coupeName]['edges']), len(edgeListe))
	#edges = [edgeListe[i-1] for i in txt2List(paroiParam['coupes'][coupeName]['edges'])]
	Lcoupe = sum([distancePoint(edge) for i, edge in enumerate(edgeListe) if (i+1) in idListTotal])

	if len(dispoPieux) > 0:
		nPieux = len(dispoPieux)
	else:
		nPieux = math.ceil(Lcoupe/paramLST['param']['espPieu']) + 1
	# nPieux = math.ceil(Lcoupe/paramLST['param']['espPieu']) + 1
	LpieuTotal = (paramLST['param']['plateforme'] - paramLST['param']['AIpm'])*nPieux
	VbetonPieuTotal = math.ceil(LpieuTotal*math.pi*paramLST['param']['diaPieu']*paramLST['param']['diaPieu']/4.0)

	espTirant = paramLST['param']['espPieu']+0.0
	if "espTirant" in paramLST['param'].keys():
		# print("paroiLutecienne/paroiLutecienne:espTirant = {:.2f}".format(paramLST['param']['espTirant']))
		espTirant = paramLST['param']['espTirant']
		nTirants = math.ceil(nPieux/(paramLST['param']['espTirant']/paramLST['param']['espPieu']))
	else:
		nTirants = nPieux

	# print(paramLST['appuis'])
	tirants = [appui for appui in paramLST['appuis'] if appui['type']=='tirant']
	LlLs = '/'.join(["{:.1f}-{:.1f}".format(tir['Lu']-tir['Ls']/2, tir['Ls']) for tir in tirants])
	ntorontPhi = '/'.join(["{:.1f}-{:d}".format(tir['angle'], tir['nToront']) for tir in tirants])
	LscellementTotal = nTirants*sum([tir['Ls'] for tir in tirants])
	LtirantTotal = nTirants*sum([tir['Lu']+tir['Ls']/2 for tir in tirants])
	niveauxTirants = '/'.join(["{:.2f}".format(tir['niveau']) for tir in tirants])
	nivSupTirants = ','.join(["{:.2f}".format(tir['niveau'] - (tir['Lu'] - tir['Ls']/2)*math.sin(math.radians(tir['angle']))) for tir in tirants])
	nivInfTirants = ','.join(["{:.2f}".format(tir['niveau'] - (tir['Lu'] + tir['Ls']/2)*math.sin(math.radians(tir['angle']))) for tir in tirants])
	precontrainteTirants = ','.join(["{:.2f}".format(tir['pre']) for tir in tirants])

	# Vérification tirants
	Atoront = 150.0	# mm
	# ftk = 1860.0	# MPa
	f01k = 1670.0	# MPa
	Felastique = Atoront*f01k/10000.0	# t

	effortTirants = ','.join(["{:.2f}".format(tir['FELU']) for tir in tirants])
	capaTirantsProv = ','.join(["{:.2f}".format(0.75*Felastique*tir['nToront']) for tir in tirants])
	capaTirantsDef = ','.join(["{:.2f}".format(0.6*Felastique*tir['nToront']) for tir in tirants])
	
	from Geotech.tirant import tirant
	# tirant(rapport, tirants[0], "IGU", 0.18)
	typeTirant = "IGU"
	if "typeTirant" in paroiParam.keys():
		typeTirant = paroiParam['typeTirant']
	capaTirantsSols = ','.join(["{:.2f}".format(tirant(rapport, tir, typeTirant, 0.18)) for tir in tirants])

	


		
	from Paroi.Berlinoise.C1C2 import C1C2
	from Paroi.Berlinoise.deversement import deversement
	from Paroi.Berlinoise.divers import getNuance



	profilNom = paramLST['param']['Profil'][2:]

	from readCsv import readCsvJson
	profils = readCsvJson('C:/Users/mnnguyen/Documents/Gcpm/codes/Profiles.csv', startLine=2, keyLine=1, colkey=1, delimiter=",")

	NELU = 0.0
	if "N_CARA" in paroiParam.keys():
		NELU = paroiParam['N_CARA']*1.35*10.0*paramLST['param']['espPieu'] + 1.35*max(etats['FOND']['Nmax'], -etats['FOND']['Nmin'])
	# print('NELU', NELU)
	MELU = 1.35*max(etats['FOND']['Mmax'], -etats['FOND']['Mmin'])*10.0*paramLST['param']['espPieu']	# kN
	sAcier = abs(MELU)/1000.0/float(profils[profilNom]['Wply'])*1000000.0 + abs(NELU)/1000.0/float(profils[profilNom]['A'])*10000.0
	dPieuMin = pow(pow(float(profils[profilNom]['b']),2) + pow(float(profils[profilNom]['h']),2), 0.5)/1000.0
	dPieuMin += 0.2

	def sign(x):
		if x < 0.0:
			return -1.0
		else:
			return 1.0

	# Déversement
	deversProfil = 0.0
	# print(phases)
	for phase in phases:
		if phase['id'] in etats['FOND']['phases']:
			niveaux = [paramLST['param']['ASpm']] + [a['niveau'] for a in phase['appuis']] + [paramLST['param']['FF']]
			for i in range(len(niveaux) - 1):
				sup = niveaux[i]
				inf = niveaux[i+1]
				
				L = sup - inf
				M = []
				for key, value in phase['table'].items():
					if (float(key) >= inf) & (float(key) <= sup):
						M.append(-float(value['M']))
				
				MELU = 1.35*max(max(M), -min(M))*10.0*paramLST['param']['espPieu']	# kN
				
				if MELU > 1.0:
					if i == 0:
						deversProfil = max(deversProfil, MELU/deversement(MELU, profils[profilNom], {
							'fy': pieux['profil'],	# MPa
							'classe': 1,
							'courbe': 'a',
							'L': L,
							'C1': 1.77,
							'C2': 0.0
						})/1000.0)
					else:
						Msup = M[0]
						Minf = M[-1]
						M0 = []
						for key, value in phase['table'].items():
							if (float(key) >= inf) & (float(key) <= sup):
								M0.append(-float(value['M']) - ((Msup - Minf)*(float(key) - inf)/L + Minf))
						
						M0abs = [abs(j) for j in M0]
						M0max = M[M0abs.index(max(M0abs))]

						if abs(Msup) > abs(Minf):
							Mmax = Msup
							Mmin = Minf
						else:
							Mmax = Minf
							Mmin = Msup
					
						if Mmax == 0:
							mu = 1.0
							psi = 0.0
						else:
							mu = M0max/Mmax
							psi = Mmin/Mmax
						C1, C2 = C1C2(psi, mu)
						deversProfil = max(deversProfil, MELU/deversement(MELU, profils[profilNom], {
							'fy': pieux['profil'],	# MPa
							'classe': 1,
							'courbe': 'a',
							'L': L,
							'C1': C1,
							'C2': C2
						})/1000.0)
						#print({"phase": phase['id'], "psi": psi, "mu": mu, "C1": C1, "C2": C2, "Mmax": Mmax, "M0max": M0max})

	lierneProfils = []
	sAcierLiernes = []
	deversLiernes = []
	poidsLiernes = 0.0
	LtotalLiernes = 0.0
	for i, t in enumerate(tirants):
		lierneNappe = 'Lierne'+ str(i+1)
		lierneProfils.append(paramLST['param'][lierneNappe][2:])
		MELU = 1.35*abs(t['FELU'])*10.0*paramLST['param']['espPieu']/4.0/2.0	# kN
		sAcierLiernes.append(abs(MELU)/1000.0/float(profils[lierneProfils[-1]]['Wply'])*1000000.0)
		poidsLiernes += nTirants*paramLST['param']['espPieu']*2.0*profils[lierneProfils[-1]]['G']/1000.0
		LtotalLiernes += nTirants*paramLST['param']['espPieu']*2.0
		MbRd = deversement(MELU, profils[lierneProfils[-1]], {
			'fy': paroiParam['lierne'],	# MPa
			'classe': 1,
			'courbe': 'a',
			'L': paramLST['param']['espPieu'],
			'C1': 1.35,
			'C2': 0.59
		})
		deversLiernes.append(MELU/MbRd/1000.0)

	Sdalle = math.ceil(Lcoupe*(paramLST['param']['ASpm']-paramLST['param']['FF']))
	Vdalle = math.ceil(Lcoupe*pieux['planche']['epaisseur']*(paramLST['param']['ASpm']-paramLST['param']['FF']))

	surcharge = [charge['F'] for charge in paramLST['charges'] if charge['type']=='Caquot']
	
	coupeDict =  {
		'GENERAL': {
			# 'nom': coupeName,
			'Lcoupe(m)': round(Lcoupe*10.0)/10.0,
			'surcharge(t/m2)': surcharge[0],
			'epaisseur': paramLST['param']['Eppm'],
			'plateforme': paramLST['param']['plateforme'],
			'TN': paramLST['param']['TN'],
			'ASpm': paramLST['param']['ASpm'],
			'AIpm': round(paramLST['param']['AIpm']*1000.0)/1000.0,
			'FF': round(paramLST['param']['FF']*1000.0)/1000.0,
			'diaPieu': paramLST['param']['diaPieu'],
			# 'dPieuMin': math.ceil(dPieuMin*1000.0)/1000.0,
			'enrobage(cm)': round(paramLST['param']['diaPieu']*1000.0/2.0 - pow(pow(float(profils[profilNom]['b']),2) + pow(float(profils[profilNom]['h']),2), 0.5)/2.0)/10.0,
			'espPieu': paramLST['param']['espPieu'],
		},
		'PIEUX': {
			'nPieux': nPieux,
			'Ltotal(m)': math.ceil(LpieuTotal),
			'VbetonTotal(m3)': VbetonPieuTotal,
		},
		'CAPACITE PORTANTE': {
			'typeFondation': pieux['typeFondation'],
			'Ce': round(newPieu.Ce*100.0)/100.0,
			'sup': newPieu.sup,
			'supEff': newPieu.supEff,
			'capaPieu(t/m)': round(10.0*newPieu.val['CARA']['COMP']/10.0/paramLST['param']['espPieu'])/10.0,
		},
		'VERIFICATION DU PROFIL': {
			'profil': profilNom,
			'sAcier(MPa)': math.ceil(sAcier*10.0)/10.0,
			'deversProfil': round(deversProfil*100.0)/100.0,
			# 'Ldevers': round(Ldevers*100.0)/100.0,
			# 'nuance': 'S' + str(getNuance(sAcier*deversProfil)),
			'nuance': 'S'+ str(pieux['profil']),
			'poidsTotal(t)': math.ceil(nPieux*float(profils[profilNom]['G'])*(paramLST['param']['plateforme']-paramLST['param']['AIpm']))/1000.0,
		},
		
	}
	#if paroiParam['planche']:
	if True:
		coupeDict['PLANCHES en BA'] = {
			'armaV': dalleV,
			'armaH': dalleH,
			'ratio(kg/m3)': math.ceil(ratioDalle),
			'Sdalle(m2)': Sdalle,
			'Vdalle(m3)': Vdalle,
			'AcierDalle(t)': math.ceil(Vdalle*math.ceil(ratioDalle)/100.0)/10.0,
		}
	if len(tirants) > 0:
		coupeDict['TIRANTS'] = {
			'nTirants': nTirants,
			'typeTirant': typeTirant,
			'espTirant(m)': round(espTirant*1000.0)/1000.0,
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

		coupeDict['VERIFICATION LIERNE'] = {
			'lierneProfils': ','.join(['2x' + l for l in lierneProfils]),
			'sAcier': ','.join(["{:.2f}".format(l) for l in sAcierLiernes]),
			'derversement': ','.join(["{:.2f}".format(l) for l in deversLiernes]),
			# 'nuance': 'S' + str(getNuance(max(sAcierLiernes)*max(deversLiernes))),
			'nuance': 'S' + str(paroiParam['lierne']),
			'Ltotal': round(LtotalLiernes*100.0)/100.0,
			'poidsTotal(t)': round(poidsLiernes*100.0)/100.0
		}

	output = {
		**paramLST,
		**paramRenard,
		**etats
	}

	output['errors'] = []
	output['type'] = "BER"
	output['nPhases'] = len(phases)
	output['recap'] = coupeDict

	# print("dispoPieux", dispoPieux)
	output['dispoPieux'] = dispoPieux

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
	output['butons'] = [appui for appui in paramLST['appuis'] if appui['type']=='buton']
	# print(output['butons'])
	output['tirants'] = tirants
	
	output['recapTxt'] = ""
	output['recapTxt'] += "Déplacement maximal en tête de la paroi: " + str(etats['FOND']['dTeteMax']) + "mm \\\\ \n"
	output['recapTxt'] += "Déplacement maximal au ventre de la paroi: " + str(etats['FOND']['dMax']) + "mm \\\\ \n"
	output['recapTxt'] += "Butée de sols en phase provisoire: " + str(etats['FOND']['buteeSol2']) + "\\\\ \n"
	if "CARA" in etats:
		if 'dTeteMax' in etats['CARA']:
			output['recapTxt'] += "Déplacement maximal en tête de la paroi en phase de service: " + str(etats['CARA']['dTeteMax']) + "mm \\\\ \n"
			output['recapTxt'] += "Déplacement maximal au ventre de la paroi: " + str(etats['CARA']['dMax']) + "mm  \\\\ \n"
			output['recapTxt'] += "Butée de sols en phase de service: " + str(etats['CARA']['buteeSol2']) + "\\\\ \n"


	return output

if __name__ == "__main__":
	param, paroiName = main()
	paroiBerlinoise(param, paroiName)
