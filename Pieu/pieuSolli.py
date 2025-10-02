# -*- coding: utf-8 -*-

from Core.Display.displayCLI import displayCLI
from Charges.charge import charge
import math

def pieuSolli(newPieu, rapport, disp = None):
	from Pieu.Sollicitation.maillage import mailleCouche
	from Pieu.Sollicitation.phase import phase

	output = dict()
	for etat in ['FOND', 'CARA', 'QP', 'ACC']:
		output[etat] = dict()
		for out in ['Mmax', 'SmaxN', 'SmaxM', 'zMmax', 'Smax']:
			output[etat][out] = 0.0
		output[etat]['nom'] = etat
		output[etat]['nivMVnull'] = newPieu.sup
		output[etat]['z'] = set()
		output[etat]['KteteMax'] = 0.0
		output[etat]['KteteMin'] = 10000000.0
		output[etat]['Vmax'] = 0.0
		output[etat]['DteteMax'] = 0.0
		output[etat]['DteteMin'] = 0.0
		output[etat]['NminList'] = dict()
		output[etat]['PmaxList'] = dict()
		output[etat]['PminList'] = dict()
		output[etat]['DmaxList'] = dict()
		output[etat]['DminList'] = dict()
		output[etat]['MmaxList'] = dict()
		output[etat]['MminList'] = dict()
		output[etat]['VmaxList'] = dict()
		output[etat]['VminList'] = dict()
		output[etat]['sbNonArmeMin'] = dict()
		
	# M null, V null
	tolerance = 1.0

	if newPieu.typeFondation in ["M1", "M2", "MIGU"]:
		# Dext = newPieu.sectionMetal['diaExt']/1000.0
		# ep = newPieu.sectionMetal['ep']/1000.0

		Dext = (newPieu.sectionMetal['diaExt'] - 2*newPieu.sectionMetal['corrosion'])/1000.0
		ep = (newPieu.sectionMetal['ep'] - newPieu.sectionMetal['corrosion'])/1000.0
		
		# print("Tube : %.2f x %.2f" % (Dext*1000, ep*1000))
		sectionMetal = math.pi*(pow(Dext, 2) - pow(Dext - 2*ep, 2))/4
		newPieu.sectionMetal['poids'] = 7850*sectionMetal

		if newPieu.sectionMetal['beche']:
			# Dext = newPieu.sectionMetalBeche['diaExt']/1000.0
			# ep = newPieu.sectionMetalBeche['ep']/1000.0
			
			Dext = (newPieu.sectionMetalBeche['diaExt'] - 2*newPieu.sectionMetalBeche['corrosion'])/1000.0
			ep = (newPieu.sectionMetalBeche['ep'] - newPieu.sectionMetalBeche['corrosion'])/1000.0

			# print("Beche : %.2f x %.2f" % (Dext*1000, ep*1000))
			newPieu.sectionMetalBeche['poids'] = 7850*math.pi*(pow(Dext, 2) - pow(Dext - 2*ep, 2))/4

		inertie = math.pi*(pow(Dext, 4) - pow(Dext - 2*ep, 4))/64

	# Liste des cas de charges avec Mmax Effort maximal dans le pieu après le calcul horizontal
	output['solliMmax'] = []
	output['solli'] = []
	# output['nivMVnull'] = newPieu.sup
	eleList = []
	
	for charge0 in newPieu.chargeList:
		print("Pieu/pieuSolli:", { "N": charge0.N,  "Mx": charge0.Mx,  "Fx": charge0.Fx, "etat": charge0.etat, "approche": charge0.approche, "pos": {"z": charge0.pos.z}})
		solliMmax = charge({ "N": charge0.N,  "Mx": charge0.Mx,  "Fx": charge0.Fx, "etat": charge0.etat, "approche": charge0.approche, "pos": {"z": charge0.pos.z}})
		solliList = {'etat': charge0.etat, "approche": charge0.approche, "N": charge0.N, 'sondages':{}}

		for sondage in newPieu.sondages:
			solliList['sondages'][sondage] = []

			newPieu.coucheList = rapport[sondage]
			for couche in newPieu.coucheList:
				# Ne dépends pas de raideur de pieu
				couche.getParam(newPieu)
				couche.getKf(newPieu)
			
			# displayCLI(newPieu.coucheList, [pieuParam['displaySols']])

			# print(newPieu.sectionP.materiaux.beton.Eb)
			# mailleCouche(newPieu)
			eleList = mailleCouche(newPieu)
			# print("Pieu/pieuSolli:", eleList[0].etatSup.niveau, eleList[-1].etatInf.niveau)

			if (abs(charge0.Fx) > tolerance) | (abs(charge0.Mx) > tolerance):
				
				# print(charge0.N, charge0.Fx, charge0.Mx, charge0.pos.z)

				dep_lim = 1.0
				dz = 1.0
				i = 0
				
				while (dz >0.0001) & (i < 100) & (eleList[0].etatSup.z < dep_lim):
					i += 1
					z0 = eleList[0].etatSup.z
					phase(charge0, eleList)
					dz = abs( z0 - abs(eleList[0].etatSup.z) )

				for ele in eleList:
					# solliList[sondage].append(charge({ "N": charge0.N,  "Mx": ele.etatSup.M,  "Fx": ele.etatSup.V, "etat": charge0.etat, "approche": charge0.approche, "pos": {"z": ele.etatSup.niveau}}))

					ele.etatSup.sbNonArmeMin = min(ele.etatSup.sbNonArmeMin, charge0.N/1000.0/newPieu.section	- ele.etatSup.M/1000.0/newPieu.inertie*newPieu.diametre/2.0)

					if (ele.etatSup.niveau not in output[charge0.etat]['z']) | (ele.etatSup.niveau not in output[charge0.etat]['NminList'].keys()):
						output[charge0.etat]['z'].add(ele.etatSup.niveau)
						output[charge0.etat]['NminList'][ele.etatSup.niveau] = charge0.N
						output[charge0.etat]['PmaxList'][ele.etatSup.niveau] = 0.0
						output[charge0.etat]['PminList'][ele.etatSup.niveau] = 0.0
						output[charge0.etat]['DmaxList'][ele.etatSup.niveau] = 0.0
						output[charge0.etat]['DminList'][ele.etatSup.niveau] = 0.0
						output[charge0.etat]['MmaxList'][ele.etatSup.niveau] = 0.0
						output[charge0.etat]['MminList'][ele.etatSup.niveau] = 0.0
						output[charge0.etat]['VmaxList'][ele.etatSup.niveau] = 0.0
						output[charge0.etat]['VminList'][ele.etatSup.niveau] = 0.0
						output[charge0.etat]['sbNonArmeMin'][ele.etatSup.niveau] = 0.0
					
					output[charge0.etat]['NminList'][ele.etatSup.niveau] = max(output[charge0.etat]['NminList'][ele.etatSup.niveau], charge0.N)
					output[charge0.etat]['PmaxList'][ele.etatSup.niveau] = max(output[charge0.etat]['PmaxList'][ele.etatSup.niveau], ele.etatSup.pression)
					output[charge0.etat]['PminList'][ele.etatSup.niveau] = min(output[charge0.etat]['PminList'][ele.etatSup.niveau], ele.etatSup.pression)
					output[charge0.etat]['DmaxList'][ele.etatSup.niveau] = max(output[charge0.etat]['DmaxList'][ele.etatSup.niveau], ele.etatSup.z)
					output[charge0.etat]['DminList'][ele.etatSup.niveau] = min(output[charge0.etat]['DminList'][ele.etatSup.niveau], ele.etatSup.z)
					output[charge0.etat]['MmaxList'][ele.etatSup.niveau] = max(output[charge0.etat]['MmaxList'][ele.etatSup.niveau], ele.etatSup.M)
					output[charge0.etat]['MminList'][ele.etatSup.niveau] = min(output[charge0.etat]['MminList'][ele.etatSup.niveau], ele.etatSup.M)
					output[charge0.etat]['VmaxList'][ele.etatSup.niveau] = max(output[charge0.etat]['VmaxList'][ele.etatSup.niveau], ele.etatSup.V)
					output[charge0.etat]['VminList'][ele.etatSup.niveau] = min(output[charge0.etat]['VminList'][ele.etatSup.niveau], ele.etatSup.V)
					output[charge0.etat]['sbNonArmeMin'][ele.etatSup.niveau] = min(output[charge0.etat]['sbNonArmeMin'][ele.etatSup.niveau], charge0.N/1000.0/newPieu.section - ele.etatSup.M/1000.0/newPieu.inertie*newPieu.diametre/2.0)


					if abs(ele.etatSup.M) > output[charge0.etat]['Mmax']:
						# Restart le niveau inférieur
						# output[charge0.etat]['nivMVnull'] = ele.etatSup.niveau
						output[charge0.etat]['zMmax'] = abs(ele.etatSup.niveau)
						output[charge0.etat]['Mmax'] = abs(float(ele.etatSup.M))
					
					output[charge0.etat]['Vmax'] = max(output[charge0.etat]['Vmax'], abs(float(ele.etatSup.V)))
						
					if abs(ele.etatSup.M) > solliMmax.Mx:
						solliMmax.Mx = abs(float(ele.etatSup.M))
						solliMmax.pos.z = ele.etatSup.niveau

					if (abs(ele.etatInf.M) > tolerance) & (abs(ele.etatInf.V) > tolerance):
						output[charge0.etat]['nivMVnull'] = min(output[charge0.etat]['nivMVnull'], ele.etatInf.niveau)
						# output['nivMVnull'] = min(output['nivMVnull'], ele.etatInf.niveau)

					if newPieu.typeFondation in ["M1", "M2", "MIGU"]:
						S = abs(ele.etatSup.M)/1000.0/inertie*Dext/2.0
						if S > output[charge0.etat]['SmaxM']:
							output[charge0.etat]['SmaxM'] = S
						S += abs(charge0.N)/1000.0/sectionMetal
						if S > output[charge0.etat]['Smax']:
							output[charge0.etat]['Smax'] = S
				
				if abs(eleList[0].etatSup.z) > 0.0:
					output[charge0.etat]['DteteMax'] = max(output[charge0.etat]['DteteMax'], eleList[0].etatSup.z)
					output[charge0.etat]['DteteMin'] = min(output[charge0.etat]['DteteMin'], eleList[0].etatSup.z)

				if (abs(eleList[0].etatSup.z) > 0.0) & (abs(charge0.Fx) > 0):
					output[charge0.etat]['KteteMax'] = max(output[charge0.etat]['KteteMax'], abs(charge0.Fx)/abs(eleList[0].etatSup.z))
					output[charge0.etat]['KteteMin'] = min(output[charge0.etat]['KteteMin'], abs(charge0.Fx)/abs(eleList[0].etatSup.z))

				# displayCLI(eleList, [{
				# 	"intro":    "Element pieu :",
				# 	"type":     "table",
				# 	"list": [
				# 		{"attr": "etatSup.niveau", "level": 0, "round": 3, "width": 10, "scale": 1, "unite": True, "legend": True},
				# 		{"attr": "etatInf.niveau", "level": 0, "round": 3, "width": 10, "scale": 1, "unite": True, "legend": True},
				# 		{"attr": "L", "level": 0, "round": 3, "width": 10, "scale": 1, "unite": True, "legend": True},
				# 		{"attr": "couche.nom", "level": 0, "round": None, "width": 50, "scale": 1, "unite": True, "legend": True, "show": True},
				# 		{"attr": "couche.kf['CARA']", "level": 0, "round": 0, "width": 10, "scale": 1, "unite": True, "legend": True, "show": False},
				# 		{"attr": "kh", "level": 0, "round": 0, "width": 10, "scale": 1, "unite": True, "legend": True},
				# 		{"attr": "khCoef", "level": 0, "round": 3, "width": 10, "scale": 1, "unite": True, "legend": True, "show": False},
				# 		{"attr": "etatSup.z", "level": 0, "round": 4, "width": 9, "scale": 1, "unite": True, "legend": True, "show": True},
				# 		{"attr": "etatSup.w", "level": 0, "round": 3, "width": 9, "scale": 1, "unite": True, "legend": True, "show": True},
				# 		{"attr": "etatSup.V", "level": 0, "round": 3, "width": 9, "scale": 1, "unite": True, "legend": True, "show": True},
				# 		{"attr": "etatSup.M", "level": 0, "round": 3, "width": 9, "scale": 1, "unite": True, "legend": True, "show": True},
				# 		{"attr": "etatSup.butee", "level": 0, "round": 1, "width": 9, "scale": 1, "unite": True, "legend": True, "show": True},
				# 		{"attr": "Fext.V", "level": 0, "round": 1, "width": 9, "scale": 1, "unite": True, "legend": True, "show": False},
				# 		{"attr": "Fext.M", "level": 0, "round": 1, "width": 9, "scale": 1, "unite": True, "legend": True, "show": False}
				# 		]
				# }])
				
				# output[charge0.etat]['nivMVnull'] = max(output[charge0.etat]['nivMVnull'], newPieu.inf)
				if newPieu.typeFondation in ["M1", "M2", "MIGU"]:
					S = abs(charge0.N)/1000.0/sectionMetal
					if S > output[charge0.etat]['SmaxN']:
						output[charge0.etat]['SmaxN'] = S
				
				# print("Pieu/pieuSolli: Mmax=", output[charge0.etat]['Mmax'])
				# newCharge.Mx = max(Mmax, -Mmin)
			else:
				for ele in eleList:
					# if abs(ele.etatSup.z) > output[charge0.etat]['zmax']:
					# 	output[charge0.etat]['zmax'] = abs(ele.etatSup.z)
					ele.etatSup.sbNonArmeMin = min(ele.etatSup.sbNonArmeMin, charge0.N/1000.0/newPieu.section - abs(ele.etatSup.M)/1000.0/newPieu.inertie*newPieu.diametre/2.0)

					# if ele.etatSup.niveau not in output[charge0.etat]['z']:
					# 	output[charge0.etat]['z'].add(ele.etatSup.niveau)
					# 	output[charge0.etat]['MmaxList'][ele.etatSup.niveau] = 0.0
					# 	output[charge0.etat]['MminList'][ele.etatSup.niveau] = 0.0
					# 	output[charge0.etat]['VmaxList'][ele.etatSup.niveau] = 0.0
					# 	output[charge0.etat]['VminList'][ele.etatSup.niveau] = 0.0
					# 	output[charge0.etat]['sbNonArmeMin'][ele.etatSup.niveau] = 0.0
					
					# output[charge0.etat]['MmaxList'][ele.etatSup.niveau] = max(output[charge0.etat]['MmaxList'][ele.etatSup.niveau], ele.etatSup.M)
					# output[charge0.etat]['MminList'][ele.etatSup.niveau] = min(output[charge0.etat]['MminList'][ele.etatSup.niveau], ele.etatSup.M)
					# output[charge0.etat]['VmaxList'][ele.etatSup.niveau] = max(output[charge0.etat]['VmaxList'][ele.etatSup.niveau], ele.etatSup.V)
					# output[charge0.etat]['VminList'][ele.etatSup.niveau] = min(output[charge0.etat]['VminList'][ele.etatSup.niveau], ele.etatSup.V)
					# output[charge0.etat]['sbNonArmeMin'][ele.etatSup.niveau] = min(output[charge0.etat]['sbNonArmeMin'][ele.etatSup.niveau], charge0.N/1000.0/newPieu.section	- ele.etatSup.M/1000.0/newPieu.inertie*newPieu.diametre/2.0)

					if ele.etatSup.niveau not in output[charge0.etat]['z']:
						output[charge0.etat]['z'].add(ele.etatSup.niveau)
						output[charge0.etat]['PmaxList'][ele.etatSup.niveau] = 0.0
						output[charge0.etat]['PminList'][ele.etatSup.niveau] = 0.0
						output[charge0.etat]['DmaxList'][ele.etatSup.niveau] = 0.0
						output[charge0.etat]['DminList'][ele.etatSup.niveau] = 0.0
						output[charge0.etat]['MmaxList'][ele.etatSup.niveau] = 0.0
						output[charge0.etat]['MminList'][ele.etatSup.niveau] = 0.0
						output[charge0.etat]['VmaxList'][ele.etatSup.niveau] = 0.0
						output[charge0.etat]['VminList'][ele.etatSup.niveau] = 0.0
						output[charge0.etat]['sbNonArmeMin'][ele.etatSup.niveau] = 0.0
					
					output[charge0.etat]['PmaxList'][ele.etatSup.niveau] = max(output[charge0.etat]['PmaxList'][ele.etatSup.niveau], ele.etatSup.pression)
					output[charge0.etat]['PminList'][ele.etatSup.niveau] = min(output[charge0.etat]['PminList'][ele.etatSup.niveau], ele.etatSup.pression)
					output[charge0.etat]['DmaxList'][ele.etatSup.niveau] = max(output[charge0.etat]['DmaxList'][ele.etatSup.niveau], ele.etatSup.z)
					output[charge0.etat]['DminList'][ele.etatSup.niveau] = min(output[charge0.etat]['DminList'][ele.etatSup.niveau], ele.etatSup.z)
					output[charge0.etat]['MmaxList'][ele.etatSup.niveau] = max(output[charge0.etat]['MmaxList'][ele.etatSup.niveau], ele.etatSup.M)
					output[charge0.etat]['MminList'][ele.etatSup.niveau] = min(output[charge0.etat]['MminList'][ele.etatSup.niveau], ele.etatSup.M)
					output[charge0.etat]['VmaxList'][ele.etatSup.niveau] = max(output[charge0.etat]['VmaxList'][ele.etatSup.niveau], ele.etatSup.V)
					output[charge0.etat]['VminList'][ele.etatSup.niveau] = min(output[charge0.etat]['VminList'][ele.etatSup.niveau], ele.etatSup.V)
					output[charge0.etat]['sbNonArmeMin'][ele.etatSup.niveau] = min(output[charge0.etat]['sbNonArmeMin'][ele.etatSup.niveau], charge0.N/1000.0/newPieu.section	- ele.etatSup.M/1000.0/newPieu.inertie*newPieu.diametre/2.0)
			
			for ele in eleList:
				ele.N = charge0.N

			solliList['sondages'][sondage] = eleList
		
		output['solli'].append(solliList)
		output['solliMmax'].append(solliMmax)

	return output, eleList
