# -*- coding: utf-8 -*-

from Core.Display.displayCLI import displayCLI

from BA.Pieu.verifArmaPieu import verifArmaPieu
from BA.bar import diametreBar
from BA.Section.Cercle.cercleRepArma import cercleRepArma
from BA.Section.sectionProp import  inertieBeton, sectionBeton	
from BA.bar import diametreBar
from Pieu.pieuPortance import pieuPortance
from Pieu.pieuSolli import pieuSolli

def pieuArme(newPieu, rapport, perso, pieuParam):
	import math
	print("Pieu/pieuArme:========================================================")
	print("Pieu/pieuArme:********************  %s (armé) **********************" % newPieu.nom)
	print("Pieu/pieuArme:========================================================")			
	# * =========================================================
	# TODO: Détermination de diamètre minimale (à partir des limites dans "materiaux.json")
	
	newPieu.arma = True
	# newPieu.sectionPmini.getBarsMini(perso)
	nBars = 0
	HA = 0
	if 'nBars' in perso.keys():
		nBars = perso['nBars']
	if "HA" in perso.keys():
		HA = perso['HA']

	if nBars != 0:
		newPieu.sectionP.barLong.nBars = nBars 
		newPieu.sectionPmini.barLong.nBars = nBars 
	else:
	    # * ===============================================================
	    # TODO: Disposition minimales des armatures
		newPieu.sectionP.getBarsMini(perso)	
		newPieu.sectionPmini.getBarsMini(perso)		
	
	# * ===============================================================
	# TODO: Set armatures et répartir les armatures
	if HA != 0:
		newPieu.sectionP.barLong.diametre = HA 
		newPieu.sectionPmini.barLong.diametre = HA
	
	print("nBars = ", nBars, "HA = ", HA)
	print("newPieu.sectionP.barLong.nBars = ", newPieu.sectionP.barLong.nBars, "newPieu.sectionP.barLong.diametre = ", newPieu.sectionP.barLong.diametre)

	(newPieu.sectionP.dispo.barList, newPieu.sectionP.dispo.barTList) = cercleRepArma(newPieu.sectionP)		
	(newPieu.sectionPmini.dispo.barList, newPieu.sectionPmini.dispo.barTList) = cercleRepArma(newPieu.sectionP)	
	
	# * ===============================================================
	# TODO: Mailler la section
	newPieu.sectionP.maille = newPieu.maillage
	newPieu.sectionP.mailler()
	newPieu.sectionPmini.maille = newPieu.maillage
	newPieu.sectionPmini.mailler()

	if perso['arma']:
		Ix, Iy = inertieBeton(newPieu.sectionP.dispo)
		print("Pieu/pieuArme:§0.0 Diamètre = %.2f m (inf=%.2f, S=%.3f m², Ix = Iy=%.5f m4 (réel=%.5f )(pieu: %.5f))" \
			% (newPieu.sectionP.diametre, newPieu.inf, sectionBeton(newPieu.sectionP.dispo), Ix, \
				math.pi*pow(newPieu.sectionP.diametre/2.0,4)/4.0 , newPieu.inertie))
		print("Pieu/pieuArme:     Armatures longitudinales minimales (%dHA%d) en tête de pieu" \
			% (len(newPieu.sectionP.dispo.barList), newPieu.sectionP.dispo.barList[0].diametre))
		print("Pieu/pieuArme:     Armatures longitudinales minimales (%dHA%d) en tête de pieu" \
			% (len(newPieu.sectionPmini.dispo.barList), newPieu.sectionPmini.dispo.barList[0].diametre))
	
	# chargeList = newPieu.chargeList
	#if perso['diaMini'] & (perso['portance'] | perso['arma']) & (nBars == 0):
	if perso['diaMini'] & (perso['portance'] | perso['arma']):
		# * ===============================================================
		# TODO: Cas de pieu armé avec effort en tête
		print("Pieu/pieuArme/63", newPieu.horz['calcul'], perso['arma'])
		if newPieu.horz['calcul'] & perso['arma']:
			# chargeList = pieuSolli(newPieu, rapport, pieuParam)
			print("Pieu/pieuArme:§0.0     Calculer des sollicitations des pieux sous l'effort horizontal: ")
			# (output, eleList) = pieuSolli(newPieu, rapport, pieuParam["displayElement"])
			(output, eleList) = pieuSolli(newPieu, rapport)
			newPieu.solli = output['solliMmax']
			# print("Pieu/pieuArme/chargeList:")
			# displayCLI(newPieu.solli, [pieuParam['displayChargesTable']])
		
		# displayCLI(chargeList, [pieuParam['displayChargesTable']])
		# * =========================================================
		# TODO: Get armatures minimales
		print("Pieu/pieuArme:§0.0 Armatures longitudinales (%dHA%d) en tête de pieu" % (len(newPieu.sectionP.dispo.barList), newPieu.sectionP.dispo.barList[0].diametre))
		# while (not verifArmaPieu(newPieu.sectionP, chargeList)) & (newPieu.sectionP.barLong.diametre < newPieu.diaBarsMax['diaBars'][newPieu.diaBarsMax['diaPieu'].index(newPieu.diametre)]):
		# AVP = verifArmaPieu(newPieu.sectionP, newPieu.solli, pieuParam['displayArma'])
		AVP = verifArmaPieu(newPieu.sectionP, newPieu.solli)
		while (not AVP) & (newPieu.sectionP.barLong.diametre < newPieu.diaBarsMax['diaBars'][newPieu.diaBarsMax['diaPieu'].index(newPieu.diametre)]):

			newPieu.sectionP.barLong.diametre = diametreBar(newPieu.sectionP.barLong.diametre + 1)
			# print(AVP, newPieu.sectionP.barLong.diametre)
			(newPieu.sectionP.dispo.barList, newPieu.sectionP.dispo.barTList) = cercleRepArma(newPieu.sectionP)
			print("§1.1 Armatures longitudinales minimales (%dHA%d) en tête de pieu" % (len(newPieu.sectionP.dispo.barList), newPieu.sectionP.dispo.barList[0].diametre))
			# AVP = verifArmaPieu(newPieu.sectionP, newPieu.solli, pieuParam['displayArma'])
			AVP = verifArmaPieu(newPieu.sectionP, newPieu.solli)
			if not AVP:
				print("Pieu/pieuArme:§1.1 La section n'est pas vérifiée avec (%dHA%d) en tête de pieu" \
					% (len(newPieu.sectionP.dispo.barList), newPieu.sectionP.dispo.barList[0].diametre))
		if not AVP:
			print("Pieu/pieuArme:     La section n'est pas vérifiée avec le diamètre %.2f du pieu" % (newPieu.diametre))
		else:
			print("Pieu/pieuArme:     Le diamètre %.2f est retenu pour le pieu avec les armatures %dHA%d" \
				% (newPieu.diametre, len(newPieu.sectionP.dispo.barList), newPieu.sectionP.dispo.barList[0].diametre))

		while ((not verifArmaPieu(newPieu.sectionP, newPieu.solli)) \
			& (newPieu.diaList['diametre'].index(newPieu.diametre) < (len(newPieu.diaList['diametre'])-1) )) \
			| ((newPieu.plateforme - newPieu.inf) > newPieu.diaList['maxLength'][newPieu.diaList['diametre'].index(newPieu.diametre)]) :
			
			newPieu.getNextDia()
			# newPieu.sectionPmini.getBarsMini(perso)
			newPieu.sectionP.getBarsMini(perso)
			(newPieu.sectionP.dispo.barList, newPieu.sectionP.dispo.barTList) = cercleRepArma(newPieu.sectionP)
			newPieu.sectionPmini.getBarsMini(perso)
			(newPieu.sectionPmini.dispo.barList, newPieu.sectionPmini.dispo.barTList) = cercleRepArma(newPieu.sectionP)
			newPieu.Kqmax = 0.0
			newPieu.Kqmin = 0.0

			# * ===============================================================
			# TODO: Mailler la section
			newPieu.sectionP.maille = newPieu.maillage
			newPieu.sectionP.mailler()
			newPieu.sectionPmini.maille = newPieu.maillage
			newPieu.sectionPmini.mailler()
			print("Pieu/pieuArme:============================================")
			print("Pieu/pieuArme:§2.0 Nouveau diamètre du pieu est de %.2f avec armatures longitudinales minimales (%dHA%d) en tête:" \
				% (newPieu.sectionP.diametre, len(newPieu.sectionP.dispo.barList), newPieu.sectionP.dispo.barList[0].diametre))
			print("Pieu/pieuArme:§2.0 Nouveau diamètre du pieu est de %.2f avec armatures longitudinales minimales (%dHA%d) en tête:" \
				% (newPieu.sectionPmini.diametre, len(newPieu.sectionPmini.dispo.barList), newPieu.sectionPmini.dispo.barList[0].diametre))
			# print('maxLength :', newPieu.diaList['maxLength'][newPieu.diaList['diametre'].index(newPieu.diametre)])
			print(newPieu.inf, newPieu.tauxTravail)
			if perso['portance']:
				# * =========================================================
				# TODO: Vérifier la capacité portante
				if "inf" not in perso.keys():
					#print("smt")
					for sondage in newPieu.sondages:
					    newPieu.coucheList = rapport[sondage]
					    newPieu.getTauxTravail(newPieu.chargeList)
					print(newPieu.inf, newPieu.tauxTravail)
					if (newPieu.tauxTravail < 1.0):
					    newPieu = pieuPortance(newPieu, rapport, "up")
					else:
					    newPieu = pieuPortance(newPieu, rapport, "down")
			print(newPieu.inf, newPieu.tauxTravail)

			# * ===============================================================
			# TODO: Cas de pieu armé avec effort en tête
			if newPieu.horz['calcul'] & perso['arma']:
				# chargeList = pieuSolli(newPieu, rapport, pieuParam)
				# (output, eleList) = pieuSolli(newPieu, rapport, pieuParam["displayElement"])
				(output, eleList) = pieuSolli(newPieu, rapport)
				newPieu.solli = output['solliMmax']
				print("Pieu/pieuArme:§2.0     Recalculer des sollicitations des pieux sous l'effort horizontal: ")
				print("Pieu/pieuArme/chargeList:§2.0")
				# displayCLI(newPieu.solli, [pieuParam['displayChargesTable']])
				

			if perso['arma']:
				from Core.importJson import importJson
				# * =========================================================
				# TODO: Vérifier le béton
				newPieu.sectionP.mailler()
				if "fck_eff" not in perso.keys():
					from BA.Materiaux.beton import setClasseResistance
					newPieu.getFckEff()
					newPieu.sectionP.materiaux.beton.fck = newPieu.fck_eff
					newPieu.sectionP.materiaux.beton.fcd = newPieu.fcd_eff
					newPieu.sectionP.materiaux.beton.classeResistance = setClasseResistance(newPieu.fck)

				# # * ===============================================================
				# # TODO: Contrainte du béton
				# if "fck_eff" in perso.keys():
				# 	newPieu.fck_eff = perso['fck_eff']
				# 	newPieu.sectionP.materiaux.beton.fck = perso['fck_eff']
				# 	yc = importJson("BA/Materiaux/yc.json")
				# 	for key in yc:
				# 		newPieu.sectionP.materiaux.beton.fcd[key] = perso['fck_eff']/yc[key]
				# else:
				# 	newPieu.getFckEff()
				# 	print(newPieu.fck, newPieu.fck_eff, newPieu.fcd_eff)
				# 	newPieu.sectionP.materiaux.beton.fck = newPieu.fck_eff
				# 	newPieu.sectionP.materiaux.beton.fcd = newPieu.fcd_eff	
				# 	newPieu.sectionP.materiaux.beton.classeResistance = newPieu.sectionP.materiaux.beton.setClasseResistance(newPieu.fck)

				# * =========================================================
				# TODO: Get armatures minimales
				# print(" Armatures longitudinales (%dHA%d) en tête de pieu" % (len(newPieu.sectionP.dispo.barList), newPieu.sectionP.dispo.barList[0].diametre)).decode('utf8')
				# while (not verifArmaPieu(newPieu.sectionP, newPieu.solli, pieuParam['displayArma'])) \
				while (not verifArmaPieu(newPieu.sectionP, newPieu.solli)) \
					& (newPieu.sectionP.barLong.diametre < newPieu.diaBarsMax['diaBars'][newPieu.diaBarsMax['diaPieu'].index(newPieu.diametre)]):

					newPieu.sectionP.barLong.diametre = diametreBar(newPieu.sectionP.barLong.diametre + 1)
					(newPieu.sectionP.dispo.barList, newPieu.sectionP.dispo.barTList) = cercleRepArma(newPieu.sectionP)
					print("Pieu/pieuArme:§2.1 Armatures longitudinales (%dHA%d) en tête de pieu" % (len(newPieu.sectionP.dispo.barList), newPieu.sectionP.dispo.barList[0].diametre))
				
				# # * =========================================================
				# # TODO: Vérifier la section béton
				# Ix, Iy = inertieBeton(newPieu.sectionP.dispo)
				# print("Diamètre = %.2f m (inf=%.2f, S=%.3f m², Ix = Iy=%.5f m4 (réel=%.5f )(pieu: %.5f))" % (newPieu.sectionP.diametre, newPieu.inf, sectionBeton(newPieu.sectionP.dispo), Ix, math.pi*pow(newPieu.sectionP.diametre/2.0,4)/4.0 , newPieu.inertie))
				# print("Armatures longitudinales (%dHA%d) en tête de pieu" % (len(newPieu.sectionP.dispo.barList), newPieu.sectionP.dispo.barList[0].diametre))

			if (newPieu.diaList['diametre'].index(newPieu.diametre) >= (len(newPieu.diaList['diametre'])-1) ) \
			& ((newPieu.plateforme - newPieu.inf) >= newPieu.diaList['maxLength'][newPieu.diaList['diametre'].index(newPieu.diametre)]):
				break
	
	# displayCLI(chargeList, [pieuParam['displayChargesTable']])
	if newPieu.horz['calcul'] & perso['arma']:
		print("Pieu/pieuArme:Calcul des efforts horizontaux (dernière fois)")
		# newPieu.output = pieuSolli(newPieu, rapport, pieuParam["displayElement"])
		# (output, eleList) = pieuSolli(newPieu, rapport, pieuParam["displayElement"])
		(output, eleList) = pieuSolli(newPieu, rapport)
		newPieu.solli = output['solliMmax']
		newPieu.VRdc_min = newPieu.vmin*1000.0*math.pi*3.0/4.0*newPieu.diametre*newPieu.diametre/4.0
		# chargeList = pieuSolli(newPieu, rapport, pieuParam, True)
	
	print("Pieu/pieuArme:========================== * =============================")
	print("Pieu/pieuArme:Section finale retenue: ")
	print("Pieu/pieuArme:Diamètre = %.2f m (inf=%.2f, S=%.3f m², Ix = Iy=%.5f m4 (réel=%.5f )(pieu: %.5f))" % (newPieu.sectionP.diametre, newPieu.inf, sectionBeton(newPieu.sectionP.dispo), Ix, math.pi*pow(newPieu.sectionP.diametre/2.0,4)/4.0 , newPieu.inertie))
	print("Pieu/pieuArme:Armatures longitudinales (%dHA%d) en tête de pieu" % (len(newPieu.sectionP.dispo.barList), newPieu.sectionP.dispo.barList[0].diametre))
	# verifArmaPieu(newPieu.sectionP, newPieu.solli, pieuParam['displayArma'])
	verifArmaPieu(newPieu.sectionP, newPieu.solli)
	for i in range(len(newPieu.solli)):
		print("Pieu/pieuArme:newPieu.solli: ", newPieu.solli[i].N,  newPieu.solli[i].Mx,  newPieu.solli[i].My)
		#print("Pieu/pieuArme:newPieu.solli: ", newPieu.solli[i].output.ebMax)
	
	
	# make sur that all references returned (if not, only value set by "set" function is renewedS)
	return newPieu
