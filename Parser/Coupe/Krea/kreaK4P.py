# -*- coding: utf-8 -*-

def kreaK4P(paramCoupe, filename):
	import json
	import xmltodict
	with open(filename, "r") as f:
	    contents = f.read()
	    fileKrea = xmltodict.parse(contents)
	    
	outputList = {
	    'version': 'Project/ProgramVersion',
	    'TN': 'Project/DonneesProjet1/CouchesSol/Soil/0/NiveauToitCouche/Value',
	    'sup': 'Project/DonneesProjet1/ProprietesEcran/CoteTeteEcran/Value',
	    'inf': 'Project/DonneesProjet1/ProprietesEcran/Sections/SectionEcran/CoteSection/Value',
		'EI': 'Project/DonneesProjet1/ProprietesEcran/Sections/SectionEcran/ProduitInertieSection/Value',
		'nappe': 'Project/DonneesProjet1/NiveauPhreatique/Value',
	    'temp': 'Project/LastCalculation',
	    'phasesKREA': 'Project/DonneesProjet1/Phasage/Phases/Phase',
	    'couchesKREA': 'Project/DonneesProjet1/CouchesSol/Soil',
		# 'actionsKREA': 'Project/DonneesProjet1/Phasage/Phases/Phase/Actions/Action',
	}

	from Core.Dict.objKeyList import objKeyList
		
	output = dict()
	for key in outputList:
	    output[key] = objKeyList(fileKrea, outputList[key])

	# =========================== Couches de sols ==========================
	output['couches'] = []
	for i, couche in enumerate(output['couchesKREA']):
		# print(couche['Nom'], couche['NiveauToitCouche']['Value'])
		output['couches'].append({
			'nom': couche['Nom'],
			'sup': float(couche['NiveauToitCouche']['Value']),
			'gamma': float(couche['PoidsVolumiqueHumide']['Value']),
			'gammaD': float(couche['PoidsVolumiqueDejauge']['Value']),
			'alpha': float(couche['AngleFrottement']['Value']),
			'c': float(couche['Cohesion']['Value']),
			'OP': float(couche['ObliquiteContraintePoussee']['Value']),
			'OB': float(couche['ObliquiteContrainteButee']['Value']),
		})
		if i > 0:
			output['couches'][-2]['inf'] = output['couches'][-1]['sup']
	
	# output['couches'][-1]['inf'] = float(output['couches'][-1]['sup']) - 5.0
	output['couches'][-1]['inf'] = min(float(output['couches'][-1]['sup']) - 5.0, paramCoupe['AIpm'] - 2.0)
	
	# print(output['couches'])
	# for i, action in enumerate(K4P['actionsKREA']):
	# print(output['phasesKREA'][0])

	# =========================== Appuis ==========================
	output['tirants'] = []
	nLit = 0
	for phase in output['phasesKREA']:

		actionList = phase['Actions']['Action']
		if not isinstance(phase['Actions']['Action'], list):
			actionList = [phase['Actions']['Action']]

		for action in actionList:
			if 'TypeAction' in action.keys():
				if action['TypeAction'] == 'Tirant':
					if action['TypeActivation'] == 'Activer':
						nLit += 1
						output['tirants'].append({
							'lit': nLit,
							'type': 'tirant',
							'cote': action['CoteApplication'],
							'dalle': False,
							'niveau': float(action['NiveauApplication']['Value']),
							'K': float(action['Raideur']['Value']),
							'pre': float(action['Precontrainte']['Value']),
							'angle': float(action['Angle']['Value']),
							'Lu': float(action['LongueurUtile']['Value']),
							'Ls': float(action['LongueurScellement']['Value']),
							'FELS': 0.0, 
							'FELU': 0.0
						})

	output['butons'] = []
	nLit = 0
	from Core.Dict.getList import txt2List

	for phase in output['phasesKREA']:
		actionList = phase['Actions']['Action']
		if not isinstance(phase['Actions']['Action'], list):
			actionList = [phase['Actions']['Action']]

		for action in actionList:
			if 'TypeAction' in action.keys():
				if action['TypeAction'] == 'Buton':
					if action['TypeActivation'] == 'Activer':
						nLit += 1
						
						output['butons'].append({
							'lit': nLit,
							'type': 'buton',
							'cote': action['CoteApplication'],
							'dalle': True,
							'niveau': float(action['NiveauApplication']['Value']),
							'K': float(action['Raideur']['Value']),
							'pre': float(action['Precontrainte']['Value']),
							'angle': float(action['Angle']['Value']),
							'Lu': 0.0,
							'Ls': 0.0,
							'FELS': 0.0, 
							'FELU': 0.0
						})

						if nLit in txt2List(paramCoupe['litButons']):
							output['butons'][-1]['dalle'] = False

	# ========================= Réactions des appuis =====================
	import pandas as pd
	ELS_Reactions = pd.read_csv(paramCoupe['folder'] + '/' + paramCoupe['nom'] + "/02-KR_ELS_Reactions.txt",
    names=["iPhase", "k", "i", "Fanc", "Manc"],
    delim_whitespace=True,
    index_col = None)
	
	for index, row in ELS_Reactions.iterrows():
		appuis = output['tirants']
		if row['k'] == 2:
			appuis = output['butons']
		appui = appuis[int(row['i'])-1]
		appui['FELS'] = max(appui['FELS'], round(float(row['Fanc']),1))


	ELU_Reactions = pd.read_csv(paramCoupe['folder'] + '/' + paramCoupe['nom'] + "/04-KR_ELU_Reactions.txt",
		names=["iPhase", "k", "i", "Fanc", "Manc"],
		delim_whitespace=True,
		index_col = None)
	
	for index, row in ELU_Reactions.iterrows():
		appuis = output['tirants']
		if row['k'] == 2:
			appuis = output['butons']
		appui = appuis[int(row['i'])-1]
		appui['FELU'] = max(appui['FELU'], round(float(row['Fanc']),1))

	# ========================= Excavations =====================
	output['excavation'] = []
	for phase in output['phasesKREA']:
		actionList = phase['Actions']['Action']
		if not isinstance(phase['Actions']['Action'], list):
			actionList = [phase['Actions']['Action']]

		for action in actionList:
			if 'TypeAction' in action.keys():
				if action['TypeAction'] == 'ExcavationEau':
					output['excavation'].append({
						'niveau': float(action['NiveauExcavation']['Value']),
						'risberme': False,
						'cote': action['CoteApplication']
					})
					if action['optionTalusRisberme']['IsActif'] == 'true':
						output['excavation'][-1]['risberme'] = True
						# zTete
						# zBase
						# aDistanceTete
						# bDistanceBase

	# ========================= Charges =====================
	output['charges'] = []
	for phase in output['phasesKREA']:
		actionList = phase['Actions']['Action']
		if not isinstance(phase['Actions']['Action'], list):
			actionList = [phase['Actions']['Action']]

		for action in actionList:
			if 'TypeAction' in action.keys():
				if action['TypeAction'] == 'SurchargeCaquotPhasage':
					output['charges'].append({
						'type': 'Caquot',
						'niveau': float(action['NiveauApplication']['Value']),
						'cote': action['CoteApplication'],
						'F': float(action['ValeurSurcharge']['Value']),
					})
				elif action['TypeAction'] == 'SurchargeBoussinesq':
					output['charges'].append({
						'type': 'Boussinesq',
						'niveau': float(action['NiveauApplication']['Value']),
						'cote': action['CoteApplication'],
						'F': float(action['ValeurSurcharge']['Value']),
						'd': float(action['DistanceEcran']['Value']),
						'L': float(action['LargeurApplication']['Value']),
					})
	return output
