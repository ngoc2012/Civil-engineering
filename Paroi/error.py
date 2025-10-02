# -*- coding: utf-8 -*-

def getError(param, paroiName, coupeName, paramCoupe, phases):
	from tableJson import tableJson
	projetParam = tableJson(param)
	paroiParam = param['panneautage'][paroiName]
	import pathlib
	import datetime
	errors = []
	avertissements = []
	lstFile = pathlib.Path(param['panneautage'][paroiName]['rido'] + '/' + coupeName + '.LST')
	ridoFile = pathlib.Path(param['panneautage'][paroiName]['rido'] + '/' + coupeName + '.RIO')
	if (datetime.datetime.fromtimestamp(lstFile.stat().st_mtime) < datetime.datetime.fromtimestamp(ridoFile.stat().st_mtime)):
		errors.append("Fichier listing n'est pas à jour.")
		print(datetime.datetime.fromtimestamp(lstFile.stat().st_mtime))
		print(datetime.datetime.fromtimestamp(ridoFile.stat().st_mtime))
	
	from getEtats import getEtats
	etats, phasage = getEtats(paramCoupe, phases)
	kranzMini = 10.0
	for i, phase in enumerate(phases):
		kranzMini = min(kranzMini, phase['kranz'])
	for i, phase in enumerate(phases):
		if phase['kranz'] < 1.485:
			errors.append("Condition Kranz à la phase " + str(i+1) + "(" + str(phase['kranz']) + ") sur lit " + str(phase['kranzLit']) + " dépasse la limite ")
		if (kranzMini == phase['kranz']) & (phase['kranz'] > 1.65):
			avertissements.append("Kranz n'est pas optimisé, valeur mini à la phase " + str(i+1) + "(" + str(phase['kranz']) + ") sur lit " + str(phase['kranzLit']))

	deplacementLimite = 40.0
	if "deplacementLimite" in param['panneautage'][paroiName].keys():
		deplacementLimite = param['panneautage'][paroiName]["deplacementLimite"]

	deplacementEnTeteLimite = 30.0
	if "deplacementEnTeteLimite" in param['panneautage'][paroiName].keys():
		deplacementEnTeteLimite = param['panneautage'][paroiName]["deplacementEnTeteLimite"]

	for k in ["CARA", "EB", "EH"]:
		if k in etats.keys():
			if "buteeSol2" in etats[k].keys():
				if etats[k]["buteeSol2"] > 0.529:
					errors.append("Butée sols 2 à " + k + " " + str(etats[k]["buteeSol2"]) + " dépasse la limite 0.529.")

				if etats[k]["dMax"] > deplacementLimite:
					errors.append("Déplacement à " + k + " " + str(etats[k]["dMax"]) + " dépasse la limite " + str(deplacementLimite))
				
				if etats[k]["dTeteMax"] > deplacementEnTeteLimite:
					errors.append("Déplacement en tête à " + k + " " + str(etats[k]["dTeteMax"]) + " dépasse la limite " + str(deplacementEnTeteLimite))
				
				if (etats[k]["buteeSol2"] < 0.52) & (etats["FOND"]["buteeSol2"] < 0.61):
					avertissements.append("Butée sols 2 à " + k + " " + str(etats[k]["buteeSol2"]) + " n'est pas optimisée.")

				if (etats[k]["dTeteMax"] < deplacementEnTeteLimite*0.9) & (etats[k]["dMax"] < deplacementLimite*0.9):
					avertissements.append("Déplacement en tête à " + k + " " + str(etats[k]["dTeteMax"]) + "," + str(etats[k]["dMax"]) + " n'est pas optimisé." )

	if "FOND" in etats.keys():
		if "buteeSol2" in etats["FOND"].keys():
			if etats["FOND"]["buteeSol2"] > 0.673:
				errors.append("Butée sols 2 à FOND " + str(etats["FOND"]["buteeSol2"]) + " dépasse la limite 0.67.")

			if etats["FOND"]["dMax"] > deplacementLimite:
				errors.append("Déplacement à FOND " + str(etats["FOND"]["dMax"]) + " dépasse la limite " + str(deplacementLimite))
			
			if etats["FOND"]["dTeteMax"] > deplacementEnTeteLimite:
				errors.append("Déplacement en tête à FOND " + str(etats["FOND"]["dTeteMax"]) + " dépasse la limite " + str(deplacementEnTeteLimite))

	return errors, avertissements, etats

