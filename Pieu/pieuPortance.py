# -*- coding: utf-8 -*-

def pieuPortance(newPieu, rapport, sens):
	
	# import math
	# * =========================================================
	# TODO: Optimiser le niveau inférieur
	newPieu.tauxTravail = 0.0
	for sondage in newPieu.sondages:
		newPieu.coucheList = rapport[sondage]
		newPieu.getTauxTravail(newPieu.chargeList)
	
	# newPieu.inf = round(newPieu.inf*1000.0)/1000.0

	# print("1", newPieu.inf, newPieu.tauxTravail)
	# if (sens == "down") | (newPieu.tauxTravail > 1.0):
	if sens == "down":
		# * =========================================================
		# TODO: Optimiser le niveau inférieur
		# print(newPieu.typeFondation)
		if newPieu.typeFondation == "barrette":
			while (newPieu.tauxTravail > newPieu.tauxMax) & ((newPieu.sup - newPieu.inf) < 100.0):
				newPieu.inf -= newPieu.increment
				newPieu.tauxTravail = 0.0
				newPieu.tauxTraction = 0.0
				for sondage in newPieu.sondages:
					newPieu.coucheList = rapport[sondage]
					newPieu.getTauxTravail(newPieu.chargeList)
		else:
			#print(newPieu.diametre, newPieu.diaList['diametre'].index(newPieu.diametre), newPieu.diaList['maxLength'][newPieu.diaList['diametre'].index(newPieu.diametre)])
			while (newPieu.tauxTravail > newPieu.tauxMax) & ((newPieu.sup - newPieu.inf) < 100.0) & ((newPieu.plateforme - newPieu.inf) < (newPieu.diaList['maxLength'][newPieu.diaList['diametre'].index(newPieu.diametre)] + 1.0)):
				newPieu.inf -= newPieu.increment
				newPieu.tauxTravail = 0.0
				newPieu.tauxTraction = 0.0
				for sondage in newPieu.sondages:
					newPieu.coucheList = rapport[sondage]
					newPieu.getTauxTravail(newPieu.chargeList)

			#print("Pieu/pieuPortance/", newPieu.inf, newPieu.tauxTravail)
	else:
		while (newPieu.tauxTravail <= newPieu.tauxMax) & (newPieu.inf < newPieu.nivAncrageMini):
			newPieu.inf += newPieu.increment
			newPieu.tauxTravail = 0.0
			newPieu.tauxTraction = 0.0
			for sondage in newPieu.sondages:
				newPieu.coucheList = rapport[sondage]
				newPieu.getTauxTravail(newPieu.chargeList)
			
			#print(newPieu.inf, newPieu.tauxTravail)

		if newPieu.inf < newPieu.nivAncrageMini:
			newPieu.inf -= newPieu.increment
		
	newPieu.getAncrage()
	#print("newPieu.getAncrage()", newPieu.inf)
	# * =========================================================
	# TODO: Recalculer le taux de travail
	newPieu.tauxTravail = 0.0
	newPieu.tauxTraction = 0.0
	for sondage in newPieu.sondages:
		newPieu.coucheList = rapport[sondage]
		newPieu.getTauxTravail(newPieu.chargeList)
	
	newPieu.getLf()

	# newPieu.inf = round(newPieu.inf*1000.0)/1000.0
	return newPieu
