# -*- coding: utf-8 -*-

def verifArmaRido(coupes):
    from BA.Paroi.getSectionEffectif import getSectionEffectif
    
	from Geotech.nappe import getNappe
	from Charges.charge import charge
	from BA.Section.armRectangle import armRectangle
	from BA.bar import encombrBar
	from BA.Section.verif import verif
	from BA.Materiaux.saDTU import saDTU

	for coupe in coupes:
		# print coupe.section.materiaux.beton.Eb
		# unité de la coupe de calcul
		unite = 1.0
		if coupe.param.unite == 't':
			unite = 10.0
		print(" ========================================================")
		print("Vérification de la coupe : " + coupe.name).decode('utf-8')
		print("Unité : " + coupe.param.unite).decode('utf-8')
		print("Largeur d'influence de la section : " + str(coupe.section.influence)).decode('utf-8')
		# from Core.display import display
		# display(coupe.section.dispo, [
		# 	{
		# 		'intro':    'Disposition des bétons :',
		# 		'type':     'table',
		# 		# 1: parentAttr.attr[i], 2: parentAttr[i].attr
		# 		'list': [
		# 			{'attr': 'Xb', 'level': 1, 'round': 2, 'width': 10, 'scale': 100, 'unite': True, 'legend': True},
		# 			{'attr': 'Yb', 'level': 1, 'round': 2, 'width': 10, 'scale': 100, 'unite': True, 'legend': True},
		# 			{'attr': 'sbi', 'level': 1, 'round': 2, 'width': 10, 'scale': 1, 'unite': True, 'legend': True},
		# 			],
        # 	},
		# 	{
		# 		'intro':    'Disposition des armatures :',
		# 		'type':     'table',
		# 		# 1: parentAttr.attr[i], 2: parentAttr[i].attr
		# 		'list': [
		# 			{'attr': 'barList.start.x', 'level': 3, 'round': 2, 'width': 10, 'scale': 100, 'unite': True, 'legend': True},
		# 			{'attr': 'barList.start.y', 'level': 3, 'round': 2, 'width': 10, 'scale': 100, 'unite': True, 'legend': True},
		# 			{'attr': 'barList.start.z', 'level': 3, 'round': 2, 'width': 10, 'scale': 1, 'unite': True, 'legend': True},
		# 			{'attr': 'barList.end.z', 'level': 3, 'round': 2, 'width': 10, 'scale': 1, 'unite': True, 'legend': True},
		# 			# {'attr': 'barList.section', 'level': 2, 'round': 2, 'width': 10, 'scale': 1.0, 'unite': True, 'legend': True},
		# 			{'attr': 'barList.diametre', 'level': 2, 'round': 2, 'width': 10, 'scale': 1, 'unite': True, 'legend': True},
		# 			{'attr': 'barList.encombrant', 'level': 2, 'round': 2, 'width': 10, 'scale': 1, 'unite': True, 'legend': True},
		# 			],
        # 	},
		# ])

		barTransDia = 0.0
		for barTrans in coupe.section.dispo.barTList:
			barTransDia = max(barTransDia, barTrans.diametre)
		barTransEncomb = encombrBar(barTransDia)/1000         # mm => m

		# Armatures disposées
		for niv in coupe.etatList[0].niveau:
			getSectionEffectif(niv, coupe.section.dispo.barList)
			AfDispo = 0.0
			AtDispo = 0.0
			for bar in coupe.section.dispo.barList:
				
				if bar.effectif > 0.0:
					# Armatures côté fouille:
					if bar.start.y < 0:
						AfDispo += bar.nBars*bar.ratio*bar.effectif*bar.section
					else:
						AtDispo += bar.nBars*bar.ratio*bar.effectif*bar.section
				
				# print (niv, bar.start.y, bar.effectif, bar.nBars, bar.ratio, bar.effectif, bar.diametre, round(bar.section,2), round(AfDispo, 2), round(AtDispo, 2))
			coupe.AfDispo.append(AfDispo)
			coupe.AtDispo.append(AtDispo)

		for etat0 in coupe.etatList:
			print("Vérification des section à : " + etat0.name).decode('utf-8')
			for i, niv in enumerate(etat0.niveau):

				getSectionEffectif(niv, coupe.section.dispo.barList)
				
				# from Core.display import display
				# display(coupe.section.dispo, [
				# 	{
				# 		'intro':    'Disposition des armatures :',
				# 		'type':     'table',
				# 		# 1: parentAttr.attr[i], 2: parentAttr[i].attr
				# 		'list': [
				# 			{'attr': 'barList.start.x', 'level': 3, 'round': 2, 'width': 10, 'scale': 100, 'unite': True, 'legend': True},
				# 			{'attr': 'barList.start.y', 'level': 3, 'round': 2, 'width': 10, 'scale': 100, 'unite': True, 'legend': True},
				# 			{'attr': 'barList.start.z', 'level': 3, 'round': 2, 'width': 10, 'scale': 1, 'unite': True, 'legend': True},
				# 			{'attr': 'barList.end.z', 'level': 3, 'round': 2, 'width': 10, 'scale': 1, 'unite': True, 'legend': True},
				# 			# {'attr': 'barList.section', 'level': 2, 'round': 2, 'width': 10, 'scale': 1.0, 'unite': True, 'legend': True},
				# 			{'attr': 'barList.diametre', 'level': 2, 'round': 2, 'width': 10, 'scale': 1, 'unite': True, 'legend': True},
				# 			{'attr': 'barList.effectif', 'level': 2, 'round': 2, 'width': 10, 'scale': 1, 'unite': True, 'legend': True},
				# 			],
				# 	},
				# ])

				nNiv = 0
				diaTmax = 0.0
				diaFmax = 0.0
				nappe = getNappe(coupe.param, nNiv)
				
				for bar in coupe.section.dispo.barList:
					if bar.effectif > 0.0:
						nNiv += 1
						if bar.start.y < 0:
							# Armatures côté fouille:
							diaFmax = max(diaFmax, bar.diametre)
						else:
							# Armatures côté terre:
							diaTmax = max(diaTmax, bar.diametre)
				
				if nNiv == 0:
					print ("Il n'y pas d'armatures pour ce niveau : " + str(niv)).decode('utf-8')
					raise SystemExit(0)

				# ===========================================================================
				# Vérification armatures côté terre (M positif)
				etat0.outputT.append(verif(coupe.section, charge({
					'etat': etat0.name,       				# Etats limites: "QP", "CARA", "FOND", "ACC"
					'approche': "COMP",         			# "COMP", "TRACTION"
					'Mx' : -etat0.MmaxDecale[i]*unite,		# "kNm"
					'My' : 0.0,                 			# "kNm"
					'N' : 0.0,                  			# "kN"
				})))
				
				# print (etat0.name, round(etat0.MmaxDecale[i]*unite*0.82, 2), etat0.outputT[len(etat0.outputT)-1].faMax)

				# Calcul section d'armatures nécessaire
				# Contrainte d'armatures à ELS suivant DTU
				if coupe.section.materiaux.norme == 'DTU':
					saELS = saDTU(diaTmax, coupe.section.materiaux.arma.fck, coupe.section.materiaux.arma.fyk, coupe.section.materiaux.beton.aggressive, nappe, printTAB = False)
					coupe.section.materiaux.arma.fyd['CARA'] = saELS
					coupe.section.materiaux.arma.fyd['FREQ'] = saELS
					coupe.section.materiaux.arma.fyd['QP'] = saELS

				SaX, SapX = armRectangle(coupe.section, charge({
					'etat': etat0.name,       				# Etats limites: "QP", "CARA", "FOND", "ACC"
					'approche': "COMP",         			# "COMP", "TRACTION"
					'Mx' : etat0.MmaxDecale[i]*unite,		# "kNm"
					'My' : 0.0,                 			# "kNm"
					'N' : 0.0,                  			# "kN"
				}), barTransEncomb/10.0 + encombrBar(diaFmax)/10.0)
				# print("============")
				At = SaX
				Af = SapX
				# print (Af, At, SaX, SapX, etat0.MmaxDecale[i]*unite)
				# Calcul d'ouvertures des fissures (à faire)

				# ===========================================================================
				# Vérification armatures côté fouille (M négatif)
				etat0.outputF.append(verif(coupe.section, charge({
					'etat': etat0.name,       				# Etats limites: "QP", "CARA", "FOND", "ACC"
					'approche': "COMP",         			# "COMP", "TRACTION"
					'Mx' : -etat0.MminDecale[i]*unite,		# "kNm"
					'My' : 0.0,                 			# "kNm"
					'N' : 0.0,                  			# "kN"
				})))

				# Calcul section d'armatures nécessaire
				# Contrainte d'armatures à ELS suivant DTU
				if coupe.section.materiaux.norme == 'DTU':
					saELS = saDTU(diaFmax, coupe.section.materiaux.arma.fck, coupe.section.materiaux.arma.fyk, coupe.section.materiaux.beton.aggressive, nappe, printTAB = False)
					coupe.section.materiaux.arma.fyd['CARA'] = saELS
					coupe.section.materiaux.arma.fyd['FREQ'] = saELS
					coupe.section.materiaux.arma.fyd['QP'] = saELS

				SaX, SapX = armRectangle(coupe.section, charge({
					'etat': etat0.name,       				# Etats limites: "QP", "CARA", "FOND", "ACC"
					'approche': "COMP",         			# "COMP", "TRACTION"
					'Mx' : -etat0.MminDecale[i]*unite,		# "kNm"
					'My' : 0.0,                 			# "kNm"
					'N' : 0.0,                  			# "kN"
				}), barTransEncomb/10.0 + encombrBar(diaFmax)/10.0)

				# print (Af, At, SaX, SapX, abs(-etat0.MminDecale[i]*unite))
				Af = max(Af, SaX)
				At = max(At, SapX)
				# print (Af, At, SaX, SapX)

				etat0.Af.append(Af)
				etat0.At.append(At)
				
				# Calcul d'ouvertures des fissures (à faire)
				
		# print etat0.Af
		# print etat0.At
			# import os
			# filename = os.path.dirname(coupes[0].filename) + "//" + coupe.name + "_Recap.pdf"
			# from Core.display import display
			# display(etat0, [
			# 	{
			# 		'intro':    'Disposition des armatures :',
			# 		'type':     'table',
			# 		# 1: parentAttr.attr[i], 2: parentAttr[i].attr
			# 		'list': [
			# 			{'attr': 'niveau', 'level': 1, 'round': 3, 'width': 8, 'scale': 1, 'unite': True, 'legend': True},
			# 			{'attr': 'MmaxDecale', 'level': 1, 'round': 0, 'width': 17, 'scale': unite*coupe.section.influence, 'unite': True, 'legend': True},
			# 			{'attr': 'outputT.Mx', 'level': 2, 'round': 0, 'width': 10, 'scale': 1, 'unite': True, 'legend': True},
			# 			{'attr': 'outputT.eaMin', 'level': 2, 'round': 2, 'width': 7, 'scale': 1, 'unite': True, 'legend': True},
			# 			{'attr': 'outputT.ebMax', 'level': 2, 'round': 2, 'width': 7, 'scale': 1, 'unite': True, 'legend': True},
			# 			{'attr': 'outputT.faMin', 'level': 2, 'round': 1, 'width': 8, 'scale': 1, 'unite': True, 'legend': True},
			# 			{'attr': 'outputT.faMax', 'level': 2, 'round': 1, 'width': 8, 'scale': 1, 'unite': True, 'legend': True},
			# 			{'attr': 'outputT.fbMax', 'level': 2, 'round': 1, 'width': 8, 'scale': 1, 'unite': True, 'legend': True},
			# 			{'attr': 'MminDecale', 'level': 1, 'round': 0, 'width': 17, 'scale': unite*coupe.section.influence, 'unite': True, 'legend': True},
			# 			{'attr': 'outputF.Mx', 'level': 2, 'round': 0, 'width': 10, 'scale': 1, 'unite': True, 'legend': True},
			# 			{'attr': 'outputF.eaMin', 'level': 2, 'round': 2, 'width': 7, 'scale': 1, 'unite': True, 'legend': True},
			# 			{'attr': 'outputF.ebMax', 'level': 2, 'round': 2, 'width': 7, 'scale': 1, 'unite': True, 'legend': True},
			# 			{'attr': 'outputF.faMin', 'level': 2, 'round': 1, 'width': 8, 'scale': 1, 'unite': True, 'legend': True},
			# 			{'attr': 'outputF.faMax', 'level': 2, 'round': 1, 'width': 8, 'scale': 1, 'unite': True, 'legend': True},
			# 			{'attr': 'outputF.fbMax', 'level': 2, 'round': 1, 'width': 8, 'scale': 1, 'unite': True, 'legend': True},
			# 			],
			# 	},
			# ])
		
		