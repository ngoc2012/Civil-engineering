# -*- coding: utf-8 -*-

def metre(param, paroiName, output, data):
	from tableJson import tableJson
	projetParam = tableJson(param)
	paroiParam = param['panneautage'][paroiName]
	if paroiParam['metre']:
		recap = []
		recapL = []
		coupeNames = []
		coupeNamesL = []
		for coupeName in output['coupes'].keys():
			if coupeName not in ['butonList', 'projetParam']:
				if output['coupes'][coupeName]['type'] == "PMP":
					recap0 = output['coupes'][coupeName]['recap']['GENERAL']
					# print(recap0)
					nPanneaux = len(set([pan['label'] for pan in data['panneaux'] if pan['coupe'] == coupeName]))
					# print(set([pan['id0'] for pan in data['panneaux'] if pan['coupe'] == coupeName]))
					newRecap = {
						"Epaisseur": recap0['Epaisseur(m)'],
						"Déplacement maximal": output['coupes'][coupeName]['etats']['FOND']['dMax'],
						"Déplacement en tête": output['coupes'][coupeName]['etats']['FOND']['dTeteMax'],
						"Linéaire Murette Guide": recap0['LpanTotal(m)'],
						"Nombre de Panneaux": nPanneaux,
						"Arase Supérieure Plateforme de Travail": recap0['Plateforme'],
						"Arase Supérieure Paroi Moulée": recap0['ASpm'],
						"Arase inférieure Paroi Moulée (mécanique)": recap0['AIpm'],
						"Arase inférieure Paroi Moulée (hydraulique)": recap0['AIpmH'],
						"Niveau Fond de Fouille": recap0['FF'],
						"Surface de Forage": recap0['Surface(m2)'],
						"Volume de béton Théorique": recap0['VolumeBeton(m3)'],
						"Volume de Déblais Théorique": recap0['Volume(m3)'],
						"Ratio D'acier": recap0['Ratio(kg/m3)'],
						"Tonnage d'acier": recap0['Acier(t)'],
						}
					for i in range(5):
						newRecap["Nbre de Torons Lit "+ str(i+1)] = 0.0
						newRecap["Nombre de Tirants Lit "+ str(i+1)] = 0.0
						newRecap["Longueur Libre Lit "+ str(i+1)] = 0.0
						newRecap["Longueur Scellée Lit "+ str(i+1)] = 0.0
					
					recap.append(newRecap)

					for i, tir in enumerate(output['coupes'][coupeName]['tirants']):
						recap[-1]["Nbre de Torons Lit " + str(i+1)] = tir['nToront']
						recap[-1]["Nombre de Tirants Lit " + str(i+1)] = tir['nTirants']
						recap[-1]["Longueur Libre Lit " + str(i+1)] = tir['Lu']-tir['Ls']/2
						recap[-1]["Longueur Scellée Lit " + str(i+1)] = tir['Ls']

					coupeNames.append(coupeName)
				
				if output['coupes'][coupeName]['type'] == "LUT":
					recap0 = output['coupes'][coupeName]['recap']['GENERAL']
					# print(recap0)
					newRecap = {
						"Nombre de Pieux": output['coupes'][coupeName]['recap']['PIEUX']['nPieux'],
						"Arase Supérieure Plateforme de Travail": recap0['plateforme'],
						"Arase Supérieure Pieux": min(recap0['plateforme'], recap0['ASpm']),
						"Arase inférieure Pieux": recap0['AIpm'],
						"Niveau Fond de Fouille": recap0['FF'],
						"Volume de béton Théorique": output['coupes'][coupeName]['recap']['PIEUX']['VbetonTotal(m3)'],
						"Volume de Déblais Théorique": output['coupes'][coupeName]['recap']['PIEUX']['VforageTotal(m3)'],
						"Ratio D'acier": output['coupes'][coupeName]['recap']['PIEUX']['ratioPieu(kg/m3)'],
						"Tonnage d'acier": output['coupes'][coupeName]['recap']['PIEUX']['Acier(t)'],
						}
					for i in range(5):
						newRecap["Nbre de Torons Lit "+ str(i+1)] = 0.0
						newRecap["Nombre de Tirants Lit "+ str(i+1)] = 0.0
						newRecap["Longueur Libre Lit "+ str(i+1)] = 0.0
						newRecap["Longueur Scellée Lit "+ str(i+1)] = 0.0
					recapL.append(newRecap)

					for i, tir in enumerate(output['coupes'][coupeName]['tirants']):
						recapL[-1]["Nbre de Torons Lit " + str(i+1)] = tir['nToront']
						recapL[-1]["Nombre de Tirants Lit " + str(i+1)] = tir['nTirants']
						recapL[-1]["Longueur Libre Lit " + str(i+1)] = tir['Lu']-tir['Ls']/2
						recapL[-1]["Longueur Scellée Lit " + str(i+1)] = tir['Ls']

					coupeNamesL.append(coupeName)
	
	
		if len(recap) > 0:
			a = []
			a.append([""] + coupeNames)
			for row in recap[0].keys():
				r = [row]
				for col in recap:
					r.append(col[row])
				a.append(r)

			import pyexcel as p
			p.save_as(array=a, dest_file_name=paroiParam['folder'] + "/" + paroiName + "_métré.xls")
		
		if len(recapL) > 0:
			a = []
			a.append([""] + coupeNamesL)
			for row in recapL[0].keys():
				r = [row]
				for col in recapL:
					r.append(col[row])
				a.append(r)

			import pyexcel as p
			p.save_as(array=a, dest_file_name=paroiParam['folder'] + "/" + paroiName + "_métré_Lut.xls")
