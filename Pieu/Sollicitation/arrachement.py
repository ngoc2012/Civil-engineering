# -*- coding: utf-8 -*-

def arrachement(newPieu, rapport):
		
	from Pieu.Sollicitation.maillage import mailleCouche
	from Pieu.Sollicitation.phase import phase
	from Charges.charge import charge

	tolerance = 1.0

	# Nmin = 
	for charge0 in newPieu.chargeList:

		for sondage in newPieu.sondages:

			newPieu.coucheList = rapport[sondage]
			# for couche in newPieu.coucheList:
			# 	# Ne dépends pas de raideur de pieu
			# 	couche.getParam(newPieu)
			# 	couche.getKf(newPieu)

			# print(newPieu.sectionP.materiaux.beton.Eb)
			# from Pieu.Sollicitation.maillage import mailleCouche
			# mailleCouche(newPieu)
			# newPieu.eleList = mailleCouche(newPieu)
			

			if (charge0.N < -tolerance):
				print("Vérification à l'arrachement :")
				for i in range(len(newPieu.eleList)):
					next
				# print(charge0.N, charge0.Fx, charge0.Mx, charge0.pos.z)

				# dep_lim = 1.0
				# dz = 1.0
				# i = 0
				
				# while (dz >0.0001) & (i < 100) & (newPieu.eleList[0].etatSup.z < dep_lim):
				# 	i += 1
				# 	z0 = newPieu.eleList[0].etatSup.z
				# 	phase(charge0, newPieu.eleList)
				# 	dz = abs( z0 - abs(newPieu.eleList[0].etatSup.z) )

				for ele in newPieu.eleList:
					next
					# if abs(ele.etatSup.z) > output[charge0.etat]['zmax']:
					# 	output[charge0.etat]['zmax'] = abs(ele.etatSup.z)

					# if abs(ele.etatSup.M) > output[charge0.etat]['Mmax']:
					# 	# Restart le niveau inférieur
					# 	# output[charge0.etat]['nivMVnull'] = ele.etatSup.niveau
					# 	output[charge0.etat]['zMmax'] = abs(ele.etatSup.niveau)
					# 	output[charge0.etat]['Mmax'] = abs(float(ele.etatSup.M))
						
					# if abs(ele.etatSup.M) > solli.Mx:
					# 	solli.Mx = abs(float(ele.etatSup.M))
					# 	solli.pos.z = ele.etatSup.niveau

					# if (abs(ele.etatInf.M) > tolerance) & (abs(ele.etatInf.V) > tolerance):
					# 	output[charge0.etat]['nivMVnull'] = min(output[charge0.etat]['nivMVnull'], ele.etatInf.niveau)
					# 	# output['nivMVnull'] = min(output['nivMVnull'], ele.etatInf.niveau)

					# if newPieu.typeFondation in ["M1", "M2", "MIGU"]:
					# 	S = abs(ele.etatSup.M)/1000.0/inertie*Dext/2.0
					# 	if S > output[charge0.etat]['SmaxM']:
					# 		output[charge0.etat]['SmaxM'] = S

				# displayCLI(newPieu.eleList, [{
				# 	"intro":    "Element pieu :",
				# 	"type":     "table",
				# 	"list": [
				# 		{"attr": "etatSup.niveau", "level": 0, "round": 3, "width": 10, "scale": 1, "unite": True, "legend": True},
				# 		{"attr": "etatInf.niveau", "level": 0, "round": 3, "width": 10, "scale": 1, "unite": True, "legend": True},
				# 		{"attr": "L", "level": 0, "round": 3, "width": 10, "scale": 1, "unite": True, "legend": True},
				# 		{"attr": "couche.nom", "level": 0, "round": None, "width": 30, "scale": 1, "unite": True, "legend": True, "show": True},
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
		# 		if newPieu.typeFondation in ["M1", "M2", "MIGU"]:
		# 			S = abs(charge0.N)/1000.0/sectionMetal
		# 			if S > output[charge0.etat]['SmaxN']:
		# 				output[charge0.etat]['SmaxN'] = S
				
		# 		# newCharge.Mx = max(Mmax, -Mmin)
		# output['solliMmax'].append(solli)
		
	return True