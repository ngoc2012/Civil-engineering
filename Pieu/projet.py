# -*- coding: utf-8 -*-

def projetPieu(donnees, pieuParam, dispo, idList):
	from Charges.charge import charge
	from BA.Pieu.verifArmaPieu import verifArmaPieu
	# # * ========================== PROJET ===========================
	# # TODO: Import data
	from Core.importJson import importJson

	if donnees != None:
		for key in donnees.keys():
			if type(pieuParam[key]) is list:
				pieuParam[key] += donnees[key]
			else:
				pieuParam[key] = donnees[key]

	pieuPerso = pieuParam['pieuPerso']
	# * =========================================================
	# TODO: Paramètres de base de pieu
	# 	"diametre": 0.62,   # Diamètre minimal
	# * =========================================================
	# TODO: Sols
	# from Parser.CSV.rapportCSV import rapportCSV
	# rapportJson = rapportCSV(pieuParam['coucheList'])

	# from Geotech.couche import couche
	# from Geotech.couche import getInfCouche

	# * =========================================================
	# TODO: Paramètres de matériaux de base
	from BA.Materiaux.materiaux import BAmat

	from Core.Display.displayCLI import displayCLI
	from BA.Pieu.sectionPieu import sectionPieu
	from Core.Dict.setParam import setParam
	from Charges.charge import charge
	from Pieu.pieuCirc import pieuCirc
	from Pieu.barrette import barrette
	from Pieu.pieuPortance import pieuPortance
	from Pieu.pieuSolli import pieuSolli
	
	from readCsv import readCsvList
	from Geotech.couche import couche
	from Geotech.couche import getInfCouche

	pieuList = []

	for id0 in idList:

		rapport = dict()
		
		lesTypeSols = ["argile-limons",   "sable-grave", "craie", "marnes-et-calcaire-marneux","roche-alteree-et-fragmentee"]

		if 'coucheListFolder' in pieuParam.keys():
			from os import listdir
			from os.path import isfile, join
			onlyfiles = [f for f in listdir(pieuParam['coucheListFolder']) if isfile(join(pieuParam['coucheListFolder'], f))]
			for f in onlyfiles:
				#print(f)
				f0 = f.split('.')
				sondage = f0[0]
				if f0[-1] == "csv":
				    rapport[sondage] = []
				    for coucheParam in readCsvList(pieuParam['coucheListFolder'] + '/' + f, startLine=3):
				        coucheParam['typeSol'] = lesTypeSols[coucheParam['typeSol']-1]
				        coucheParam['ancrage'] = coucheParam['ancrage'] != 0
				        # print(coucheParam)
				        couche1 = couche(coucheParam)
				        rapport[sondage].append(couche1)
				    getInfCouche(rapport[sondage])

		else:
			for sondage in pieuParam['coucheList'].keys():
			    rapport[sondage] = []
			    for coucheParam in readCsvList(pieuParam['coucheList'][sondage], startLine=3):
			        coucheParam['typeSol'] = lesTypeSols[coucheParam['typeSol']-1]
			        coucheParam['ancrage'] = coucheParam['ancrage'] != 0
			        # print(coucheParam)
			        couche1 = couche(coucheParam)
			        rapport[sondage].append(couche1)
			    getInfCouche(rapport[sondage])

		#print(rapport.keys())
		# * =========================================================
		# TODO: Création d'un nouveau pieu
		#print(pieuPerso[0])
		#print(pieuPerso[1])
		#print(id0)
		perso = setParam("id", id0, pieuPerso)
		#print(perso)
		if perso['typeFondation'] == "barrette":
			newPieu = barrette(perso)
			# print(perso)
		else:
			newPieu = pieuCirc(perso)
			# print("projet perso[nappe]", perso["nappe"])

		newPieu.id = id0+1
		if ('nom' in perso.keys()):
			newPieu.nom = perso['nom']
		
		# newPieu.nBars = perso["nBars"]
		# newPieu.HA = perso["HA"]

		print("nBars = ", newPieu.nBars, ", HA = ", newPieu.HA, ", diaMini = ", newPieu.diaMini)
		# newPieu.sectionP.materiaux = materiaux => meme materiaux par tout
		newPieu.sectionP.materiaux = BAmat(pieuParam['materiaux'])

		# Set newPieu.fck with value (not reference)
		if 'fck' in pieuParam['materiaux']['beton']:
			newPieu.fck = pieuParam['materiaux']['beton']['fck']

		print("Pieu/projet/projetPieu:Calcul du pieu : {}".format(newPieu.nom))
		# * =========================================================
		# TODO: Charges en tête
		chargeList = []

		for c0 in perso['charges']:
			# charge0 = charge(c0)
			chargeList.append(charge(c0))
			# print(c0)
			# print("Pieu/projet/projetPieu:", c0['pos'], chargeList[-1].pos.z)

		newPieu.chargeList = chargeList
		
		# * =========================================================
		# TODO: Recalculer les paramètres de sols
		if 'sondagesList' in perso.keys():
			newPieu.sondages = perso["sondagesList"].split("-")

		# print("projet ", newPieu.sondages)
		newPieu.rapport = rapport
		for sondage in newPieu.sondages:
			newPieu.coucheList = rapport[sondage]
			for c in newPieu.coucheList:
				c.getParam(newPieu)
			# print(newPieu.categorie, newPieu.coucheList[2].qs)
			# if pieuParam["displaySols"]['show']:
			# 	displayCLI(newPieu.coucheList, [pieuParam["displaySols"]])
		
		# * =========================================================
		# TODO: Vérifier la capacité portante
		print(newPieu.inf, newPieu.nivAncrageMini, newPieu.diaList['maxLength'], newPieu.diaList['diametre'])
		if perso['portance']:
			newPieu.inf = newPieu.nivAncrageMini
			print("================== Pieu portance ================")
			newPieu = pieuPortance(newPieu, rapport, "down")

		# print("projet.py", newPieu.sup, newPieu.inf, newPieu.tauxTravail)

		# print("2", newPieu.section, newPieu.perimetre)
		# "BPF", "BPR", "BE", "BM", "BAF", "BAO",
		if perso['typeFondation'] in ["FS", "FB", "FTP", "FTR", "FSR", "FBR", "PU", "FTC", "FTCD", "VM", "VT", "3TER", "barrette"]:
			# * ===============================================================
			# TODO: Contrainte du béton
			if "fck_eff" in perso.keys():
				newPieu.fck_eff = perso['fck_eff']
				newPieu.sectionP.materiaux.beton.fck = perso['fck_eff']
				yc = importJson("BA/Materiaux/yc.json")
				for key in yc:
					newPieu.sectionP.materiaux.beton.fcd[key] = perso['fck_eff']/yc[key]
			else:
				newPieu.getFckEff()
				# print(newPieu.fck, newPieu.fck_eff, newPieu.fcd_eff)
				# print(newPieu.fck_eff)
				from BA.Materiaux.beton import setClasseResistance
				newPieu.sectionP.materiaux.beton.fck = newPieu.fck_eff
				newPieu.sectionP.materiaux.beton.fcd = newPieu.fcd_eff
				newPieu.sectionP.materiaux.beton.classeResistance = setClasseResistance(newPieu.fck)
				newPieu.sectionP.materiaux.beton.vmin = newPieu.vmin

				# print( newPieu.sectionP.materiaux.beton.fcd, newPieu.fcd_eff)
			
			# * ===============================================================
			# TODO: Cas de pieu non armé
			if not perso['arma']:
				from Pieu.pieuNonArme import pieuNonArme
				newPieu = pieuNonArme(newPieu, rapport, perso)

			# * ===============================================================
			# TODO: Cas de pieu armé sans effort horizontal
			if perso['arma']:
				from Pieu.pieuArme import pieuArme
				newPieu = pieuArme(newPieu, rapport, perso, pieuParam)
		
		if perso['arma']:
			# (newPieu.output, newPieu.eleList) = pieuSolli(newPieu, rapport, pieuParam["displayElement"])
			(newPieu.output, newPieu.eleList) = pieuSolli(newPieu, rapport)
		# print("11", [newPieu.eleList[i].etatSup.M for i in range(len(newPieu.eleList))])

		if perso['typeFondation'] in ["HB", "HBi", "PP", "PIGU", "MIGU", "PIRS", "MIRS"]:
			from Core.verif import verifLim

			if newPieu.sectionMetal['opti']:
				while (not verifLim(newPieu, newPieu.sectionMetal['limMat'])) & \
					(newPieu.sectionMetal['epList'].index(newPieu.sectionMetal['ep']) < (len(newPieu.sectionMetal['epList'])-1)):
					# La prochaine épaisseur
					newPieu.sectionMetal['ep'] = newPieu.sectionMetal['epList'][newPieu.sectionMetal['epList'].index(newPieu.sectionMetal['ep']) + 1]
					print("Pieu/projet/projetPieu:Nouvelle épaisseur du tube intérieur: %.2f" % newPieu.sectionMetal['ep'])
					newPieu.setDiametre(newPieu.diametre)
					(newPieu.output, newPieu.eleList) = pieuSolli(newPieu, rapport, pieuParam["displayElement"])
			
			if newPieu.sectionMetal['beche']:
				if newPieu.sectionMetalBeche['opti']:
					while (not verifLim(newPieu, newPieu.sectionMetalBeche['limMat'])) & \
						(newPieu.sectionMetalBeche['epList'].index(newPieu.sectionMetalBeche['ep']) < (len(newPieu.sectionMetalBeche['epList'])-1)):
						# La prochaine épaisseur
						newPieu.sectionMetalBeche['ep'] = newPieu.sectionMetalBeche['epList'][newPieu.sectionMetalBeche['epList'].index(newPieu.sectionMetalBeche['ep']) + 1]
						print("Pieu/projet/projetPieu:Nouvelle épaisseur de bêche: %.2f" % newPieu.sectionMetalBeche['ep'])
						newPieu.setDiametre(newPieu.diametre)
						(newPieu.output, newPieu.eleList) = pieuSolli(newPieu, rapport, pieuParam["displayElement"])
		
		# print("taux: ", newPieu.inf, newPieu.tauxTravail)
		# ????? a voir Recalculer la portance
		# if perso['portance']:
		# 	print("Recalculer la portance")
		# 	# newPieu.inf = newPieu.nivAncrageMini
		# 	newPieu = pieuPortance(newPieu, rapport, "down")
		newPieu.getTauxTravail(newPieu.chargeList)
		newPieu.getLf()

		# if ((newPieu.supEff - newPieu.inf) > 25.0) & (perso['typeFondation'] in ["FS", "FB", "FSR", "FBR", "PU", "barrette"]):
		# 	print("Attention, longueur de frottement des pieux (type " + perso['typeFondation'] + ") " + str(newPieu.supEff - newPieu.inf) + " est supérieure à 25m", )
			
		# print("taux: ", newPieu.tauxTravail)

		if newPieu.Rta['calcul']:
			print('RTA')
			# print(newPieu.eleList)
			newPieu.getRta(newPieu.eleList, newPieu.diametre*0.5)

		# for charge0 in newPieu.chargeList:
		# 	print({ "N": charge0.N,  "Mx": charge0.Mx,  "Fx": charge0.Fx, "etat": charge0.etat, "approche": charge0.approche, "pos": {"z": charge0.pos.z}})
		
		# folder = projetVerDir + "/"
		niveauContrainteZero = 1.0
		for etat in ['FOND', 'CARA', 'QP', 'ACC']:
			if etat in newPieu.output:
				
				newPieu.output[etat]['niveauContrainteZero'] = 1.0
				if len(newPieu.output[etat]['z']) > 0:
					
					listZ = list(newPieu.output[etat]['z'])
					
					listZ = sorted(listZ, reverse=True)
					newPieu.output[etat]['z'] = listZ
					newPieu.output[etat]['PmaxList'] = [newPieu.output[etat]['PmaxList'][i] for i in listZ]
					newPieu.output[etat]['PminList'] = [newPieu.output[etat]['PminList'][i] for i in listZ]
					newPieu.output[etat]['DmaxList'] = [newPieu.output[etat]['DmaxList'][i] for i in listZ]
					newPieu.output[etat]['DminList'] = [newPieu.output[etat]['DminList'][i] for i in listZ]
					newPieu.output[etat]['MmaxList'] = [newPieu.output[etat]['MmaxList'][i] for i in listZ]
					newPieu.output[etat]['MminList'] = [newPieu.output[etat]['MminList'][i] for i in listZ]
					newPieu.output[etat]['VmaxList'] = [newPieu.output[etat]['VmaxList'][i] for i in listZ]
					newPieu.output[etat]['VminList'] = [newPieu.output[etat]['VminList'][i] for i in listZ]

					"""
					newPieu.output[etat]['sbNonArmeMin'] = [newPieu.output[etat]['sbNonArmeMin'][i] for i in listZ]
					# print(etat, 'sbNonArmeMin :', newPieu.output[etat]['sbNonArmeMin'])
					# print(etat, 'MmaxList :', newPieu.output[etat]['MmaxList'])
					index = [i for i in range(len(newPieu.output[etat]['sbNonArmeMin'])) if newPieu.output[etat]['sbNonArmeMin'][i] < 0]
					if len(index) > 0:
						i = max(index)
					else:
						i = 0
					
					# i = 0
					# if len(newPieu.output[etat]['sbNonArmeMin']) > 0:
					# 	while newPieu.output[etat]['sbNonArmeMin'][i] < -0.01:
					# 		i += 1
					# 		if i > (len(newPieu.output[etat]['sbNonArmeMin'])-1):
					# 			i -= 1
					# 			break
						
					newPieu.output[etat]['niveauContrainteZero'] = max(newPieu.sup - newPieu.output[etat]['z'][i], 1.0) + 1.0
					print("Pieu/projet/projetPieu:", i, etat, newPieu.nom, newPieu.output[etat]['niveauContrainteZero'], newPieu.output[etat]['z'][i], max(newPieu.output[etat]['DmaxList']), min(newPieu.output[etat]['DminList']))
					niveauContrainteZero = max(newPieu.output[etat]['niveauContrainteZero'], niveauContrainteZero)
					"""

					# Niveau moment < 1.0:
					# Enveloppe de moments
					tolerence = 1.0
					def momentNul(M, tolerence):
						if M[-1] > tolerence:
							return len(M) - 1
						indexList = [i for i in range(len(M)) if M[i] > tolerence]
						if len(indexList) > 0:
							return max(indexList)
						else:
							return 0
						# i = M.index(max(M))
						# while (i < (len(M) - 1)) & (M[i] > tolerence):
						# 	i += 1
						# return i
					
					niveauContrainteZero = max(niveauContrainteZero, max(
						newPieu.sup - listZ[momentNul(newPieu.output[etat]['MmaxList'], tolerence)] + 1.0,
						newPieu.sup - listZ[momentNul(newPieu.output[etat]['MminList'], tolerence)] + 1.0,
						1.0) + 1.0)

					txt = ""
					filename = str(newPieu.nom) + etat + '.csv'
					txt += "Niveau,Dmax,Dmin,Mmax,Mmin,Vmax,Vmin,Pmax,Pmin\n"
					for i, niveau in enumerate(listZ):
						txt += ','.join([str(round(niveau,3)), 
							str(round(newPieu.output[etat]['DmaxList'][i],3)),
							str(round(newPieu.output[etat]['DminList'][i],3)),
							str(round(newPieu.output[etat]['MmaxList'][i],1)),
							str(round(newPieu.output[etat]['MminList'][i],1)),
							str(round(newPieu.output[etat]['VmaxList'][i],1)),
							str(round(newPieu.output[etat]['VminList'][i],1)),
							str(round(newPieu.output[etat]['PmaxList'][i],1)),
							str(round(newPieu.output[etat]['PminList'][i],1))
							]) + '\n'
							
					# ==============================================================
					# Write cas de charge to csv
					# with open(folder + filename, "w") as f:
					# 	f.write(txt)
		if not perso['arma']:
			if "Lcagemini" in perso.keys():
				if newPieu.typeFondation != "barrette":
					newPieu.Lcage = perso['Lcagemini']
					poidsCageSup = newPieu.sectionP.barLong.nBars*3.14159*pow(newPieu.sectionP.barLong.diametre, 2)/4.0*0.00785*newPieu.Lcage
					Lcercle = 3.14159*(newPieu.diametre - 2*0.01) + 50.0*8.0/1000.0
					poidsCercles = Lcercle*3.14159*pow(8.0, 2)/4.0*0.00785*(newPieu.Lcage/0.2)
					newPieu.ratio = 1.05*(poidsCageSup + poidsCercles)/(3.14159*newPieu.diametre*newPieu.diametre/4.0*newPieu.Lcage)
					newPieu.ratio = round(newPieu.ratio)
		else:
			# newPieu.Lcage = newPieu.sup - newPieu.inf
			# newPieu.Lcage = min(max(niveauContrainteZero, newPieu.sup - newPieu.nivAncrageMini), newPieu.sup - newPieu.inf)
			newPieu.Lcage = niveauContrainteZero
			if "Lcagemini" in perso.keys():
				newPieu.Lcage = min(max(perso['Lcagemini'], niveauContrainteZero), newPieu.sup - newPieu.inf)
			
			poidsCageSup = newPieu.sectionP.barLong.nBars*3.14159*pow(newPieu.sectionP.barLong.diametre, 2)/4.0*0.00785*newPieu.Lcage
			Lcercle = 3.14159*(newPieu.diametre - 2*0.01) + 50.0*8.0/1000.0
			poidsCercles = Lcercle*3.14159*pow(8.0, 2)/4.0*0.00785*(newPieu.Lcage/0.2)
			newPieu.ratio = 1.05*(poidsCageSup + poidsCercles)/(3.14159*newPieu.diametre*newPieu.diametre/4.0*newPieu.Lcage)
			newPieu.ratio = round(newPieu.ratio)
		
		if "seisme" in perso.keys():
			# print("seisme", perso['seisme'])
			if perso['seisme']:
				newPieu.Lcage = newPieu.sup - newPieu.inf
				# print(newPieu.nom , "Lcage =", newPieu.Lcage, newPieu.sup, newPieu.inf)

				if newPieu.sectionP.dispo.barList[0].diametre > newPieu.sectionPmini.dispo.barList[0].diametre:
					print("Calculer longueur d'armatures renforcées en tête: ")
					# output, eleList = pieuSolli(newPieu, rapport, pieuParam["displayElement"])
					output, eleList = pieuSolli(newPieu, rapport)

					ratios = []
					niveauCageSup = []
					newPieu.sectionPmini.materiaux = newPieu.sectionP.materiaux

					bars = [5.0, 6.0, 8.0, 10.0, 12.0, 14.0, 16.0, 20.0, 25.0, 32.0, 40.0]
					for ibar in range(bars.index(newPieu.sectionPmini.dispo.barList[0].diametre),  bars.index(newPieu.sectionP.dispo.barList[0].diametre)):
						
						for i in range(len(newPieu.sectionPmini.dispo.barList)):
							newPieu.sectionPmini.dispo.barList[i].diametre = bars[ibar]

						niveauCageSup.append({'diametre': bars[ibar], 'niveau': newPieu.sup+0.0})
						for solli in output['solli']:
							for sondage in solli['sondages'].keys():
								verif = False
								niveaux = [ele.etatSup.niveau for ele in solli['sondages'][sondage]]
								i = -1
								while (solli['sondages'][sondage][i].etatSup.niveau > output[solli['etat']]['zMmax']) & (i < (len(solli['sondages'][sondage]) - 1)):
									i += 1
								# i = niveaux.index(output[solli['etat']]['zMmax'])
								while (i < (len(solli['sondages'][sondage]) - 1)) & (not verif):
									i += 1
									verif = verifArmaPieu(newPieu.sectionPmini, [charge({
										"N": solli['N'],  "Mx": solli['sondages'][sondage][i].etatSup.M,  "Fx": solli['sondages'][sondage][i].etatSup.V, "etat": solli['etat'], "approche": solli['approche']
									})])
									# if not verif:
									# 	print({"niveau": solli['sondages'][sondage][i].etatSup.niveau, "N": solli['N'],  "Mx": solli['sondages'][sondage][i].etatSup.M,  "Fx": solli['sondages'][sondage][i].etatSup.V, "etat": solli['etat'], "approche": solli['approche']})
										# print
								
								niveauCageSup[-1]['niveau'] = min(niveauCageSup[-1]['niveau'], solli['sondages'][sondage][i].etatSup.niveau)
						
						# ===========================================================================================
						# Ratio 81/373
						# ratios.append(1.2*1.05*len(newPieu.sectionP.dispo.barList)*3.14159*pow(newPieu.sectionP.dispo.barList[0].diametre, 2)/4.0*0.00785/(3.14159*newPieu.diametre*newPieu.diametre/4.0))
						LcageSup = (newPieu.sup - niveauCageSup[-1]['niveau']) + 0.9*newPieu.diametre + 50.0*newPieu.sectionP.dispo.barList[0].diametre/1000.0
						poidsCageSup = len(newPieu.sectionP.dispo.barList)*3.14159*pow(newPieu.sectionP.dispo.barList[0].diametre, 2)/4.0*0.00785*LcageSup

						LcageInf = newPieu.Lcage - LcageSup + 50.0*newPieu.sectionPmini.dispo.barList[0].diametre/1000.0
						poidsCageInf = len(newPieu.sectionPmini.dispo.barList)*3.14159*pow(newPieu.sectionPmini.dispo.barList[0].diametre, 2)/4.0*0.00785*LcageInf

						Lcercle = 3.14159*(newPieu.diametre - 2*0.01) + 50.0*8.0/1000.0
						poidsCercles = Lcercle*3.14159*pow(8.0, 2)/4.0*0.00785*(newPieu.Lcage/0.2)
						ratios.append(1.05*(poidsCageSup + poidsCageInf + poidsCercles)/(3.14159*newPieu.diametre*newPieu.diametre/4.0*newPieu.Lcage))

						# print({"LcageSup": LcageSup, "poidsCageSup": poidsCageSup, "LcageInf": LcageInf, "poidsCageInf": poidsCageInf, "Lcercle": Lcercle, "poidsCercles": poidsCercles})

					# print("Pieu/projet:Diamètre du pieu est de %.2f avec armatures longitudinales minimales (%dHA%d) en tête:" \
					# 	% (newPieu.sectionPmini.diametre, len(newPieu.sectionPmini.dispo.barList), newPieu.sectionPmini.dispo.barList[0].diametre))
					# newPieu.ratio = "|".join([str(round(r*100.0)/100.0) for r in ratios])
					newPieu.ratio = min(ratios)
					newPieu.niveauCageSup = '|'.join([str(n['diametre']) + ',' + str(n['niveau']) for n in niveauCageSup])
					# print("niveauCage: ", niveauCage)
				# 	for etat in output.keys():
				# 		for niveau in output[etat].keys:
				# 			next
					# (output, eleList) = pieuSolli(newPieu, rapport, pieuParam["displayElement"])
					# print("Pieu/pieuArme:     Armatures longitudinales minimales (%dHA%d) en tête de pieu" \
					# % (len(newPieu.sectionPmini.dispo.barList), newPieu.sectionPmini.dispo.barList[0].diametre))
		# print(newPieu.sectionPmini.materiaux.limMat)		
		pieuList.append(newPieu)

	table = None
	# from Core.Display.displayCLI import displayCLI
	# displayCLI(pieuList, [pieuParam['displayResults']])
	
	

	return pieuList
