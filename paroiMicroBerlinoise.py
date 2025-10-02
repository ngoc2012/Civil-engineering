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

def paroiMicroBerlinoise(param, paroiName, coupeName, edgeListe):
	import os
	import math

	from tableJson import tableJson
	projetParam = tableJson(param)
	paroiParam = param['panneautage'][paroiName]

	from Core.Dict.getList import txt2List
	# ====================================================================================
	# +++++++++++++++++++++++++++++++ RECAPITULATIF ++++++++++++++++++++++++++++++++++++++
	coupeDict = dict()
	paramRenard = {}
	coupeTxt = ""

	import os
	from time import gmtime, strftime

	paramCoupe = paroiParam['coupes'][coupeName]
	paramCoupe['nom'] = coupeName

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
		for p in ['Mmax', 'Mmin', 'Nmax', 'Nmin', 'Vmax', 'buteeSol1', 'buteeSol2', 'dMax', 'dTeteMax', 'p1Vmax', 'kranz']:
			# print(etat['phases'])
			if etat['phases'] == [0]:
				etat[p] = 0
			else:
				phases0 = [phase[p] for phase in phases if (phase['id'] in etat['phases']) & (p in phase.keys())]
				if len(phases0) == 0:
					etat[p] = 0.0
				else:
					if p in ['Mmin', 'kranz']:
						etat[p] = min(phases0)
					else:
						etat[p] = max(phases0)

	# print(param)
	from Pieu.pieuCirc import pieuCirc
	pieux = paroiParam['coupes'][coupeName]['pieux']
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
	newPieu = pieuCirc(pieux)

	
	from Parser.CSV.rapportCSV import rapportCSV
	rapportJson = rapportCSV(param['coucheList'])
	rapport = dict()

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
	
	newPieu.getTauxTravail(newPieu.chargeList)

	# * =========================================================
	# Profil
	hProfil = paramLST['param']['hProfil']
	twProfil = paramLST['param']['twProfil']
	
	inertieProfil = math.pi*(pow(hProfil,4) - pow(hProfil - 2*twProfil,4))/64 # mm4
	Wely = inertieProfil/hProfil*2.0/1000.0	# cm3
	surfaceProfil = math.pi*(pow(hProfil,2) - pow(hProfil - 2*twProfil,2))/4/100.0 # cm2

	NELU = 0.0
	if "N_CARA" in paramCoupe.keys():
		NELU = paramCoupe['N_CARA']*1.35*10.0*paramLST['param']['espPieu'] + 1.35*max(etats['FOND']['Nmax'], -etats['FOND']['Nmin'])

	MELU = 1.35*max(etats['FOND']['Mmax'], -etats['FOND']['Mmin'])*10.0*paramLST['param']['espPieu']

	sAcier = abs(MELU)/1000.0/float(Wely)*1000000.0 + abs(NELU)/1000.0/float(surfaceProfil)*10000.0

	def getNuance(sAcier):
		nuanceAcier = [235, 275, 355]
		if sAcier > max(nuanceAcier):
			return 'S' + str(nuanceAcier[-1])
		i = 0
		while sAcier > nuanceAcier[i]:
			i += 1
		return 'S' + str(nuanceAcier[i])

	DateRIO = os.path.getmtime(paramCoupe['folder'] + '/' + coupeName + '.RIO')
	DateLST = os.path.getmtime(paramCoupe['folder'] + '/' + coupeName + '.LST')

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
	for edgeParam in paramCoupe['edgeList']:
		idList = txt2List(edgeParam['idList'])
		for i in txt2List(edgeParam['idList']):
			for coor in pieuRepartition(edgeListe[i-1], edgeParam, paramLST['param']['espPieu']):
				idPieu += 1
				dispoPieux.append({
					'id': idPieu,
					'diametre': paramLST['param']['diaPieu'],
					'coupe': coupeName,
					'x': coor['x'],
					'y': coor['y']
				})
	
	# print(txt2List(paroiParam['coupes'][coupeName]['edges']), len(edgeListe))
	edges = [edgeListe[i-1] for i in txt2List(paroiParam['coupes'][coupeName]['edges'])]
	Lcoupe = sum([distancePoint(edge) for edge in edges])
	if len(dispoPieux):
		nPieux = len(dispoPieux)
	else:
		nPieux = math.ceil(Lcoupe/paramLST['param']['espPieu']) + 1
	# nPieux = math.ceil(Lcoupe/paramLST['param']['espPieu']) + 1
	LpieuTotal = (paramLST['param']['plateforme'] - paramLST['param']['AIpm'])*nPieux
	VbetonPieuTotal = math.ceil(LpieuTotal*math.pi*paramLST['param']['diaPieu']*paramLST['param']['diaPieu']/4.0)

	Vdalle = math.ceil(Lcoupe*pieux['planche']['epaisseur']*(paramLST['param']['ASpm']-paramLST['param']['FF']))

	surcharge = [charge['F'] for charge in paramLST['charges'] if charge['type']=='Caquot']
	
	coupeDict =  {
		'GENERAL': {
			'nom': coupeName,
			'Lcoupe(m)': round(Lcoupe),
			'surcharge(t/m2)': surcharge[0],
			'epaisseur': paramLST['param']['Eppm'],
			'plateforme': paramLST['param']['plateforme'],
			'TN': paramLST['param']['TN'],
			'ASpm': paramLST['param']['ASpm'],
			'AIpm': paramLST['param']['AIpm'],
			'FF': paramLST['param']['FF'],
			'profil': str(hProfil) + 'x' + str(twProfil),
			'diaPieu': paramLST['param']['diaPieu'],
			'enrobage(cm)': (paramLST['param']['diaPieu']*100.0 - hProfil/10.0)/2.0,
			'espPieu': paramLST['param']['espPieu'],
		},
		'PIEUX': {
			'nPieux': nPieux,
			'Ltotal(m)': math.ceil(LpieuTotal),
			'VbetonTotal(m3)': VbetonPieuTotal,
		},
		'CAPACITE PORTANTE': {
			'typeFondation': pieux['typeFondation'],
			'Ce': newPieu.Ce,
			'sup': newPieu.sup,
			'supEff': newPieu.supEff,
			'capaPieu(t/m)': round(10.0*newPieu.val['CARA']['COMP']/10.0/paramLST['param']['espPieu'])/10.0,
		},
		'VERIFICATION DU PROFIL': {
			'sAcier(MPa)': math.ceil(sAcier*10.0)/10.0,
			'nuance': getNuance(sAcier),
			'Lunite(m)': round((paramLST['param']['plateforme']-paramLST['param']['AIpm'])*100.0)/100.0,
			'Ltotal(m)': round((paramLST['param']['plateforme']-paramLST['param']['AIpm'])*nPieux*100.0)/100.0,
			'poidsProfils(t)': math.ceil(nPieux*float(surfaceProfil*0.785)*(paramLST['param']['plateforme']-paramLST['param']['AIpm']))/1000.0,
		}
	}

	output = {
		**paramLST,
		**paramRenard,
		**etats
	}

	output['type'] = "MICROBER"
	output['nPhases'] = len(phases)
	output['recap'] = coupeDict

	output['dispoPieux'] = dispoPieux

	return output

if __name__ == "__main__":
	param, paroiName = main()
	paroiMicroBerlinoise(param, paroiName)