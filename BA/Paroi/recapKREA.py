# -*- coding: utf-8 -*-


# from Charges.charge import charge
# from BA.Section.Rectangle.rectangle import rectangle
# from BA.Section.armRectangle import armRectangle

def recap(A):
	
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
