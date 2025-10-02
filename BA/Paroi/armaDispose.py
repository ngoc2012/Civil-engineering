# -*- coding: utf-8 -*-

def getNiv(nivTxt, Lf):
	val = 0.0
	if "r" in nivTxt:
		val = eval(nivTxt.replace('r', str(Lf)))
	else:
		val = float(nivTxt)
	return val

def armaDispose(coupe, param):
	from BA.bar import bar

	# Read armatures file
	import pandas as pd
	arma = pd.read_csv(param['filename'])

	arma0 = arma[arma['Coupe'] == coupe.name]
	
	coupe.niveauAf = set()
	coupe.niveauAt = set()
	coupe.barListF = []
	coupe.barListT = []

	for i in range(len(arma0)):
		
		
		HA = float(arma0.iloc[i]['HA'])
		cote = str(arma0.iloc[i]['Cote'])
		recouvrement = param['recouvrement']['n'][param['recouvrement']['phi'].index(HA)]
		Lf = HA*recouvrement/1000.0

		nivSup = getNiv(str(arma0.iloc[i]['sup']), Lf)
		nivInf = getNiv(str(arma0.iloc[i]['inf']), Lf)

		n = float(arma0.iloc[i]['n'])
		if cote == "F":
			coupe.barListF.append(bar({
				"diametre" : HA,
				"nBars" : n,
				"start" : {"z": nivSup},
				"end" : {"z": nivInf},
				# espacement = 10.0  # cm
				# section = 0.0      # cm²
				# ratio = 1.0        # Un coefficient appliqué sur la section (répartir des barres)
				# effectif = 1.0     # Un coefficient appliqué sur la section en vérifiant la section (arrêt de barres)
				"recouvrement" : recouvrement
			}))

			coupe.niveauAf = coupe.niveauAf | {nivSup, nivSup-Lf, nivInf+Lf, nivInf}

		elif cote == "T":
			coupe.barListT.append(bar({
				"diametre" : HA,
				"nBars" : n,
				"start" : {"z": nivSup},
				"end" : {"z": nivInf},
				# espacement = 10.0  # cm
				# section = 0.0      # cm²
				# ratio = 1.0        # Un coefficient appliqué sur la section (répartir des barres)
				# effectif = 1.0     # Un coefficient appliqué sur la section en vérifiant la section (arrêt de barres)
				"recouvrement" : recouvrement
			}))

			coupe.niveauAt = coupe.niveauAt | {nivSup, nivSup-Lf, nivInf+Lf, nivInf}

	coupe.niveauAf = sorted(list(coupe.niveauAf), reverse=True)
	coupe.niveauAt = sorted(list(coupe.niveauAt), reverse=True)

	coupe.AfDispo = [0.0 for i in range(len(coupe.niveauAf))]
	coupe.AtDispo = [0.0 for i in range(len(coupe.niveauAt))]

	from BA.Paroi.getSectionEffectif import getSectionEffectif

	for j, niv in enumerate(coupe.niveauAf):
		for bar0 in coupe.barListF:
			Lf = bar0.diametre*bar0.recouvrement/1000.0
			# print(niv, bar0.start.z, bar0.end.z, Lf, getSectionEffectif(niv, bar0.start.z, bar0.end.z, Lf))
			coupe.AfDispo[j] += getSectionEffectif(niv, bar0.start.z, bar0.end.z, Lf)*bar0.nBars*3.14159265359*bar0.diametre*bar0.diametre/400.0
	
	for j, niv in enumerate(coupe.niveauAt):
		for bar0 in coupe.barListT:
			Lf = bar0.diametre*bar0.recouvrement/1000.0
			# print(niv, bar0.start.z, bar0.end.z, Lf, getSectionEffectif(niv, bar0.start.z, bar0.end.z, Lf))
			coupe.AtDispo[j] -= getSectionEffectif(niv, bar0.start.z, bar0.end.z, Lf)*bar0.nBars*3.14159265359*bar0.diametre*bar0.diametre/400.0
