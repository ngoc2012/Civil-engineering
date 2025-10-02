# -*- coding: utf-8 -*-


from Charges.charge import charge
from BA.Section.Rectangle.rectangle import rectangle
from BA.Section.armRectangle import armRectangle
from BA.arret import decalerMoment

def armaRido(paroi):
	# Calculer les armatures
	for coupe in paroi.coupeList:
		section = rectangle({
			'largeur' : 100,        					# Largeur de la section rectangle (cm) 
			'hauteur' : coupe.param.Eppm*100,			# Hauteur de a section rectangle(cm)
			'materiaux' : paroi.materiaux,
			'maille': 20,
			'errExit': False,
			'dispList': [],    #section, arma, results
		})
		section.getAmin("EC")
		charge0 = charge({
			'etat': '',
			'approche': "COMP",		# "COMP", "TRACTION"
			'Mx' : 0.0,				# "kNm"
			'My' : 0.0,				# "kNm"
			'N' : 0.0,				# "kN"
		})
		# unité de la coupe de calcul
		unite = 1.0
		if coupe.param.unite == 't':
			unite = 10.0
		# print len(coupe.etatList)
		for etat0 in coupe.etatList:
			for i, niveau in enumerate(etat0.niveau):
				
				etat0.Af.append(0.0)
				etat0.At.append(0.0)
				charge0.etat = etat0.name

				# Moment minimal: armatures côté fouille
				if (-etat0.MminDecale[i]*unite) > 0.1:
					charge0.Mx = -etat0.MminDecale[i]*unite		# "kNm"
					# print charge0.Mx
					armRectangle(section, charge0, 2.0)
					etat0.Af[i] = max(section.dispo.SaX, section.dispo.Amin)
					etat0.At[i] = section.dispo.SapX
				# print("Cote fouille", etat0.name, niveau, round(charge0.Mx, 2), etat0.Af[i], etat0.At[i])

				# Moment maximal: armatures côté terre
				if (etat0.MmaxDecale[i]*unite) > 0.1:
					charge0.Mx = etat0.MmaxDecale[i]*unite # "kNm"
					armRectangle(section, charge0, cdg = 2.0)
					etat0.At[i] = max(etat0.At[i],section.dispo.SaX, section.dispo.Amin)
					etat0.Af[i] = max(etat0.Af[i],section.dispo.SapX)
				# print("Cote terre  ", etat0.name, niveau, round(charge0.Mx, 2), etat0.Af[i], etat0.At[i])
			# print i

def calculArmaRido(dispo, coupes):
	# Calculer les armatures
	for coupe in coupes:
		section = rectangle({
			'largeur' : 100,        					# Largeur de la section rectangle (cm) 
			'hauteur' : coupe.param.Eppm*100,			# Hauteur de a section rectangle(cm)
			'materiaux' : coupe.materiaux,
			'maille': 20,
			'errExit': False,
			'dispList': [],    #section, arma, results
		})
		section.getAmin("EC")
		charge0 = charge({
			'etat': '',
			'approche': "COMP",		# "COMP", "TRACTION"
			'Mx' : 0.0,				# "kNm"
			'My' : 0.0,				# "kNm"
			'N' : 0.0,				# "kN"
		})
		# unité de la coupe de calcul
		unite = 1.0
		if coupe.param.unite == 't':
			unite = 10.0
		# print len(coupe.etatList)
		for etat0 in coupe.etatList:
			for i, niveau in enumerate(etat0.niveau):
				
				etat0.Af.append(0.0)
				etat0.At.append(0.0)
				charge0.etat = etat0.name

				# Moment minimal: armatures côté fouille
				if (-etat0.MminDecale[i]*unite) > 0.1:
					charge0.Mx = -etat0.MminDecale[i]*unite		# "kNm"
					# print charge0.Mx
					armRectangle(section, charge0, 2.0)
					etat0.Af[i] = max(section.dispo.SaX, section.dispo.Amin)
					etat0.At[i] = section.dispo.SapX
				# print("Cote fouille", etat0.name, niveau, round(charge0.Mx, 2), etat0.Af[i], etat0.At[i])

				# Moment maximal: armatures côté terre
				if (etat0.MmaxDecale[i]*unite) > 0.1:
					charge0.Mx = etat0.MmaxDecale[i]*unite # "kNm"
					armRectangle(section, charge0, cdg = 2.0)
					etat0.At[i] = max(etat0.At[i],section.dispo.SaX, section.dispo.Amin)
					etat0.Af[i] = max(etat0.Af[i],section.dispo.SapX)
				# print("Cote terre  ", etat0.name, niveau, round(charge0.Mx, 2), etat0.Af[i], etat0.At[i])
			# print i