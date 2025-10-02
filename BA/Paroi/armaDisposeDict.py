# -*- coding: utf-8 -*-

def getNiv(nivTxt, Lf):
	val = 0.0
	if "r" in nivTxt:
		val = eval(nivTxt.replace('r', str(Lf)))
	else:
		val = float(nivTxt)
	return val

def armaDispose(coupeName, param):
	from BA.bar import bar

	output = dict()

	# Read armatures file
	# import pandas as pd
	# arma = pd.read_csv(param['filename'])

	from readCsv import readCsvList
	armaList = [a for a in readCsvList(param['filename'], startLine=2) if a['Coupe'] == coupeName]
	
	output['niveauAf'] = set()
	output['niveauAt'] = set()
	output['barListF'] = []
	output['barListT'] = []

	for arma in armaList:
		
		
		# HA = float(arma0.iloc[i]['HA'])
		# cote = str(arma0.iloc[i]['Cote'])
		recouvrement = param['recouvrement']['n'][param['recouvrement']['phi'].index(arma['HA'])]
		Lf = arma['HA']*recouvrement/1000.0

		# nivSup = getNiv(str(arma0.iloc[i]['sup']), Lf)
		# nivInf = getNiv(str(arma0.iloc[i]['inf']), Lf)

		# n = float(arma0.iloc[i]['n'])
		if arma['Cote'] == "F":
			output['barListF'].append({
				"diametre" : arma['HA'],
				"nBars" : arma['n'],
				"start" : {"z": arma['Sup']},
				"end" : {"z": arma['Inf']},
				# espacement = 10.0  # cm
				# section = 0.0      # cm²
				# ratio = 1.0        # Un coefficient appliqué sur la section (répartir des barres)
				# effectif = 1.0     # Un coefficient appliqué sur la section en vérifiant la section (arrêt de barres)
				"recouvrement" : recouvrement
			})

			output['niveauAf'] = output['niveauAf'] | {arma['Sup'], arma['Sup']-Lf, arma['Inf']+Lf, arma['Inf']}

		elif arma['Cote'] == "T":
			output['barListT'].append({
				"diametre" : arma['HA'],
				"nBars" : arma['n'],
				"start" : {"z": arma['Sup']},
				"end" : {"z": arma['Inf']},
				# espacement = 10.0  # cm
				# section = 0.0      # cm²
				# ratio = 1.0        # Un coefficient appliqué sur la section (répartir des barres)
				# effectif = 1.0     # Un coefficient appliqué sur la section en vérifiant la section (arrêt de barres)
				"recouvrement" : recouvrement
			})

			output['niveauAt'] = output['niveauAt'] | {arma['Sup'], arma['Sup']-Lf, arma['Inf']+Lf, arma['Inf']}

	output['niveauAf'] = sorted(list(output['niveauAf']), reverse=True)
	output['niveauAt'] = sorted(list(output['niveauAt']), reverse=True)

	output['AfDispo'] = [0.0 for i in range(len(output['niveauAf']))]
	output['AtDispo'] = [0.0 for i in range(len(output['niveauAt']))]

	from BA.Paroi.getSectionEffectif import getSectionEffectif

	for j, niv in enumerate(output['niveauAf']):
		for bar0 in output['barListF']:
			Lf = bar0['diametre']*bar0['recouvrement']/1000.0
			# print(niv, bar0.start.z, bar0.end.z, Lf, getSectionEffectif(niv, bar0.start.z, bar0.end.z, Lf))
			output['AfDispo'][j] += getSectionEffectif(niv, bar0['start']['z'], bar0['end']['z'], Lf)*bar0['nBars']*3.14159265359*bar0['diametre']*bar0['diametre']/400.0
	
	for j, niv in enumerate(output['niveauAt']):
		for bar0 in output['barListT']:
			Lf = bar0['diametre']*bar0['recouvrement']/1000.0
			# print(niv, bar0.start.z, bar0.end.z, Lf, getSectionEffectif(niv, bar0.start.z, bar0.end.z, Lf))
			output['AtDispo'][j] -= getSectionEffectif(niv, bar0['start']['z'], bar0['end']['z'], Lf)*bar0['nBars']*3.14159265359*bar0['diametre']*bar0['diametre']/400.0
	
	return output
