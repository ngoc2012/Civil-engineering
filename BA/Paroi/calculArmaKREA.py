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
		if (niveau >= bar.end.z) & (niveau <= bar.start.z):
			diamini = min(diamini, bar.diametre)
			diamaxi = max(diamaxi, bar.diametre)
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

def calculArmaKREA(coupe, param, materiaux, filename):

	from BA.bar import encombrBar
	from BA.Section.armELU import armELU
	from BA.Section.armELS import armELS

	from BA.Section.Rectangle.rectangle import getAmin
	Amin = getAmin(param['largeur']*100.0, coupe.Eppm*100.0, materiaux.beton.fctm, materiaux.arma.fyk, materiaux.norme)

	# unité de la coupe de calcul
	unite = 1.0
	if param['unite'] == 't':
		unite = 10.0

	from BA.Materiaux.saDTU import saDTU

	# print(coupe.param)
	# Get fck effectif
	# Class: 1, catégorie: 2, Foré boue (pieux, barrette)
	from Pieu.pieu import getFckEff
	fck_eff, fcd_eff, contBetonCARAmaxLimite, contBetonCARAmoyLimite = getFckEff(
		1, coupe.Eppm, 
		float(coupe.param['TN']) - float(coupe.param['inf']), 
		materiaux.beton.fck, 
		arma = True, controleRenforce = False)

	
	for etatName, etat0 in coupe.etatList.items():
		for i, niveau in enumerate(etat0.niveau):
			
			etat0.Af.append(0.0)
			etat0.At.append(0.0)

			diaF = diabarList(niveau, coupe.barListF)
			diaT = diabarList(niveau, coupe.barListT)

			cote = ""
			# Moment minimal: armatures côté fouille
			if (-etat0.MminDecale[i]*unite) > 0.1:
				if etat0.name in ["FOND", "ACC"]:
					(A, Ap) = armELU(-etat0.MminDecale[i]*unite/1000.0, 
						param['largeur'], 
						coupe.Eppm, 
						coupe.Eppm - materiaux.beton.enrobage/100.0 - encombrBar(param['diaTrans'])/1000.0 - encombrBar(diaF['max'])/2000.0, 
						materiaux.beton.fcd[etat0.name], 
						materiaux.arma.fyd[etat0.name],
						param['EaEb']
					)
				
				if etat0.name in ["CARA", "QP", "FREQ"]:
					(A, Ap) = armELS(-etat0.MminDecale[i]*unite/1000.0,
						param['largeur'], 
						coupe.Eppm, 
						coupe.Eppm - materiaux.beton.enrobage/100.0 - encombrBar(param['diaTrans'])/1000.0 - encombrBar(diaF['max'])/2000.0, 
						0.6*fck_eff, 
						# saDTU(diametre, fck, fe=500.0, aggressive = False, niveau = "EB", printTAB = False)
						# diametre: diametre minimal de la bar
						saDTU(diaF['min'], fck_eff, materiaux.arma.fyk, aggressive = False, niveau = "EB", printTAB = False),
						param['EaEb']
					)
				
				etat0.Af[i] = max(etat0.Af[i], A)
				etat0.At[i] = min(etat0.At[i], -Ap)

			# Moment maximal: armatures côté terre
			if (etat0.MmaxDecale[i]*unite) > 0.1:
				if etat0.name in ["FOND", "ACC"]:
					(A, Ap) = armELU(etat0.MmaxDecale[i]*unite/1000.0, 
						param['largeur'], 
						coupe.Eppm, 
						coupe.Eppm - materiaux.beton.enrobage/100.0 - encombrBar(param['diaTrans'])/1000.0 - encombrBar(diaT['max'])/2000.0, 
						materiaux.beton.fcd[etat0.name], 
						materiaux.arma.fyd[etat0.name],
						param['EaEb']
					)
				
				if etat0.name in ["CARA", "QP", "FREQ"]:
					(A, Ap) = armELS(etat0.MmaxDecale[i]*unite/1000.0,
						param['largeur'], 
						coupe.Eppm, 
						coupe.Eppm - materiaux.beton.enrobage/100.0 - encombrBar(param['diaTrans'])/1000.0 - encombrBar(diaT['max'])/2000.0, 
						0.6*fck_eff, 
						saDTU(diaT['min'], fck_eff, materiaux.arma.fyk, aggressive = False, niveau = "EB", printTAB = False),
						param['EaEb']
					)
				
				etat0.At[i] = min(etat0.At[i], -A)
				etat0.Af[i] = max(etat0.Af[i], Ap)
	
	csvTxt = [['Cote', 'Etat', 'Niveau', 'Section']]	
	for etatName, etat0 in coupe.etatList.items():
		csvTxt += [[ 'F', etat0.name, niveau, Af ] for niveau, Af in zip(etat0.niveau, etat0.Af)]
		csvTxt += [[ 'T', etat0.name, niveau, At ] for niveau, At in zip(etat0.niveau, etat0.At)]
	
	# =============================== CSV ================================
	import csv
	with open(filename, 'w', newline='') as csvfile:
		spamwriter = csv.writer(csvfile, delimiter=',', quotechar='|', quoting=csv.QUOTE_MINIMAL)
		spamwriter.writerows(csvTxt)

	# =============================== RATIO ================================
	# Poids des cages:
	import math
	coupe.ratio = 0.0
	nBars = 0
	Lpan = float(coupe.param['sup']) - float(coupe.param['inf'])
	from BA.bar import poidsBar

	for bar in (coupe.barListF + coupe.barListT):
		# Nombre de bars par cage
		nBars0 = math.ceil(param['panLength']/param['nCage']*bar.nBars)
		# Ratio
		coupe.ratio += nBars0/bar.nBars*bar.getPoids()*param['nCage']/param['panLength']/Lpan/coupe.Eppm
		nBars = max(nBars, nBars0)
		# print(Lpan, bar.diametre, bar.nBars, bar.getPoids(), nBars0/bar.nBars, bar.getPoids(), param['nCage'], param['panLength'], Lpan, coupe.Eppm)
	
	# print("Ratio de la coupe " + coupe.name + " : " + str(round(coupe.ratio,2)) + "kg/m3 (bars seuls)")

	# ======================================================================
	# Poids des cadres:
	# Cadre extérieur:
	LcadreExt = 2*coupe.Eppm - 2*2*materiaux.beton.enrobage/100.0 + 2*(param['panLength'] - (param['nCage']-1)*0.2 - 0.55)/param['nCage'] + param['nCage']*2*0.1

	coupe.ratio += param['nCage'] * LcadreExt * poidsBar(param['diaTrans']) / (param['espTrans']/100.0) / param['panLength'] / coupe.Eppm
	
	# Cadre intérieur:
	# Nombre de cadres
	nCadres2, nCadres3 = cadreInt(nBars)

	# Espacement 
	longCadreExt = (param['panLength'] - (param['nCage']-1)*0.2 - 0.55)/param['nCage']
	esp = longCadreExt/nBars

	Lcadre2 = 2.0*((encombrBar(max(diaF['max'], diaT['max'])) + encombrBar(param['diaTransInt']))/1000.0 + esp + coupe.Eppm - 2*materiaux.beton.enrobage/100.0 + 0.1)
	Lcadre3 = 2.0*((encombrBar(max(diaF['max'], diaT['max'])) + encombrBar(param['diaTransInt']))/1000.0 + 2*esp + coupe.Eppm - 2*materiaux.beton.enrobage/100.0 + 0.1)

	coupe.ratio += nCadres2 * Lcadre2 * poidsBar(param['diaTransInt']) / (param['espTrans']/100.0) / param['panLength'] / coupe.Eppm
	coupe.ratio += nCadres3 * Lcadre3 * poidsBar(param['diaTransInt']) / (param['espTrans']/100.0) / param['panLength'] / coupe.Eppm

	# print(nBars, esp, LcadreExt, nCadres2, Lcadre2, nCadres3, Lcadre3)
	# print("Ratio de la coupe " + coupe.name + " : " + str(round(coupe.ratio,2)) + "kg/m3 (avec cadres)")
	
	# ======================================================================
	# Poids des renfort de la poutre lierne:
	
	for lit in param['litButons']:
		Fanc = max(coupe.output['ELU_Reactions'][coupe.output['ELU_Reactions']['i'] == lit]['Fanc'])
		R = Fanc*unite/1000.0*param['panLength']/param['nAppuis']
		M = Fanc*unite/1000.0*pow(param['panLength']/param['nAppuis']/2.0, 2)/2.0
		# print(Fanc, M, R/2.0*param['platine']/4.0)
		(A, Ap) = armELU(M - R/2.0*param['platine']['tirant']/4.0, 
			param['largeur'], 
			coupe.Eppm, 
			coupe.Eppm - materiaux.beton.enrobage/100.0 - encombrBar(param['diaTrans'])/1000.0 - encombrBar(diaF['max'])/2000.0, 
			materiaux.beton.fcd['FOND'],
			materiaux.arma.fyd['FOND'],
			param['EaEb']
		)
		n, HA = renfort(A)
		# coupe.ratio += n * param['panLength'] * poidsBar(HA) / param['panLength'] / coupe.Eppm / Lpan
		coupe.ratio += n * poidsBar(HA) / coupe.Eppm / Lpan
		n, HA = renfort(Ap)
		coupe.ratio += n * poidsBar(HA) / coupe.Eppm / Lpan
		print("Renfort lit ", lit, ": côté terre ", renfort(A), round(A,2), ", côté fouille ", renfort(Ap), round(Ap,2))
		# print(coupe.output['ELU_Reactions'][(coupe.output['ELU_Reactions']['i'] == lit) & (abs(coupe.output['ELU_Reactions']['Fanc']) > 0.0)])
		# print("smt", coupe.output['ELU_Reactions'][coupe.output['ELU_Reactions']['i'] == lit]['k'])
		# if coupe.output['ELU_Reactions'][coupe.output['ELU_Reactions']['i'] == lit]['k'] == 1:
		# 	tirants.append({'Fanc': Fanc})


	import collections
	tirants = collections.OrderedDict()
	butons = collections.OrderedDict()
	
	for iPhase, phase in enumerate(coupe.param['phases']):
		# iTirant = 0
		# iButon = 0
		for action in phase['Actions']['Action']:
			if action['TypeAction'] == "Tirant":
				# iTirant += 1
				if action['TypeActivation'] == "Activer":
					tirants[action['Identifiant']] = {
						"niveau": float(action['NiveauApplication']['Value']),
						"raideur": float(action['Raideur']['Value']),
						"angle": float(action['Angle']['Value']),
						"precontrainte": float(action['Precontrainte']['Value']),
						"Lutile": float(action['LongueurUtile']['Value']),
						"Ls": float(action['LongueurScellement']['Value']),
						"Ll": float(action['LongueurUtile']['Value']) - float(action['LongueurScellement']['Value'])*0.5,
						"phases": [iPhase, len(coupe.param['phases'])],
						"Fanc": dict()
					}

					# Fanc = float(coupe.output['ELU_Reactions'][(coupe.output['ELU_Reactions']['i'] == iTirant) & (coupe.output['ELU_Reactions']['iPhase'] == iPhase) & (coupe.output['ELU_Reactions']['k'] == 1)]['Fanc'])

					# tirants[action['Identifiant']]['Fanc'] = max(tirants[action['Identifiant']]['Fanc'], Fanc)

					# print(iPhase+1, action['TypeAction'], action['TypeActivation'], action['NiveauApplication']['Value'], action['Raideur']['Value'], action['Precontrainte']['Value'], action['Angle']['Value'], action['LongueurUtile']['Value'], action['LongueurScellement']['Value'], action['Identifiant'], action['GuidActionDesactive'])
				
				elif action['TypeActivation'] == "Desactiver":
					tirants[action['GuidActionDesactive']]['phases'][1] = iPhase-1
					# print(iPhase+1, action['TypeAction'], action['TypeActivation'], action['NiveauApplication']['Value'], action['Raideur']['Value'], action['Precontrainte']['Value'], action['Angle']['Value'], action['LongueurUtile']['Value'], action['LongueurScellement']['Value'], action['Identifiant'], action['GuidActionDesactive'] )
				
				
			if action['TypeAction'] == "Buton":
				# iButon += 1
				if action['TypeActivation'] == "Activer":
					butons[action['Identifiant']] = {
						"niveau": float(action['NiveauApplication']['Value']),
						"raideur": float(action['Raideur']['Value']),
						"angle": float(action['Angle']['Value']),
						"precontrainte": float(action['Precontrainte']['Value']),
						"phases": [iPhase, len(coupe.param['phases'])],
						"Fanc": dict()
					}
					# print(iPhase+1, action['TypeAction'], action['TypeActivation'], action['NiveauApplication']['Value'], action['Raideur']['Value'], action['Precontrainte']['Value'], action['Angle']['Value'], action['LongueurUtile']['Value'], action['LongueurScellement']['Value'], action['Identifiant'], action['GuidActionDesactive'])
				
				elif action['TypeActivation'] == "Desactiver":
					butons[action['GuidActionDesactive']]['phases'][1] = iPhase-1

				# print(iPhase+1, action['TypeAction'], action['TypeActivation'],action['NiveauApplication']['Value'], action['Raideur']['Value'], action['Precontrainte']['Value'], action['Angle']['Value'])
		# print(phase)
	
	from Core.Dict.getList import getList
	etats = dict()
	for etatName, etat0 in coupe.etatsLimite.items():
		etats[etatName] = getList([etat0['phases']])

	for iPhase, phase in enumerate(coupe.param['phases']):
		tiranstList = [t for t in tirants if (iPhase+1) in t['phases']]
		butonsList = [t for t in butons if (iPhase+1) in t['phases']]

		for etatName, etat0 in coupe.etatsLimite.items():
			if (iPhase+1) in getList([etat0['phases']]):
				if etatName in ['QP', 'CARA']:
					phase = coupe.output['ELS_Reactions'][coupe.output['ELS_Reactions']['iPhase'] == (iPhase+1)]
				else:
					phase = coupe.output['ELU_Reactions'][coupe.output['ELU_Reactions']['iPhase'] == (iPhase+1)]
				if len(phase) > 0:
					# print(phase)
					for i in range(len(phase)):
						if phase.iloc[i]['k'] == 1:
							print(phase.iloc[i]['i'], phase.iloc[i]['Fanc'])

		# for k in phase['k']

	# print(tirants)
	print("Niveau supérieure de la paroi :", float(coupe.param['sup']))
	print("Niveau inférieur de la paroi :", float(coupe.param['inf']))
	print("Nombre de tirants :", len(tirants))
	print("Ratio de la coupe " + coupe.name + " : " + str(-5*(coupe.ratio//-5)) + "kg/m3 (avec renforts) ", str(round(coupe.ratio,2)))
