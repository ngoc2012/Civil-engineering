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

def calculArmaRIDO(projetParam, paramCoupe, coupeName, paramLST, etats, coupeRIDOsolli):

	from BA.bar import encombrBar
	from BA.Section.armELU import armELU
	from BA.Section.armELS import armELS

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
	from BA.Materiaux.beton import beton
	from BA.Section.Rectangle.rectangle import getAmin
	beton0 = beton(projetParam['materiaux']['beton'])
	Amin = getAmin(100.0, paramLST['param']['Eppm']*100.0, beton0.fctm, projetParam['materiaux']['arma']['fyk'], projetParam['materiaux']['norme'])
	
	print("Contrainte béton fcd à FOND : ", coupe['fckEff']['fcd']['FOND'])
	print("Armatures minimale :", round(Amin,2))

	from BA.Paroi.armaDisposeDict import armaDispose
	arma = armaDispose(coupeName, projetParam['armaDipose'])
	# print(arma)
	
	from Core.Dict.getList import txt2List
	etatsLimite = dict()
	# for etatName in ['CARA', 'FOND', 'ACC']:
	# 	if paramCoupe[etatName] != 0:
	# 		etatsLimite[etatName] = txt2List(paramCoupe[etatName])

	paramCoupe['diaTrans'] = 8
	paramCoupe['EaEb'] = 15.0	# Eq 6.4.1.4 NF P 94-282

	# from BA.armaSection import verif
	# from BA.Paroi.getSectionEffectif import getSectionEffectif

	for etatName, etat in etats.items():
		if etatName in paramCoupe.keys():
			etat['niveau'] = coupeRIDOsolli[etatName]['niveau']
			etat['outputT'] = []
			etat['Af'] = []
			etat['At'] = []
			etat['Amin'] = Amin
			for i, niveau in enumerate(coupeRIDOsolli[etatName]['niveau']):

				etat['Af'].append(0.0)
				etat['At'].append(0.0)

				diaF = diabarList(niveau, arma['barListF'])
				diaT = diabarList(niveau, arma['barListT'])

				cote = ""
				# Moment minimal: armatures côté fouille
				if (-coupeRIDOsolli[etatName]['MminDecale'][i]*unite) > 0.1:
					if etatName in ["FOND", "ACC"]:
						(A, Ap) = armELU(-coupeRIDOsolli[etatName]['MminDecale'][i]*unite/1000.0, 
							1.0, 
							paramLST['param']['Eppm'], 
							paramLST['param']['Eppm'] - projetParam['materiaux']['beton']['enrobage']/100.0 - encombrBar(paramCoupe['diaTrans'])/1000.0 - encombrBar(diaF['max'])/2000.0, 
							coupe['fckEff']['fcd'][etatName], 
							projetParam['materiaux']['arma']['fyd'][etatName],
							paramCoupe['EaEb']
						)
					
					if etatName in ["CARA", "QP", "FREQ"]:
						(A, Ap) = armELS(-coupeRIDOsolli[etatName]['MminDecale'][i]*unite/1000.0,
							1.0, 
							paramLST['param']['Eppm'], 
							paramLST['param']['Eppm'] - projetParam['materiaux']['beton']['enrobage']/100.0 - encombrBar(paramCoupe['diaTrans'])/1000.0 - encombrBar(diaF['max'])/2000.0, 
							0.6*coupe['fckEff']['fck'], 
							# saDTU(diametre, fck, fe=500.0, aggressive = False, niveau = "EB", printTAB = False)
							# diametre: diametre minimal de la bar
							saDTU(diaF['min'], coupe['fckEff']['fck'], projetParam['materiaux']['arma']['fyk'], aggressive = False, niveau = "EB", printTAB = False),
							paramCoupe['EaEb']
						)
					
					etat['Af'][i] = max(etat['Af'][i], A)
					etat['At'][i] = min(etat['At'][i], -Ap)

				# Moment maximal: armatures côté terre
				if (coupeRIDOsolli[etatName]['MmaxDecale'][i]*unite) > 0.1:
					if etatName in ["FOND", "ACC"]:
						# (A, Ap) = armELU(etat0.MmaxDecale[i]*unite/1000.0, 
						# 	1.0, 
						# 	paramLST['param']['Eppm'], 
						# 	paramLST['param']['Eppm'] - projetParam['materiaux']['beton']['enrobage']/100.0 - encombrBar(paramCoupe['diaTrans'])/1000.0 - encombrBar(diaT['max'])/2000.0, 
						# 	materiaux.beton.fcd[etatName], 
						# 	materiaux.arma.fyd[etatName],
						# 	paramCoupe['EaEb']
						# )
						(A, Ap) = armELU(coupeRIDOsolli[etatName]['MmaxDecale'][i]*unite/1000.0, 
							1.0, 
							paramLST['param']['Eppm'], 
							paramLST['param']['Eppm'] - projetParam['materiaux']['beton']['enrobage']/100.0 - encombrBar(paramCoupe['diaTrans'])/1000.0 - encombrBar(diaT['max'])/2000.0, 
							coupe['fckEff']['fcd'][etatName], 
							projetParam['materiaux']['arma']['fyd'][etatName],
							paramCoupe['EaEb']
						)
					
					if etatName in ["CARA", "QP", "FREQ"]:
						# (A, Ap) = armELS(etat0.MmaxDecale[i]*unite/1000.0,
						# 	1.0, 
						# 	paramLST['param']['Eppm'], 
						# 	paramLST['param']['Eppm'] - projetParam['materiaux']['beton']['enrobage']/100.0 - encombrBar(paramCoupe['diaTrans'])/1000.0 - encombrBar(diaT['max'])/2000.0, 
						# 	0.6*fck_eff, 
						# 	saDTU(diaT['min'], fck_eff, materiaux.arma.fyk, aggressive = False, niveau = "EB", printTAB = False),
						# 	paramCoupe['EaEb']
						# )
						(A, Ap) = armELS(coupeRIDOsolli[etatName]['MmaxDecale'][i]*unite/1000.0,
							1.0, 
							paramLST['param']['Eppm'], 
							paramLST['param']['Eppm'] - projetParam['materiaux']['beton']['enrobage']/100.0 - encombrBar(paramCoupe['diaTrans'])/1000.0 - encombrBar(diaT['max'])/2000.0, 
							0.6*coupe['fckEff']['fck'], 
							# saDTU(diametre, fck, fe=500.0, aggressive = False, niveau = "EB", printTAB = False)
							# diametre: diametre minimal de la bar
							saDTU(diaF['min'], coupe['fckEff']['fck'], projetParam['materiaux']['arma']['fyk'], aggressive = False, niveau = "EB", printTAB = False),
							paramCoupe['EaEb']
						)
					
					etat['At'][i] = min(etat['At'][i], -A)
					etat['Af'][i] = max(etat['Af'][i], Ap)
				
				# 123
				# getSectionEffectif(niv, coupe.section.dispo.barList)
			

				# nNiv = 0
				# diaTmax = 0.0
				# diaFmax = 0.0
				# nappe = getNappe(coupe.param, nNiv)
				
				# for bar in coupe.section.dispo.barList:
				# 	if bar.effectif > 0.0:
				# 		nNiv += 1
				# 		if bar.start.y < 0:
				# 			# Armatures côté fouille:
				# 			diaFmax = max(diaFmax, bar.diametre)
				# 		else:
				# 			# Armatures côté terre:
				# 			diaTmax = max(diaTmax, bar.diametre)
				
				# if nNiv == 0:
				# 	print ("Il n'y pas d'armatures pour ce niveau : " + str(niv)).decode('utf-8')
				# 	raise SystemExit(0)

				# # ===========================================================================
				# # Vérification armatures côté terre (M positif)
				# etat['outputT'].append(verif(coupe.section, charge({
				# 	'etat': etatName,       				# Etats limites: "QP", "CARA", "FOND", "ACC"
				# 	'approche': "COMP",         			# "COMP", "TRACTION"
				# 	'Mx' : -etat0.MmaxDecale[i]*unite,		# "kNm"
				# 	'My' : 0.0,                 			# "kNm"
				# 	'N' : 0.0,                  			# "kN"
				# })))
				
				# # print (etat0.name, round(etat0.MmaxDecale[i]*unite*0.82, 2), etat0.outputT[len(etat0.outputT)-1].faMax)

				# # Calcul section d'armatures nécessaire
				# # Contrainte d'armatures à ELS suivant DTU
				# if coupe.section.materiaux.norme == 'DTU':
				# 	saELS = saDTU(diaTmax, coupe.section.materiaux.arma.fck, coupe.section.materiaux.arma.fyk, coupe.section.materiaux.beton.aggressive, nappe, printTAB = False)
				# 	coupe.section.materiaux.arma.fyd['CARA'] = saELS
				# 	coupe.section.materiaux.arma.fyd['FREQ'] = saELS
				# 	coupe.section.materiaux.arma.fyd['QP'] = saELS

				# SaX, SapX = armRectangle(coupe.section, charge({
				# 	'etat': etat0.name,       				# Etats limites: "QP", "CARA", "FOND", "ACC"
				# 	'approche': "COMP",         			# "COMP", "TRACTION"
				# 	'Mx' : etat0.MmaxDecale[i]*unite,		# "kNm"
				# 	'My' : 0.0,                 			# "kNm"
				# 	'N' : 0.0,                  			# "kN"
				# }), barTransEncomb/10.0 + encombrBar(diaFmax)/10.0)
				# # print("============")
				# At = SaX
				# Af = SapX
				# # print (Af, At, SaX, SapX, etat0.MmaxDecale[i]*unite)
				# # Calcul d'ouvertures des fissures (à faire)

				# # ===========================================================================
				# # Vérification armatures côté fouille (M négatif)
				# etat0.outputF.append(verif(coupe.section, charge({
				# 	'etat': etat0.name,       				# Etats limites: "QP", "CARA", "FOND", "ACC"
				# 	'approche': "COMP",         			# "COMP", "TRACTION"
				# 	'Mx' : -etat0.MminDecale[i]*unite,		# "kNm"
				# 	'My' : 0.0,                 			# "kNm"
				# 	'N' : 0.0,                  			# "kN"
				# })))

				# # Calcul section d'armatures nécessaire
				# # Contrainte d'armatures à ELS suivant DTU
				# if coupe.section.materiaux.norme == 'DTU':
				# 	saELS = saDTU(diaFmax, coupe.section.materiaux.arma.fck, coupe.section.materiaux.arma.fyk, coupe.section.materiaux.beton.aggressive, nappe, printTAB = False)
				# 	coupe.section.materiaux.arma.fyd['CARA'] = saELS
				# 	coupe.section.materiaux.arma.fyd['FREQ'] = saELS
				# 	coupe.section.materiaux.arma.fyd['QP'] = saELS

				# SaX, SapX = armRectangle(coupe.section, charge({
				# 	'etat': etat0.name,       				# Etats limites: "QP", "CARA", "FOND", "ACC"
				# 	'approche': "COMP",         			# "COMP", "TRACTION"
				# 	'Mx' : -etat0.MminDecale[i]*unite,		# "kNm"
				# 	'My' : 0.0,                 			# "kNm"
				# 	'N' : 0.0,                  			# "kN"
				# }), barTransEncomb/10.0 + encombrBar(diaFmax)/10.0)

				# # print (Af, At, SaX, SapX, abs(-etat0.MminDecale[i]*unite))
				# Af = max(Af, SaX)
				# At = max(At, SapX)
				# # print (Af, At, SaX, SapX)

				# etat0.Af.append(Af)
				# etat0.At.append(At)
				
				# Calcul d'ouvertures des fissures (à faire)
	
	return etats
	"""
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
		coupe['ratio'] += nBars0/bar['nBars']*getPoids(bar)*paramCoupe['nCage']/paramCoupe['panLength']/Lpan/paramLST['param']['Eppm']
		nBars = max(nBars, nBars0)
		# print(Lpan, bar.diametre, bar['nBars'], bar.getPoids(), nBars0/bar['nBars'], bar.getPoids(), paramCoupe['nCage'], paramCoupe['panLength'], Lpan, paramLST['param']['Eppm'])
		
	# print("Ratio de la coupe " + coupe.name + " : " + str(round(coupe['ratio'],2)) + "kg/m3 (bars seuls)")

	# ======================================================================
	# Poids des cadres:
	# Cadre extérieur:
	LcadreExt = 2*paramLST['param']['Eppm'] - 2*2*projetParam['materiaux']['beton']['enrobage']/100.0 + 2*(paramCoupe['panLength'] - (paramCoupe['nCage']-1)*0.2 - 0.55)/paramCoupe['nCage'] + paramCoupe['nCage']*2*0.1

	coupe['ratio'] += paramCoupe['nCage'] * LcadreExt * poidsBar(paramCoupe['diaTrans']) / (paramCoupe['espTrans']/100.0) / paramCoupe['panLength'] / paramLST['param']['Eppm']
		
	# Cadre intérieur:
	# Nombre de cadres
	nCadres2, nCadres3 = cadreInt(nBars)

	# Espacement 
	longCadreExt = (paramCoupe['panLength'] - (paramCoupe['nCage']-1)*0.2 - 0.55)/paramCoupe['nCage']
	esp = longCadreExt/nBars

	Lcadre2 = 2.0*((encombrBar(max(diaF['max'], diaT['max'])) + encombrBar(paramCoupe['diaTransInt']))/1000.0 + esp + paramLST['param']['Eppm'] - 2*projetParam['materiaux']['beton']['enrobage']/100.0 + 0.1)
	Lcadre3 = 2.0*((encombrBar(max(diaF['max'], diaT['max'])) + encombrBar(paramCoupe['diaTransInt']))/1000.0 + 2*esp + paramLST['param']['Eppm'] - 2*projetParam['materiaux']['beton']['enrobage']/100.0 + 0.1)

	coupe['ratio'] += nCadres2 * Lcadre2 * poidsBar(paramCoupe['diaTransInt']) / (paramCoupe['espTrans']/100.0) / paramCoupe['panLength'] / paramLST['param']['Eppm']
	coupe['ratio'] += nCadres3 * Lcadre3 * poidsBar(paramCoupe['diaTransInt']) / (paramCoupe['espTrans']/100.0) / paramCoupe['panLength'] / paramLST['param']['Eppm']

	# print(nBars, esp, LcadreExt, nCadres2, Lcadre2, nCadres3, Lcadre3)
	# print("Ratio de la coupe " + coupe['name'] + " : " + str(round(coupe['ratio'],2)) + "kg/m3 (avec cadres)")
	
	print("Ratio de la coupe " + coupe['nom'] + " : " + str(-5*(coupe['ratio']//-5)) + "kg/m3 (sans renfort) ", str(round(coupe['ratio'],2)))
	# ======================================================================
	# Poids des renfort de la poutre lierne:
	"""
	

	"""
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
				1.0, 
				paramLST['param']['Eppm'], 
				paramLST['param']['Eppm'] - projetParam['materiaux']['beton']['enrobage']/100.0 - encombrBar(paramCoupe['diaTrans'])/1000.0 - encombrBar(diaF['max'])/2000.0, 
				coupe['fckEff']['fcd']['FOND'],
				projetParam['materiaux']['arma']['fyd']['FOND'],
				paramCoupe['EaEb']
			)
							
			n, HA = renfort(A)
			# coupe['ratio'] += n * paramCoupe['panLength'] * poidsBar(HA) / paramCoupe['panLength'] / paramLST['param']['Eppm'] / Lpan
			coupe['ratio'] += n * poidsBar(HA) / paramLST['param']['Eppm'] / Lpan
			n, HA = renfort(Ap)
			coupe['ratio'] += n * poidsBar(HA) / paramLST['param']['Eppm'] / Lpan
			print("Renfort lit ", appui['lit'], ": , effort: ", appui['FELU']*unite, " kN, côté terre ", renfort(A), round(A,2), ", côté fouille ", renfort(Ap), round(Ap,2))
			# print(coupe['resultats']['ELU_Reactions'][(coupe['resultats']['ELU_Reactions']['i'] == lit) & (abs(coupe['resultats']['ELU_Reactions']['Fanc']) > 0.0)])
			# print("smt", coupe['resultats']['ELU_Reactions'][coupe['resultats']['ELU_Reactions']['i'] == lit]['k'])
			# if coupe['resultats']['ELU_Reactions'][coupe['resultats']['ELU_Reactions']['i'] == lit]['k'] == 1:
			# 	tirants.append({'Fanc': Fanc})


	print("Niveau supérieure de la paroi :", float(coupe['K4P']['sup']))
	print("Niveau inférieur de la paroi :", float(coupe['K4P']['inf']))
	print("Ratio de la coupe " + coupe['nom'] + " : " + str(-5*(coupe['ratio']//-5)) + "kg/m3 (avec renforts) ", str(round(coupe['ratio'],2)))
	"""

def calculArmaRIDOenT(projetParam, paramCoupe, coupeName, paramLST, etats, coupeRIDOsolli):

	from BA.bar import encombrBar
	from BA.Section.armELU import armELU
	from BA.Section.armELS import armELS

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
	from BA.Materiaux.beton import beton
	from BA.Section.Rectangle.rectangle import getAmin
	beton0 = beton(projetParam['materiaux']['beton'])
	Amin = getAmin(100.0, paramLST['param']['Eppm']*100.0, beton0.fctm, projetParam['materiaux']['arma']['fyk'], projetParam['materiaux']['norme'])
	
	print("Contrainte béton fcd à FOND : ", coupe['fckEff']['fcd']['FOND'])
	print("Armatures minimale :", round(Amin,2))

	from BA.Paroi.armaDisposeDict import armaDispose
	arma = armaDispose(coupeName, projetParam['armaDipose'])
	# print(arma)
	
	from Core.Dict.getList import txt2List
	etatsLimite = dict()
	# for etatName in ['CARA', 'FOND', 'ACC']:
	# 	if paramCoupe[etatName] != 0:
	# 		etatsLimite[etatName] = txt2List(paramCoupe[etatName])

	paramCoupe['diaTrans'] = 8
	paramCoupe['EaEb'] = 15.0	# Eq 6.4.1.4 NF P 94-282

	# from BA.armaSection import verif
	# from BA.Paroi.getSectionEffectif import getSectionEffectif

	for etatName, etat in etats.items():
		if etatName in paramCoupe.keys():
			etat['niveau'] = coupeRIDOsolli[etatName]['niveau']
			etat['outputT'] = []
			etat['Af'] = []
			etat['At'] = []
			etat['Amin'] = Amin
			for i, niveau in enumerate(coupeRIDOsolli[etatName]['niveau']):

				etat['Af'].append(0.0)
				etat['At'].append(0.0)

				diaF = diabarList(niveau, arma['barListF'])
				diaT = diabarList(niveau, arma['barListT'])

				cote = ""
				# Moment minimal: armatures côté fouille
				if (-coupeRIDOsolli[etatName]['MminDecale'][i]*unite) > 0.1:
					if etatName in ["FOND", "ACC"]:
						(A, Ap) = armELU(-coupeRIDOsolli[etatName]['MminDecale'][i]*unite/1000.0, 
							1.0, 
							paramLST['param']['Eppm'], 
							paramLST['param']['Eppm'] - projetParam['materiaux']['beton']['enrobage']/100.0 - encombrBar(paramCoupe['diaTrans'])/1000.0 - encombrBar(diaF['max'])/2000.0, 
							coupe['fckEff']['fcd'][etatName], 
							projetParam['materiaux']['arma']['fyd'][etatName],
							paramCoupe['EaEb']
						)
					
					if etatName in ["CARA", "QP", "FREQ"]:
						(A, Ap) = armELS(-coupeRIDOsolli[etatName]['MminDecale'][i]*unite/1000.0,
							1.0, 
							paramLST['param']['Eppm'], 
							paramLST['param']['Eppm'] - projetParam['materiaux']['beton']['enrobage']/100.0 - encombrBar(paramCoupe['diaTrans'])/1000.0 - encombrBar(diaF['max'])/2000.0, 
							0.6*coupe['fckEff']['fck'], 
							# saDTU(diametre, fck, fe=500.0, aggressive = False, niveau = "EB", printTAB = False)
							# diametre: diametre minimal de la bar
							saDTU(diaF['min'], coupe['fckEff']['fck'], projetParam['materiaux']['arma']['fyk'], aggressive = False, niveau = "EB", printTAB = False),
							paramCoupe['EaEb']
						)
					
					etat['Af'][i] = max(etat['Af'][i], A)
					etat['At'][i] = min(etat['At'][i], -Ap)

				# Moment maximal: armatures côté terre
				if (coupeRIDOsolli[etatName]['MmaxDecale'][i]*unite) > 0.1:
					if etatName in ["FOND", "ACC"]:
						# (A, Ap) = armELU(etat0.MmaxDecale[i]*unite/1000.0, 
						# 	1.0, 
						# 	paramLST['param']['Eppm'], 
						# 	paramLST['param']['Eppm'] - projetParam['materiaux']['beton']['enrobage']/100.0 - encombrBar(paramCoupe['diaTrans'])/1000.0 - encombrBar(diaT['max'])/2000.0, 
						# 	materiaux.beton.fcd[etatName], 
						# 	materiaux.arma.fyd[etatName],
						# 	paramCoupe['EaEb']
						# )
						(A, Ap) = armELU(coupeRIDOsolli[etatName]['MmaxDecale'][i]*unite/1000.0, 
							1.0, 
							paramLST['param']['Eppm'], 
							paramLST['param']['Eppm'] - projetParam['materiaux']['beton']['enrobage']/100.0 - encombrBar(paramCoupe['diaTrans'])/1000.0 - encombrBar(diaT['max'])/2000.0, 
							coupe['fckEff']['fcd'][etatName], 
							projetParam['materiaux']['arma']['fyd'][etatName],
							paramCoupe['EaEb']
						)
					
					if etatName in ["CARA", "QP", "FREQ"]:
						# (A, Ap) = armELS(etat0.MmaxDecale[i]*unite/1000.0,
						# 	1.0, 
						# 	paramLST['param']['Eppm'], 
						# 	paramLST['param']['Eppm'] - projetParam['materiaux']['beton']['enrobage']/100.0 - encombrBar(paramCoupe['diaTrans'])/1000.0 - encombrBar(diaT['max'])/2000.0, 
						# 	0.6*fck_eff, 
						# 	saDTU(diaT['min'], fck_eff, materiaux.arma.fyk, aggressive = False, niveau = "EB", printTAB = False),
						# 	paramCoupe['EaEb']
						# )
						(A, Ap) = armELS(coupeRIDOsolli[etatName]['MmaxDecale'][i]*unite/1000.0,
							1.0, 
							paramLST['param']['Eppm'], 
							paramLST['param']['Eppm'] - projetParam['materiaux']['beton']['enrobage']/100.0 - encombrBar(paramCoupe['diaTrans'])/1000.0 - encombrBar(diaT['max'])/2000.0, 
							0.6*coupe['fckEff']['fck'], 
							# saDTU(diametre, fck, fe=500.0, aggressive = False, niveau = "EB", printTAB = False)
							# diametre: diametre minimal de la bar
							saDTU(diaF['min'], coupe['fckEff']['fck'], projetParam['materiaux']['arma']['fyk'], aggressive = False, niveau = "EB", printTAB = False),
							paramCoupe['EaEb']
						)
					
					etat['At'][i] = min(etat['At'][i], -A)
					etat['Af'][i] = max(etat['Af'][i], Ap)
				
				# 123
				# getSectionEffectif(niv, coupe.section.dispo.barList)
			

				# nNiv = 0
				# diaTmax = 0.0
				# diaFmax = 0.0
				# nappe = getNappe(coupe.param, nNiv)
				
				# for bar in coupe.section.dispo.barList:
				# 	if bar.effectif > 0.0:
				# 		nNiv += 1
				# 		if bar.start.y < 0:
				# 			# Armatures côté fouille:
				# 			diaFmax = max(diaFmax, bar.diametre)
				# 		else:
				# 			# Armatures côté terre:
				# 			diaTmax = max(diaTmax, bar.diametre)
				
				# if nNiv == 0:
				# 	print ("Il n'y pas d'armatures pour ce niveau : " + str(niv)).decode('utf-8')
				# 	raise SystemExit(0)

				# # ===========================================================================
				# # Vérification armatures côté terre (M positif)
				# etat['outputT'].append(verif(coupe.section, charge({
				# 	'etat': etatName,       				# Etats limites: "QP", "CARA", "FOND", "ACC"
				# 	'approche': "COMP",         			# "COMP", "TRACTION"
				# 	'Mx' : -etat0.MmaxDecale[i]*unite,		# "kNm"
				# 	'My' : 0.0,                 			# "kNm"
				# 	'N' : 0.0,                  			# "kN"
				# })))
				
				# # print (etat0.name, round(etat0.MmaxDecale[i]*unite*0.82, 2), etat0.outputT[len(etat0.outputT)-1].faMax)

				# # Calcul section d'armatures nécessaire
				# # Contrainte d'armatures à ELS suivant DTU
				# if coupe.section.materiaux.norme == 'DTU':
				# 	saELS = saDTU(diaTmax, coupe.section.materiaux.arma.fck, coupe.section.materiaux.arma.fyk, coupe.section.materiaux.beton.aggressive, nappe, printTAB = False)
				# 	coupe.section.materiaux.arma.fyd['CARA'] = saELS
				# 	coupe.section.materiaux.arma.fyd['FREQ'] = saELS
				# 	coupe.section.materiaux.arma.fyd['QP'] = saELS

				# SaX, SapX = armRectangle(coupe.section, charge({
				# 	'etat': etat0.name,       				# Etats limites: "QP", "CARA", "FOND", "ACC"
				# 	'approche': "COMP",         			# "COMP", "TRACTION"
				# 	'Mx' : etat0.MmaxDecale[i]*unite,		# "kNm"
				# 	'My' : 0.0,                 			# "kNm"
				# 	'N' : 0.0,                  			# "kN"
				# }), barTransEncomb/10.0 + encombrBar(diaFmax)/10.0)
				# # print("============")
				# At = SaX
				# Af = SapX
				# # print (Af, At, SaX, SapX, etat0.MmaxDecale[i]*unite)
				# # Calcul d'ouvertures des fissures (à faire)

				# # ===========================================================================
				# # Vérification armatures côté fouille (M négatif)
				# etat0.outputF.append(verif(coupe.section, charge({
				# 	'etat': etat0.name,       				# Etats limites: "QP", "CARA", "FOND", "ACC"
				# 	'approche': "COMP",         			# "COMP", "TRACTION"
				# 	'Mx' : -etat0.MminDecale[i]*unite,		# "kNm"
				# 	'My' : 0.0,                 			# "kNm"
				# 	'N' : 0.0,                  			# "kN"
				# })))

				# # Calcul section d'armatures nécessaire
				# # Contrainte d'armatures à ELS suivant DTU
				# if coupe.section.materiaux.norme == 'DTU':
				# 	saELS = saDTU(diaFmax, coupe.section.materiaux.arma.fck, coupe.section.materiaux.arma.fyk, coupe.section.materiaux.beton.aggressive, nappe, printTAB = False)
				# 	coupe.section.materiaux.arma.fyd['CARA'] = saELS
				# 	coupe.section.materiaux.arma.fyd['FREQ'] = saELS
				# 	coupe.section.materiaux.arma.fyd['QP'] = saELS

				# SaX, SapX = armRectangle(coupe.section, charge({
				# 	'etat': etat0.name,       				# Etats limites: "QP", "CARA", "FOND", "ACC"
				# 	'approche': "COMP",         			# "COMP", "TRACTION"
				# 	'Mx' : -etat0.MminDecale[i]*unite,		# "kNm"
				# 	'My' : 0.0,                 			# "kNm"
				# 	'N' : 0.0,                  			# "kN"
				# }), barTransEncomb/10.0 + encombrBar(diaFmax)/10.0)

				# # print (Af, At, SaX, SapX, abs(-etat0.MminDecale[i]*unite))
				# Af = max(Af, SaX)
				# At = max(At, SapX)
				# # print (Af, At, SaX, SapX)

				# etat0.Af.append(Af)
				# etat0.At.append(At)
				
				# Calcul d'ouvertures des fissures (à faire)
	
	return etats
	"""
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
		coupe['ratio'] += nBars0/bar['nBars']*getPoids(bar)*paramCoupe['nCage']/paramCoupe['panLength']/Lpan/paramLST['param']['Eppm']
		nBars = max(nBars, nBars0)
		# print(Lpan, bar.diametre, bar['nBars'], bar.getPoids(), nBars0/bar['nBars'], bar.getPoids(), paramCoupe['nCage'], paramCoupe['panLength'], Lpan, paramLST['param']['Eppm'])
		
	# print("Ratio de la coupe " + coupe.name + " : " + str(round(coupe['ratio'],2)) + "kg/m3 (bars seuls)")

	# ======================================================================
	# Poids des cadres:
	# Cadre extérieur:
	LcadreExt = 2*paramLST['param']['Eppm'] - 2*2*projetParam['materiaux']['beton']['enrobage']/100.0 + 2*(paramCoupe['panLength'] - (paramCoupe['nCage']-1)*0.2 - 0.55)/paramCoupe['nCage'] + paramCoupe['nCage']*2*0.1

	coupe['ratio'] += paramCoupe['nCage'] * LcadreExt * poidsBar(paramCoupe['diaTrans']) / (paramCoupe['espTrans']/100.0) / paramCoupe['panLength'] / paramLST['param']['Eppm']
		
	# Cadre intérieur:
	# Nombre de cadres
	nCadres2, nCadres3 = cadreInt(nBars)

	# Espacement 
	longCadreExt = (paramCoupe['panLength'] - (paramCoupe['nCage']-1)*0.2 - 0.55)/paramCoupe['nCage']
	esp = longCadreExt/nBars

	Lcadre2 = 2.0*((encombrBar(max(diaF['max'], diaT['max'])) + encombrBar(paramCoupe['diaTransInt']))/1000.0 + esp + paramLST['param']['Eppm'] - 2*projetParam['materiaux']['beton']['enrobage']/100.0 + 0.1)
	Lcadre3 = 2.0*((encombrBar(max(diaF['max'], diaT['max'])) + encombrBar(paramCoupe['diaTransInt']))/1000.0 + 2*esp + paramLST['param']['Eppm'] - 2*projetParam['materiaux']['beton']['enrobage']/100.0 + 0.1)

	coupe['ratio'] += nCadres2 * Lcadre2 * poidsBar(paramCoupe['diaTransInt']) / (paramCoupe['espTrans']/100.0) / paramCoupe['panLength'] / paramLST['param']['Eppm']
	coupe['ratio'] += nCadres3 * Lcadre3 * poidsBar(paramCoupe['diaTransInt']) / (paramCoupe['espTrans']/100.0) / paramCoupe['panLength'] / paramLST['param']['Eppm']

	# print(nBars, esp, LcadreExt, nCadres2, Lcadre2, nCadres3, Lcadre3)
	# print("Ratio de la coupe " + coupe['name'] + " : " + str(round(coupe['ratio'],2)) + "kg/m3 (avec cadres)")
	
	print("Ratio de la coupe " + coupe['nom'] + " : " + str(-5*(coupe['ratio']//-5)) + "kg/m3 (sans renfort) ", str(round(coupe['ratio'],2)))
	# ======================================================================
	# Poids des renfort de la poutre lierne:
	"""
	

	"""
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
				1.0, 
				paramLST['param']['Eppm'], 
				paramLST['param']['Eppm'] - projetParam['materiaux']['beton']['enrobage']/100.0 - encombrBar(paramCoupe['diaTrans'])/1000.0 - encombrBar(diaF['max'])/2000.0, 
				coupe['fckEff']['fcd']['FOND'],
				projetParam['materiaux']['arma']['fyd']['FOND'],
				paramCoupe['EaEb']
			)
							
			n, HA = renfort(A)
			# coupe['ratio'] += n * paramCoupe['panLength'] * poidsBar(HA) / paramCoupe['panLength'] / paramLST['param']['Eppm'] / Lpan
			coupe['ratio'] += n * poidsBar(HA) / paramLST['param']['Eppm'] / Lpan
			n, HA = renfort(Ap)
			coupe['ratio'] += n * poidsBar(HA) / paramLST['param']['Eppm'] / Lpan
			print("Renfort lit ", appui['lit'], ": , effort: ", appui['FELU']*unite, " kN, côté terre ", renfort(A), round(A,2), ", côté fouille ", renfort(Ap), round(Ap,2))
			# print(coupe['resultats']['ELU_Reactions'][(coupe['resultats']['ELU_Reactions']['i'] == lit) & (abs(coupe['resultats']['ELU_Reactions']['Fanc']) > 0.0)])
			# print("smt", coupe['resultats']['ELU_Reactions'][coupe['resultats']['ELU_Reactions']['i'] == lit]['k'])
			# if coupe['resultats']['ELU_Reactions'][coupe['resultats']['ELU_Reactions']['i'] == lit]['k'] == 1:
			# 	tirants.append({'Fanc': Fanc})


	print("Niveau supérieure de la paroi :", float(coupe['K4P']['sup']))
	print("Niveau inférieur de la paroi :", float(coupe['K4P']['inf']))
	print("Ratio de la coupe " + coupe['nom'] + " : " + str(-5*(coupe['ratio']//-5)) + "kg/m3 (avec renforts) ", str(round(coupe['ratio'],2)))
	"""