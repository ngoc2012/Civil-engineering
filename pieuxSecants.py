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

def pieuxSecants(param, paroiParam, paroiName, coupeName, edgeListe, phases, paramLST, chargeList):
	import os
	import math

	from tableJson import tableJson
	projetParam = tableJson(param)
	#paroiParam = param['panneautage'][paroiName]
	#paroiParam = {
	#	**param['panneautage'][paroiName]['coupes'][coupeName],
	#	**paroiParam,
	#}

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

	#paramCoupe = paroiParam['coupes'][coupeName]
	#paramCoupe['nom'] = coupeName

	# from Parser.Coupe.Rido.donneesRidoJson import donneesRidoJson
	# output[coupeName] = donneesRidoJson(paramCoupe)
	phasage = {'provisoire' : {}, 'service': {}, 'service ultime': {}, 'accidentel': {}}

	from paroiMoulee import getNiveauTranchantNul
	etats, phasage = getEtats(paroiParam, phases)
	niveauTranchantNul = getNiveauTranchantNul(paramLST['param']['ASpm'], etats, phases)

	phasage = {'provisoire' : {}, 'service': {}, 'service ultime': {}, 'accidentel': {}}
	from getPhasageText import getPhasageText
	phasageText = getPhasageText(phasage)

	from Pieu.pieuCirc import pieuCirc
	pieux = param['pieux'][paroiParam['pieuxType']]
	pieux['diametre'] = paramLST['param']['diaPieu']
	
	#niveauVnul = min([phase['niveauVnul'] for phase in phases])
	#if 'supEff' not in pieux:
	#	pieux['supEff'] = niveauVnul
	#else:
	#	if pieux['supEff'] > niveauVnul:
	#		print('Erreur: niveau supEff imposé: ', pieux['supEff'], ' est plus haut que le niveau d\'effort tranchant nul', niveauVnul)
	if 'sup' not in pieux:
		pieux['sup'] = paramLST['param']['ASpm']

	pieux['inf'] = paramLST['param']['AIpm']
	pieux["paramCe"] = {
        "n": 100.0,
        "m": 1.0,
        "d": paramLST['param']['espPieu']
    }
	pieux["sondages"] = paroiParam['sondage'].split('-')
	print(pieux["sondages"])
	newPieu = pieuCirc(pieux)
	
	from BA.Materiaux.materiaux import BAmat
	newPieu.sectionP.materiaux = BAmat(param['materiaux'])
	newPieu.sectionP.materiaux = BAmat(param['materiaux'])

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
	
	print(etats['FOND']['Mmax'], -etats['FOND']['Mmin'])
	from Charges.charge import charge
	chargeList = [
		charge({
		'etat': "FOND",
		'approche': "COMP",
		'Mx' : 1.35*max(etats['FOND']['Mmax'], -etats['FOND']['Mmin'])*10.0*paramLST['param']['espPieu'],
		})
        ]
	if 'CARA' in etats.keys():
		chargeList.append(charge({
		'etat': "CARA",
		'approche': "COMP",
		'Mx' : max(etats['CARA']['Mmax'], -etats['CARA']['Mmin'])*10.0*paramLST['param']['espPieu'],
		}))


	# print(paramCoupe.keys())
	for i in ['CARA', 'FOND']:
		etatName = "p" + i
		if etatName in paroiParam.keys():
			for c in chargeList:
				if c.etat == i:
					print(paroiParam[etatName])
					c.N = float(paroiParam[etatName])*10.0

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
	
	from paroiMoulee import getRapport
	rapport = getRapport(paroiParam['coucheList'])
	#from Parser.CSV.rapportCSV import rapportCSV
	#rapportJson = rapportCSV(paroiParam['coucheList'])
	#rapport = dict()

	#from Geotech.couche import couche
	#from Geotech.couche import getInfCouche
	#for key in rapportJson.keys():
	#	sondage1 = []
	#	for coucheParam in rapportJson[key]:
	#		# print(coucheParam)
	#		couche1 = couche(coucheParam)
	#		sondage1.append(couche1)
	#	getInfCouche(sondage1)
	#	rapport[key] = sondage1
	
	newPieu.rapport = rapport
	for sondage in newPieu.sondages:
		newPieu.coucheList = rapport[sondage]
		for c in newPieu.coucheList:
			c.getParam(newPieu)
	
	# newPieu.getTauxTravail(newPieu.chargeList)
	newPieu.getPortance()
	# print(newPieu.diametre, newPieu.sup, newPieu.supEff, newPieu.inf)
	# print([couche.qs for couche in newPieu.coucheList])
	# print(newPieu.Rs, newPieu.Rb)
	# print(newPieu.val)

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


	#DateRIO = os.path.getmtime(paramCoupe['folder'] + '/' + coupeName + '.RIO')
	#DateLST = os.path.getmtime(paramCoupe['folder'] + '/' + coupeName + '.LST')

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
	idPieuS = 0
	#for edgeParam in paramCoupe['edgeList']:
	idListTotal = []
	for edgeParam in [p for p in param['panneautage'][paroiName]['edgeList'] if p['coupe'] == coupeName]:
		idList = txt2List(edgeParam['idList'])
		idListTotal += idList
		for i in txt2List(edgeParam['idList']):
			for ii, coor in enumerate(pieuRepartition(edgeListe[i-1], edgeParam, paramLST['param']['espPieu']*0.5)):
				idPieu += 1
				if edgeParam['start']:
					n = 0
				else:
					n = 1
				if (ii % 2) == n:
					typePieu = 'prim'
				else:
					typePieu = 'secondaire'

				dispoPieux.append({
					'id': idPieu,
					'paroi': paroiParam['type'],
					'type': typePieu,
					'diametre': paramLST['param']['diaPieu'],
					'coupe': coupeName,
					'x': coor['x'],
					'y': coor['y'],
					'Lf': paramLST['param']['plateforme'] - paramLST['param']['AIpm']
				})
			#coorList = pieuRepartition(edgeListe[i-1], edgeParam, paramLST['param']['espPieu'])
			#if edgeParam['start']:
			#	idPieuS += 1
			#	dispoPieux.append({
			#		'id': idPieuS,
			#		'paroi': paroiParam['coupes'][coupeName]['type'],
			#		'type': 'secondaire',
			#		'diametre': paramLST['param']['diaPieu'],
			#		'coupe': coupeName,
			#		'x': coorList[0]['x'] - (coorList[1]['x']/2.0 - coorList[0]['x']/2.0),
			#		'y': coorList[0]['y'] - (coorList[1]['y']/2.0 - coorList[0]['y']/2.0)
			#	})

			#for i in range(len(coorList)):
			#	idPieu += 1
			#	dispoPieux.append({
			#		'id': idPieu,
			#		'paroi': paroiParam['coupes'][coupeName]['type'],
			#		'type': 'prim',
			#		'diametre': paramLST['param']['diaPieu'],
			#		'coupe': coupeName,
			#		'x': coorList[i]['x'],
			#		'y': coorList[i]['y']
			#	})
			#	if i > 0:
			#		idPieuS += 1
			#		dispoPieux.append({
			#			'id': idPieuS,
			#			'paroi': paroiParam['coupes'][coupeName]['type'],
			#			'type': 'secondaire',
			#			'diametre': paramLST['param']['diaPieu'],
			#			'coupe': coupeName,
			#			'x': coorList[i]['x']/2.0 + coorList[i-1]['x']/2.0,
			#			'y': coorList[i]['y']/2.0 + coorList[i-1]['y']/2.0
			#		})
			#
			#if edgeParam['end']:
			#	idPieuS += 1
			#	dispoPieux.append({
			#		'id': idPieuS,
			#		'paroi': paroiParam['coupes'][coupeName]['type'],
			#		'type': 'secondaire',
			#		'diametre': paramLST['param']['diaPieu'],
			#		'coupe': coupeName,
			#		'x': coorList[len(coorList)-1]['x'] + (coorList[len(coorList)-1]['x']/2.0 - coorList[len(coorList)-2]['x']/2.0),
			#		'y': coorList[len(coorList)-1]['y'] + (coorList[len(coorList)-1]['y']/2.0 - coorList[len(coorList)-2]['y']/2.0)
			#	})
				

	#print(dispoPieux)
	#edges = [edgeListe[i-1] for i in txt2List(paroiParam['coupes'][coupeName]['edges'])]
	#Lcoupe = sum([distancePoint(edge) for edge in edges])
	Lcoupe = sum([distancePoint(edge) for i, edge in enumerate(edgeListe) if (i+1) in idListTotal])

	if len(dispoPieux) > 0:
		nPieux = len(dispoPieux)
	else:
		nPieux = math.ceil(Lcoupe/paramLST['param']['espPieu']) + 1
	
	def surface(a, d):
		# Surface entre 2 circle
		alpha = math.acos(a/d)
		return d*d*alpha/2.0 - a*d/2.0*math.sin(alpha)

	# print(surface(0.45, 0.52))
	LpieuTotal = (paramLST['param']['plateforme'] - paramLST['param']['AIpm'])*nPieux
	VbetonPieuTotal = math.ceil(LpieuTotal*(math.pi*paramLST['param']['diaPieu']*paramLST['param']['diaPieu']/4.0 - surface(paramLST['param']['espPieu']/2.0, paramLST['param']['diaPieu'])))
	AcierPieuTotal = (paramLST['param']['plateforme'] - paramLST['param']['AIpm'])*math.pi*paramLST['param']['diaPieu']*paramLST['param']['diaPieu']/4.0*ratioPieu*len([p for p in dispoPieux if p['type'] == 'prim'])

	espTirant = paramLST['param']['espPieu']+0.0
	if "espTirant" in paramLST['param'].keys():
		# print("paroiLutecienne/paroiLutecienne:espTirant = {:.2f}".format(paramLST['param']['espTirant']))
		nTirants = math.ceil(Lcoupe/paramLST['param']['espTirant'])
		espTirant = paramLST['param']['espTirant']
	else:
		nTirants = nPieux + 0

	tirants = [appui for appui in paramLST['appuis'] if appui['type']=='tirant']
	LlLs = '/'.join(["{:.1f}-{:.1f}".format(tir['Lu']-tir['Ls']/2, tir['Ls']) for tir in tirants])
	ntorontPhi = '/'.join(["{:.1f}-{:d}".format(tir['angle'], tir['nToront']) for tir in tirants])
	LscellementTotal = nTirants*sum([tir['Ls'] for tir in tirants])
	LtirantTotal = nTirants*sum([tir['Lu']+tir['Ls']/2 for tir in tirants])
	niveauxTirants = ','.join(["{:.2f}".format(tir['niveau']) for tir in tirants])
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
			'typeFondation': pieux['typeFondation'],
			'diaPieu': paramLST['param']['diaPieu'],
			'espPieu': paramLST['param']['espPieu'],
		},
		'PIEUX': {
			'nPieux': nPieux,
			'nPieuxPrincipaux': len([p for p in dispoPieux if p['type'] == 'prim']),
			'Ltotal(m)': math.ceil(LpieuTotal),
			'VbetonTotal(m3)': VbetonPieuTotal,
			'ratioPieu(kg/m3)': math.ceil(ratioPieu),
			'MELS(kNm)': math.ceil(max(etats['FOND']['Mmax'], -etats['FOND']['Mmin'])*10.0*paramLST['param']['espPieu']*10.0)/10.0,
			'VELU(kN)': math.ceil(VELU*10.0)/10.0,
			'arma': armatures,
			'cercles': cercles,
			'tauCis(MPa)': math.ceil(tau*100.0)/100.0,
			'Acier(t)': math.ceil(AcierPieuTotal/100.0)/10.0,
		},
		'CAPACITE PORTANTE': {
			'typeFondation': pieux['typeFondation'],
			'Ce': round(newPieu.Ce*1000.0)/1000.0,
			'sup': newPieu.sup,
			'supEff': newPieu.supEff,
			'capaPieu(t/m)': round(10.0*newPieu.val['CARA']['COMP']/10.0/paramLST['param']['espPieu']*2.0)/10.0,
		}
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

	output['type'] = "SEC"
	output['nPhases'] = len(phases)
	output['recap'] = coupeDict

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

	print("End pieuxSecants")
	return output

if __name__ == "__main__":
	param, paroiName = main()
	pieuxSecants(param, paroiName)
