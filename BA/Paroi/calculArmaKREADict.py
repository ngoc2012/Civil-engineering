# -*- coding: utf-8 -*-


from Charges.charge import charge
from BA.Section.Rectangle.rectangle import rectangle
from BA.Section.armRectangle import armRectangle

def renfort(A):
	if A < 0.01:
		return 0.0, 0.0
	
	from BA.bar import diametreBar, diametre, sectionBar
	
	nBarsR = [4.0, 5.0] 
	HA = [diametreBar(diametre(A*100.0/n)) for n in nBarsR]
	eff = [nBarsR[i]*sectionBar(d/10.0)/A for i, d in enumerate(HA)]
	# print(HA, eff)
	if min(HA) < 32.0:
		i = eff.index(min(eff))
		return nBarsR[i], max(HA[i], 12.0)

	nBarsR = [8.0, 10.0, 12.0] 
	HA = [diametreBar(diametre(A*100.0/n)) for n in nBarsR]
	eff = [nBarsR[i]*sectionBar(d/10.0)/A for i, d in enumerate(HA)]
	i = eff.index(min(eff))
	# print(HA, eff)
	return nBarsR[i], max(HA[i], 12.0)


def diabarList(niveau, barList):
	diamini = 40.0
	diamaxi = 0.0
	for bar in barList:
		if (niveau >= bar['end']['z']) & (niveau <= bar['start']['z']):
			diamini = min(diamini, bar['diametre'])
			diamaxi = max(diamaxi, bar['diametre'])
	return {"max": diamaxi, "min": diamini}

def cadreInt(nBars):
	if nBars == 3:
		nCadres2 = 0
		nCadres3 = 0
	elif nBars == 4:
		nCadres2 = 1
		nCadres3 = 0
	elif nBars == 5:
		nCadres2 = 0
		nCadres3 = 1
	elif nBars == 6:
		nCadres2 = 1
		nCadres3 = 0
	elif nBars == 7:
		nCadres2 = 0
		nCadres3 = 1
	elif nBars == 8:
		nCadres2 = 2
		nCadres3 = 0
	elif nBars == 9:
		nCadres2 = 2
		nCadres3 = 0
	elif nBars == 10:
		nCadres2 = 3
		nCadres3 = 0
	elif nBars == 11:
		nCadres2 = 0
		nCadres3 = 2
	elif nBars == 12:
		nCadres2 = 3
		nCadres3 = 0
	elif nBars == 13:
		nCadres2 = 2
		nCadres3 = 1
	elif nBars == 14:
		nCadres2 = 1
		nCadres3 = 2
	elif nBars == 15:
		nCadres2 = 0
		nCadres3 = 3
	elif nBars == 16:
		nCadres2 = 2
		nCadres3 = 2
	elif nBars == 17:
		nCadres2 = 2
		nCadres3 = 2
	elif nBars == 18:
		nCadres2 = 5
		nCadres3 = 0
	else:
		nCadres2 = 0
		nCadres3 = 0
	
	return nCadres2, nCadres3

def calculArmaKREADict(projetParam, paramCoupe, coupe):

	from BA.bar import encombrBar
	from BA.Section.armELU import armELU
	from BA.Section.armELS import armELS

	# unité de la coupe de calcul
	unite = 1.0
	if paramCoupe['unite'] == 't':
		unite = 10.0

	from BA.Materiaux.saDTU import saDTU

	# print(coupe['K4P'])
	# Get fck effectif
	# Class: 1, catégorie: 2, Foré boue (pieux, barrette)
	# from Pieu.pieu import getFckEff
	# fck_eff, fcd_eff, contBetonCARAmaxLimite, contBetonCARAmoyLimite = getFckEff(
	# 	1, paramCoupe['epaisseur'], 
	# 	float(coupe['K4P']['TN']) - float(coupe['K4P']['inf']), 
	# 	materiaux.beton.fck, 
	# 	arma = True, controleRenforce = False)
	from BA.Materiaux.fckEff import getFckEff
	coupe['fckEff'] = getFckEff({
		'fck': projetParam['materiaux']['beton']['fck'],
	    'typeFondation': 'FB',
	    'B': paramCoupe['epaisseur'],
	    'L': paramCoupe['ASpmr']-paramCoupe['AIpm'],
	    'arme': True,
	    'controleRenforce': False
	})
	from BA.Materiaux.beton import beton
	from BA.Section.Rectangle.rectangle import getAmin
	beton0 = beton(projetParam['materiaux']['beton'])
	Amin = getAmin(paramCoupe['largeur']*100.0, paramCoupe['epaisseur']*100.0, beton0.fctm, projetParam['materiaux']['arma']['fyk'], projetParam['materiaux']['norme'])
	
	print("Contrainte béton fcd à FOND : ", coupe['fckEff']['fcd']['FOND'])
	print("Armatures minimale :", round(Amin,2))

	from Core.Dict.getList import txt2List
	etatsLimite = dict()
	for etatName in ['CARA', 'FOND', 'ACC']:
		if paramCoupe[etatName] != 0:
			etatsLimite[etatName] = txt2List(paramCoupe[etatName])

	# for etatName, etat0 in coupe.etatList.items():
	for etatName in etatsLimite:
		# print(etatName, coupe[etatName]['MminDecale'])
		coupe[etatName]['Af'] = []
		coupe[etatName]['At'] = []
		for i, niveau in enumerate(coupe[etatName]['niveau']):
			
			coupe[etatName]['Af'].append(0.0)
			coupe[etatName]['At'].append(0.0)

			diaF = diabarList(niveau, coupe['barListF'])
			diaT = diabarList(niveau, coupe['barListT'])

			cote = ""
			# Moment minimal: armatures côté fouille
			if (-coupe[etatName]['MminDecale'][i]*unite) > 0.1:
				if etatName in ["FOND", "ACC"]:
					(A, Ap) = armELU(-coupe[etatName]['MminDecale'][i]*unite/1000.0, 
						paramCoupe['largeur'], 
						paramCoupe['epaisseur'], 
						paramCoupe['epaisseur'] - projetParam['materiaux']['beton']['enrobage']/100.0 - encombrBar(paramCoupe['diaTrans'])/1000.0 - encombrBar(diaF['max'])/2000.0, 
						coupe['fckEff']['fcd'][etatName], 
						projetParam['materiaux']['arma']['fyd'][etatName],
						paramCoupe['EaEb']
					)
				
				if etatName in ["CARA", "QP", "FREQ"]:
					(A, Ap) = armELS(-coupe[etatName]['MminDecale'][i]*unite/1000.0,
						paramCoupe['largeur'], 
						paramCoupe['epaisseur'], 
						paramCoupe['epaisseur'] - projetParam['materiaux']['beton']['enrobage']/100.0 - encombrBar(paramCoupe['diaTrans'])/1000.0 - encombrBar(diaF['max'])/2000.0, 
						0.6*coupe['fckEff']['fck'], 
						# saDTU(diametre, fck, fe=500.0, aggressive = False, niveau = "EB", printTAB = False)
						# diametre: diametre minimal de la bar
						saDTU(diaF['min'], coupe['fckEff']['fck'], projetParam['materiaux']['arma']['fyk'], aggressive = False, niveau = "EB", printTAB = False),
						paramCoupe['EaEb']
					)
				
				coupe[etatName]['Af'][i] = max(coupe[etatName]['Af'][i], A)
				coupe[etatName]['At'][i] = min(coupe[etatName]['At'][i], -Ap)

			# Moment maximal: armatures côté terre
			if (coupe[etatName]['MmaxDecale'][i]*unite) > 0.1:
				if etatName in ["FOND", "ACC"]:
					# (A, Ap) = armELU(etat0.MmaxDecale[i]*unite/1000.0, 
					# 	paramCoupe['largeur'], 
					# 	paramCoupe['epaisseur'], 
					# 	paramCoupe['epaisseur'] - projetParam['materiaux']['beton']['enrobage']/100.0 - encombrBar(paramCoupe['diaTrans'])/1000.0 - encombrBar(diaT['max'])/2000.0, 
					# 	materiaux.beton.fcd[etatName], 
					# 	materiaux.arma.fyd[etatName],
					# 	paramCoupe['EaEb']
					# )
					(A, Ap) = armELU(coupe[etatName]['MmaxDecale'][i]*unite/1000.0, 
						paramCoupe['largeur'], 
						paramCoupe['epaisseur'], 
						paramCoupe['epaisseur'] - projetParam['materiaux']['beton']['enrobage']/100.0 - encombrBar(paramCoupe['diaTrans'])/1000.0 - encombrBar(diaT['max'])/2000.0, 
						coupe['fckEff']['fcd'][etatName], 
						projetParam['materiaux']['arma']['fyd'][etatName],
						paramCoupe['EaEb']
					)
				
				if etatName in ["CARA", "QP", "FREQ"]:
					# (A, Ap) = armELS(etat0.MmaxDecale[i]*unite/1000.0,
					# 	paramCoupe['largeur'], 
					# 	paramCoupe['epaisseur'], 
					# 	paramCoupe['epaisseur'] - projetParam['materiaux']['beton']['enrobage']/100.0 - encombrBar(paramCoupe['diaTrans'])/1000.0 - encombrBar(diaT['max'])/2000.0, 
					# 	0.6*fck_eff, 
					# 	saDTU(diaT['min'], fck_eff, materiaux.arma.fyk, aggressive = False, niveau = "EB", printTAB = False),
					# 	paramCoupe['EaEb']
					# )
					(A, Ap) = armELS(coupe[etatName]['MmaxDecale'][i]*unite/1000.0,
						paramCoupe['largeur'], 
						paramCoupe['epaisseur'], 
						paramCoupe['epaisseur'] - projetParam['materiaux']['beton']['enrobage']/100.0 - encombrBar(paramCoupe['diaTrans'])/1000.0 - encombrBar(diaT['max'])/2000.0, 
						0.6*coupe['fckEff']['fck'], 
						# saDTU(diametre, fck, fe=500.0, aggressive = False, niveau = "EB", printTAB = False)
						# diametre: diametre minimal de la bar
						saDTU(diaF['min'], coupe['fckEff']['fck'], projetParam['materiaux']['arma']['fyk'], aggressive = False, niveau = "EB", printTAB = False),
						paramCoupe['EaEb']
					)
				
				coupe[etatName]['At'][i] = min(coupe[etatName]['At'][i], -A)
				coupe[etatName]['Af'][i] = max(coupe[etatName]['Af'][i], Ap)
		
	# csvTxt = [['Cote', 'Etat', 'Niveau', 'Section']]	
	# for etatName, etat0 in coupe.etatList.items():
	# 	csvTxt += [[ 'F', etatName, niveau, Af ] for niveau, Af in zip(etat0.niveau, coupe[etatName]['Af'])]
	# 	csvTxt += [[ 'T', etatName, niveau, At ] for niveau, At in zip(etat0.niveau, coupe[etatName]['At'])]
		
	# # =============================== CSV ================================
	# import csv
	# with open(filename, 'w', newline='') as csvfile:
	# 	spamwriter = csv.writer(csvfile, delimiter=',', quotechar='|', quoting=csv.QUOTE_MINIMAL)
	# 	spamwriter.writerows(csvTxt)

	# =============================== RATIO ================================
	# Poids des cages:
	import math
	coupe['ratio'] = 0.0
	nBars = 0
	Lpan = paramCoupe['ASpmr'] - paramCoupe['AIpm']
	from BA.bar import poidsBar, getPoids

	for bar in (coupe['barListF'] + coupe['barListT']):
		# Nombre de bars par cage
		nBars0 = math.ceil(paramCoupe['panLength']/paramCoupe['nCage']*bar['nBars'])
		# Ratio
		coupe['ratio'] += nBars0/bar['nBars']*getPoids(bar)*paramCoupe['nCage']/paramCoupe['panLength']/Lpan/paramCoupe['epaisseur']
		nBars = max(nBars, nBars0)
		# print(Lpan, bar.diametre, bar['nBars'], bar.getPoids(), nBars0/bar['nBars'], bar.getPoids(), paramCoupe['nCage'], paramCoupe['panLength'], Lpan, paramCoupe['epaisseur'])
		
	# print("Ratio de la coupe " + coupe.name + " : " + str(round(coupe['ratio'],2)) + "kg/m3 (bars seuls)")

	# ======================================================================
	# Poids des cadres:
	# Cadre extérieur:
	LcadreExt = 2*paramCoupe['epaisseur'] - 2*2*projetParam['materiaux']['beton']['enrobage']/100.0 + 2*(paramCoupe['panLength'] - (paramCoupe['nCage']-1)*0.2 - 0.55)/paramCoupe['nCage'] + paramCoupe['nCage']*2*0.1

	coupe['ratio'] += paramCoupe['nCage'] * LcadreExt * poidsBar(paramCoupe['diaTrans']) / (paramCoupe['espTrans']/100.0) / paramCoupe['panLength'] / paramCoupe['epaisseur']
		
	# Cadre intérieur:
	# Nombre de cadres
	nCadres2, nCadres3 = cadreInt(nBars)

	# Espacement 
	longCadreExt = (paramCoupe['panLength'] - (paramCoupe['nCage']-1)*0.2 - 0.55)/paramCoupe['nCage']
	esp = longCadreExt/nBars

	Lcadre2 = 2.0*((encombrBar(max(diaF['max'], diaT['max'])) + encombrBar(paramCoupe['diaTransInt']))/1000.0 + esp + paramCoupe['epaisseur'] - 2*projetParam['materiaux']['beton']['enrobage']/100.0 + 0.1)
	Lcadre3 = 2.0*((encombrBar(max(diaF['max'], diaT['max'])) + encombrBar(paramCoupe['diaTransInt']))/1000.0 + 2*esp + paramCoupe['epaisseur'] - 2*projetParam['materiaux']['beton']['enrobage']/100.0 + 0.1)

	coupe['ratio'] += nCadres2 * Lcadre2 * poidsBar(paramCoupe['diaTransInt']) / (paramCoupe['espTrans']/100.0) / paramCoupe['panLength'] / paramCoupe['epaisseur']
	coupe['ratio'] += nCadres3 * Lcadre3 * poidsBar(paramCoupe['diaTransInt']) / (paramCoupe['espTrans']/100.0) / paramCoupe['panLength'] / paramCoupe['epaisseur']

	# print(nBars, esp, LcadreExt, nCadres2, Lcadre2, nCadres3, Lcadre3)
	# print("Ratio de la coupe " + coupe['nom'] + " : " + str(round(coupe['ratio'],2)) + "kg/m3 (avec cadres)")
	
	print("Ratio de la coupe " + coupe['nom'] + " : " + str(-5*(coupe['ratio']//-5)) + "kg/m3 (sans renfort) ", str(round(coupe['ratio'],2)))
	# ======================================================================
	# Poids des renfort de la poutre lierne:
		
	from Core.Dict.getList import txt2List
		

	# for lit in txt2List(paramCoupe['litButons']):
	for appui in (coupe['K4P']['butons'] + coupe['K4P']['tirants']):
		if (appui['type'] == 'tirant') | ((appui['type'] == 'buton') & (appui['lit'] in txt2List(paramCoupe['litButons']))):
			# print(appui['type'])
			# Fanc = appui['F']
			R = appui['FELU']*unite/1000.0*paramCoupe['panLength']/paramCoupe['nAppuis']
			M = appui['FELU']*unite/1000.0*pow(paramCoupe['panLength']/paramCoupe['nAppuis']/2.0, 2)/2.0
			# print(Fanc, M, R/2.0*paramCoupe['platine']/4.0)
			platine = paramCoupe['platineTirant']
			if appui['type'] == 'buton':
				platine = paramCoupe['platineButon']

			(A, Ap) = armELU(M - R/2.0*platine/4.0, 
				paramCoupe['largeur'], 
				paramCoupe['epaisseur'], 
				paramCoupe['epaisseur'] - projetParam['materiaux']['beton']['enrobage']/100.0 - encombrBar(paramCoupe['diaTrans'])/1000.0 - encombrBar(diaF['max'])/2000.0, 
				coupe['fckEff']['fcd']['FOND'],
				projetParam['materiaux']['arma']['fyd']['FOND'],
				paramCoupe['EaEb']
			)
							
			n, HA = renfort(A)
			# coupe['ratio'] += n * paramCoupe['panLength'] * poidsBar(HA) / paramCoupe['panLength'] / paramCoupe['epaisseur'] / Lpan
			coupe['ratio'] += n * poidsBar(HA) / paramCoupe['epaisseur'] / Lpan
			n, HA = renfort(Ap)
			coupe['ratio'] += n * poidsBar(HA) / paramCoupe['epaisseur'] / Lpan
			print("Renfort lit ", appui['lit'], ": , effort: ", appui['FELU']*unite, " kN, côté terre ", renfort(A), round(A,2), ", côté fouille ", renfort(Ap), round(Ap,2))
			# print(coupe['resultats']['ELU_Reactions'][(coupe['resultats']['ELU_Reactions']['i'] == lit) & (abs(coupe['resultats']['ELU_Reactions']['Fanc']) > 0.0)])
			# print("smt", coupe['resultats']['ELU_Reactions'][coupe['resultats']['ELU_Reactions']['i'] == lit]['k'])
			# if coupe['resultats']['ELU_Reactions'][coupe['resultats']['ELU_Reactions']['i'] == lit]['k'] == 1:
			# 	tirants.append({'Fanc': Fanc})


	# import collections
	# tirants = collections.OrderedDict()
	# butons = collections.OrderedDict()
	# # print(coupe.keys())
	# for iPhase, phase in enumerate(coupe['K4P']['phasesKREA']):
	# 	# iTirant = 0
	# 	# iButon = 0
	# 	for action in phase['Actions']['Action']:
	# 		if action['TypeAction'] == "Tirant":
	# 			# iTirant += 1
	# 			if action['TypeActivation'] == "Activer":
	# 				tirants[action['Identifiant']] = {
	# 					"niveau": float(action['NiveauApplication']['Value']),
	# 					"raideur": float(action['Raideur']['Value']),
	# 					"angle": float(action['Angle']['Value']),
	# 					"precontrainte": float(action['Precontrainte']['Value']),
	# 					"Lutile": float(action['LongueurUtile']['Value']),
	# 					"Ls": float(action['LongueurScellement']['Value']),
	# 					"Ll": float(action['LongueurUtile']['Value']) - float(action['LongueurScellement']['Value'])*0.5,
	# 					"phases": [iPhase, len(coupe['K4P']['phasesKREA'])],
	# 					"Fanc": dict()
	# 				}

	# 				# Fanc = float(coupe['resultats']['ELU_Reactions'][(coupe['resultats']['ELU_Reactions']['i'] == iTirant) & (coupe['resultats']['ELU_Reactions']['iPhase'] == iPhase) & (coupe['resultats']['ELU_Reactions']['k'] == 1)]['Fanc'])

	# 				# tirants[action['Identifiant']]['Fanc'] = max(tirants[action['Identifiant']]['Fanc'], Fanc)

	# 				# print(iPhase+1, action['TypeAction'], action['TypeActivation'], action['NiveauApplication']['Value'], action['Raideur']['Value'], action['Precontrainte']['Value'], action['Angle']['Value'], action['LongueurUtile']['Value'], action['LongueurScellement']['Value'], action['Identifiant'], action['GuidActionDesactive'])
				
	# 			elif action['TypeActivation'] == "Desactiver":
	# 				tirants[action['GuidActionDesactive']]['phases'][1] = iPhase-1
	# 				# print(iPhase+1, action['TypeAction'], action['TypeActivation'], action['NiveauApplication']['Value'], action['Raideur']['Value'], action['Precontrainte']['Value'], action['Angle']['Value'], action['LongueurUtile']['Value'], action['LongueurScellement']['Value'], action['Identifiant'], action['GuidActionDesactive'] )
				
				
	# 		if action['TypeAction'] == "Buton":
	# 			# iButon += 1
	# 			if action['TypeActivation'] == "Activer":
	# 				butons[action['Identifiant']] = {
	# 					"niveau": float(action['NiveauApplication']['Value']),
	# 					"raideur": float(action['Raideur']['Value']),
	# 					"angle": float(action['Angle']['Value']),
	# 					"precontrainte": float(action['Precontrainte']['Value']),
	# 					"phases": [iPhase, len(coupe['K4P']['phasesKREA'])],
	# 					"Fanc": dict()
	# 				}
	# 				# print(iPhase+1, action['TypeAction'], action['TypeActivation'], action['NiveauApplication']['Value'], action['Raideur']['Value'], action['Precontrainte']['Value'], action['Angle']['Value'], action['LongueurUtile']['Value'], action['LongueurScellement']['Value'], action['Identifiant'], action['GuidActionDesactive'])
				
	# 			elif action['TypeActivation'] == "Desactiver":
	# 				butons[action['GuidActionDesactive']]['phases'][1] = iPhase-1

	# 			# print(iPhase+1, action['TypeAction'], action['TypeActivation'],action['NiveauApplication']['Value'], action['Raideur']['Value'], action['Precontrainte']['Value'], action['Angle']['Value'])
	# 	# print(phase)
		
	# from Core.Dict.getList import getList
	# etats = dict()
	# for etatName, etat0 in coupe.etatsLimite.items():
	# 	etats[etatName] = getList([etat0['phases']])

	# for iPhase, phase in enumerate(coupe['K4P']['phases']):
	# 	tiranstList = [t for t in tirants if (iPhase+1) in t['phases']]
	# 	butonsList = [t for t in butons if (iPhase+1) in t['phases']]

	# 	for etatName, etat0 in coupe.etatsLimite.items():
	# 		if (iPhase+1) in getList([etat0['phases']]):
	# 			if etatName in ['QP', 'CARA']:
	# 				phase = coupe['resultats']['ELS_Reactions'][coupe['resultats']['ELS_Reactions']['iPhase'] == (iPhase+1)]
	# 			else:
	# 				phase = coupe['resultats']['ELU_Reactions'][coupe['resultats']['ELU_Reactions']['iPhase'] == (iPhase+1)]
	# 			if len(phase) > 0:
	# 				# print(phase)
	# 				for i in range(len(phase)):
	# 					if phase.iloc[i]['k'] == 1:
	# 						print(phase.iloc[i]['i'], phase.iloc[i]['Fanc'])

		# for k in phase['k']

	# print()
	# print(tirants)
	print("Niveau supérieure de la paroi :", float(coupe['K4P']['sup']))
	print("Niveau inférieur de la paroi :", float(coupe['K4P']['inf']))
	print("Ratio de la coupe " + coupe['nom'] + " : " + str(-5*(coupe['ratio']//-5)) + "kg/m3 (avec renforts) ", str(round(coupe['ratio'],2)))
