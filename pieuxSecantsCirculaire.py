# -*- coding: utf-8 -*-

import math

from getEtats import getEtats
from paroiMoulee import getNiveauTranchantNul, getRapport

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

def pieuxSecantsCirculaire(param, paroiName, coupeName):
	import os
	import math

	from tableJson import tableJson
	projetParam = tableJson(param)
	# paroiParam = param['panneautage'][paroiName]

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

	# paramCoupe = paroiParam['coupes'][coupeName]
	# paramCoupe['nom'] = coupeName

	paramCoupe = param['panneautage'][paroiName]['coupes'][coupeName]
	paramCoupe['nom'] = coupeName
	paroiParam = param['panneautage'][paroiName]['coupes'][coupeName]

	# from Parser.Coupe.Rido.donneesRidoJson import donneesRidoJson
	# output[coupeName] = donneesRidoJson(paramCoupe)
	from RIDOLSTdonnees import RIDOLSTdonnees
	from RIDOLSTtables import RIDOLSTtables

	paramLST = RIDOLSTdonnees(paramCoupe['folder'] + '/' + coupeName + '.LST')
	phases = RIDOLSTtables(paramCoupe['folder'] + '/' + coupeName + '.LST', paramLST)
	
	Eppm = paramLST['param']['Eppm']
	ASpm = paramLST['param']['ASpm']
	AIpm = paramLST['param']['AIpm']
	AppRad = paramLST['param']['AppRad']
	FF = paramLST['param']['FF']

	etats, phasage = getEtats(paroiParam, phases)
	niveauTranchantNul = getNiveauTranchantNul(paramLST['param']['ASpm'], etats, phases)
	
	from BA.Materiaux.fckEff import getFckEff
	fckEff = getFckEff({
		'fck': projetParam['materiaux']['beton']['fck'],
		'typeFondation': 'FB',
		'B': paramLST['param']['Eppm'],
		'L': paramLST['param']['plateforme']-paramLST['param']['AIpm'],
		'arme': True,
		'controleRenforce': False
	})
	
	Eb = {}
	Eb['ACC'] = float(paramLST['param']['Eba'])
	Eb['FOND'] = float(paramLST['param']['Ebc'])
	Eb['CARA'] = float(paramLST['param']['Ebl'])
	Eb['EB'] = float(paramLST['param']['Ebl'])
	Eb['EH'] = float(paramLST['param']['Ebl'])
	Eb['EE'] = float(paramLST['param']['Eba'])
	# print(fckEff)
	errors = []
	for e, etat in etats.items():
	    # R = paramLST['param']['diametre']/2.0 + paroiParam['defautImplantation'] + paroiParam['defautInclinaison']*(ASpm - AppRad) + Eppm/2.0
	    R = paramLST['param']['diametre']/2.0 + paroiParam['defautImplantation'] + paroiParam['defautInclinaison']*(ASpm - AppRad) + Eppm/2.0
	    etat['contrainteBeton'] = round(etat['dMax']/1000.0*Eb[e]/R/100.0*10.0)/10.0

	    if e in ['EB', 'EH', 'CARA']:
	        etat['contrainteBetonAdmissible'] = round( 0.3*fckEff['fck'] *10.0)/10.0
	    elif e in ['EE', 'ACC']:
	        etat['contrainteBetonAdmissible'] = round( fckEff['fcd']['ACC'] *10.0)/10.0
	    elif e == 'FOND':
	        etat['contrainteBetonAdmissible'] = round( fckEff['fcd']['FOND'] *10.0)/10.0
	    if etat['contrainteBeton'] > etat['contrainteBetonAdmissible']:
	        errors.append("Contrainte béton moyenne " + str(etat['contrainteBeton']) + " dépasse la limite " + str(etat['contrainteBetonAdmissible']))
			
	# print(etats.keys())

	from Pieu.pieuCirc import pieuCirc
	pieux = paroiParam['pieux']
	pieux['diametre'] = paramLST['param']['diaPieu']
	
	# niveauVnul = min([phase['niveauVnul'] for phase in phases])
	if 'supEff' not in pieux:
		pieux['supEff'] = niveauTranchantNul
	else:
		if pieux['supEff'] > niveauTranchantNul:
			print('Erreur: niveau supEff imposé: ', pieux['supEff'], ' est plus haut que le niveau d\'effort tranchant nul', niveauTranchantNul)
	if 'sup' not in pieux:
		pieux['sup'] = paramLST['param']['ASpm']

	pieux['inf'] = paramLST['param']['AIpm']
	pieux["paramCe"] = {
        "n": 100.0,
        "m": 1.0,
        "d": paramLST['param']['espPieu']
    }
	pieux["sondages"] = paroiParam["sondage"].split(";")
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
	if "N_CARA" in paramCoupe.keys():
		# print("N_CARA")
		for c in chargeList:
			if c.etat == "CARA":
				c.N = paramCoupe['N_CARA']*10.0*paramLST['param']['espPieu']
			if c.etat == "FOND":
				c.N = paramCoupe['N_CARA']*1.35*10.0*paramLST['param']['espPieu']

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
	
	# print(paroiParam.keys())
	from Parser.CSV.rapportCSV import rapportCSV
	rapport = getRapport({sondage: param['panneautage'][paroiName]['sondagesFolder'] + '/' + sondage + '.csv' for sondage in paroiParam['sondage'].split(";")})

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


	DateRIO = os.path.getmtime(paramCoupe['folder'] + '/' + coupeName + '.RIO')
	DateLST = os.path.getmtime(paramCoupe['folder'] + '/' + coupeName + '.LST')

	if DateRIO > DateLST:
		print("Erreurs: résultats ne sont pas à jours pour la coupe: ", coupeName, " , RIO: ", strftime("%a %d %b %Y %H:%M:%S", gmtime(DateRIO)), " , LST: ", strftime("%a %d %b %Y %H:%M:%S", gmtime(DateLST)))
	
	def distancePoint(pointList):
		return pow(pow((pointList[0]['x'] - pointList[1]['x']),2)+pow((pointList[0]['y'] - pointList[1]['y']),2), 0.5)
	
	from Pieu.pieuRepartition import pieuRepartition

	dispoPieux = []
	idPieu = 0
	R = paramLST['param']['diametre']/2.0 + paroiParam['defautImplantation'] + paroiParam['defautInclinaison']*(ASpm - AppRad) + paramLST['param']['diaPieu']/2.0

	nPieux = math.ceil(2.0*math.pi*R/ paramLST['param']['espPieu']) * 2

	espPieuReel = 2.0*math.pi*R/math.ceil(2.0*math.pi*R/paramLST['param']['espPieu'])

	for i in range(nPieux):
		# x = R*math.cos(math.radians(i*math.pi*2.0/nPieux))
		# y = R*math.sin(math.radians(i*math.pi*2.0/nPieux))
		idPieu += 1
		if (idPieu%2) == 1:
			typePieu = 'prim'
		else:
			typePieu = 'secondaire'
		dispoPieux.append({
			'id': idPieu,
			'paroi': paroiParam['type'],
			'type': typePieu,
			'diametre': paramLST['param']['diaPieu'],
			'coupe': coupeName,
			'Lf': paramLST['param']['plateforme'] - paramLST['param']['AIpm'],
			'x': R*math.cos(i*math.pi*2.0/nPieux),
			'y': R*math.sin(i*math.pi*2.0/nPieux)
		})
	
	def surface(a, d):
		# Surface entre 2 circle: a distance entre 2 circle, d diamètre
		alpha = math.acos(a/d)
		return d*d*alpha/2.0 - a*d/2.0*math.sin(alpha)

	# print(surface(0.45, 0.52))
	LpieuTotal = (paramLST['param']['plateforme'] - paramLST['param']['AIpm'])*nPieux

	VbetonPieuTotal = math.ceil(nPieux*(paramLST['param']['ASpm'] - paramLST['param']['AIpm'])*(math.pi*paramLST['param']['diaPieu']*paramLST['param']['diaPieu']/4.0 - surface(paramLST['param']['espPieu']/2.0, paramLST['param']['diaPieu'])))

	# print(paramLST['param']['espPieu']/2.0, paramLST['param']['diaPieu'], surface(paramLST['param']['espPieu']/2.0, paramLST['param']['diaPieu']))

	AcierPieuTotal = (paramLST['param']['ASpm'] - paramLST['param']['AIpm'])*math.pi*paramLST['param']['diaPieu']*paramLST['param']['diaPieu']/4.0*ratioPieu*len([p for p in dispoPieux if p['type'] == 'prim'])

	from Geotech.renard import perteCharge, renard
	from Geotech.boulance import boulance
	
	u = perteCharge({
		'd': paramLST['param']['TN'] - paramLST['param']['FF'],
		't': paramLST['param']['FF'] - paramLST['param']['AIpm'],
		'D': paramLST['param']['FF'] - paramLST['param']['AIpm'] + paroiParam['stabilite']['Dprenard']
	})
	    
	# print(paramLST['couches'])
	surcharges = [charge['F'] for charge in paramLST['charges'] if charge['type']=='Caquot']
	if len(surcharges) > 0 :
	    surcharge = surcharges[0]
	else:
	    surcharge = 0.0
	
	paramRenard = {}
	paramBoulance = {}
	for approche in ['approche1', 'approche2', 'exacte', 'finie']:
	    paramRenard[approche] = renard(paramLST['couches'], {
	        'zh': paramLST['param']['FF'],
	        'zf': paramLST['param']['AIpm'],
	        'zw1': paramLST['param']['EC'],
	        'zw2': paramLST['param']['FF'] - 1.0,
	        'i1': 1.0 - u[approche],
	        'i2': u[approche],
	        'u': u[approche],
	        'gammaE': 1.0,
	        'surcharge': surcharge,
	    })
	    paramBoulance[approche] = boulance(paramLST['couches'], {
	        'zh': paramLST['param']['FF'],
	        'zf': paramLST['param']['AIpm'],
	        'zw1': paramLST['param']['EC'],
	        'zw2': paramLST['param']['FF'] - 1.0,
	        'i1': 1.0 - u[approche],
	        'i2': u[approche],
	        'u': u[approche],
	        'gammaE': 1.0,
	        'surcharge': surcharge,
	    })
		
	coupeDict =  {
		'GENERAL': {
			'nom': coupeName,
			# 'Lcoupe(m)': round(Lcoupe),
			'surcharge(t/m2)': surcharge,
			'epaisseur': paramLST['param']['Eppm'],
			'plateforme': paramLST['param']['plateforme'],
			'TN': paramLST['param']['TN'],
			'ASpm': paramLST['param']['ASpm'],
			'AIpm': paramLST['param']['AIpm'],
			'FF': paramLST['param']['FF'],
			'typeFondation': pieux['typeFondation'],
			'diaPieu': paramLST['param']['diaPieu'],
			'espPieu': round(espPieuReel*10000.0)/10000.0,
		},
		'PIEUX': {
			'nPieux': nPieux,
			'nPieuxPrincipaux': len([p for p in dispoPieux if p['type'] == 'prim']),
			'Ltotal(m)': math.ceil(LpieuTotal),
			'VbetonTotal(m3)': VbetonPieuTotal,
			# 'R': R,
			# 'VbetonTotal(m3)(check)': math.ceil(2.0*math.pi*R*paramLST['param']['diaPieu']*(paramLST['param']['ASpm'] - paramLST['param']['AIpm'])),
			'ratioPieu(kg/m3)': math.ceil(ratioPieu),
			'MELS(kNm)': math.ceil(max(etats['FOND']['Mmax'], -etats['FOND']['Mmin'])*10.0*paramLST['param']['espPieu']*10.0)/10.0,
			'VELU(kN)': math.ceil(VELU*10.0)/10.0,
			'arma': armatures,
			'cercles': cercles,
			'tauCis(MPa)': math.ceil(tau*100.0)/100.0,
			'Acier(t)': math.ceil(AcierPieuTotal/100.0)/10.0,
			# 'Acier(t)(check)': math.ceil(ratioPieu*2.0*math.pi*R*paramLST['param']['diaPieu']*(paramLST['param']['ASpm'] - paramLST['param']['AIpm'])/1000.0),
		},
		'CAPACITE PORTANTE': {
			'typeFondation': pieux['typeFondation'],
			'Ce': round(newPieu.Ce*1000.0)/1000.0,
			'sup': newPieu.sup,
			'supEff': newPieu.supEff,
			'capaPieu(t/m)': round(10.0*newPieu.val['CARA']['COMP']/10.0/paramLST['param']['espPieu']*2.0)/10.0,
		}
	}

	output = {
		**paramLST,
		**paramRenard,
		**etats
	}

	output['errors'] = errors
	output['avertissments'] = []

	output['type'] = "PSC"
	output['nPhases'] = len(phases)
	output['recap'] = coupeDict
	if paramCoupe['Renard']:
		output['renard'] = paramRenard['couches']
	if paramCoupe['Boulance']:
		output['boulance'] = paramBoulance['couches']
	# output['graph'] = paroiParam['graph']
	from importJson import importJson
	output['graphStyle'] = importJson(paramCoupe['graphStyle'])
	output['etats'] = etats
	output['phases'] = phases
	output['model'] = paramLST
	    
	output['materiaux'] = projetParam['materiaux']
	from BA.Materiaux.beton import setClasseResistance
	output['materiaux']['beton']['classeResistance'] = setClasseResistance(projetParam['materiaux']['beton']['fck'])
	output['phasage'] = phasage
	output['tirants'] = []

	output['dispoPieux'] = dispoPieux
	
	return output
	
# if __name__ == "__main__":
# 	param, paroiName = main()
# 	pieuxSecants(param, paroiName)