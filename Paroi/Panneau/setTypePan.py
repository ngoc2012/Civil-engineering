# -*- coding: utf-8 -*-

import math

# ferm, prim, dispo: fermeture, primaire, dispositif, barrette ( à faire)
def setTypePan(panneauList, typePan):
	from Core.Dict.getList import txt2List

	for i, pan in enumerate(panneauList):
		# Position du panneau précédent et suivant
		iPre = (i-1) % len(panneauList)
		iSui = (i+1) % len(panneauList)
		if (pan.label == panneauList[iPre].label) & (pan.label == panneauList[iSui].label):
			pan.typePan = "bar"

		for panType in typePan:
			panIden = int(getattr(pan, panType['iden']))
			if panIden in txt2List(panType['list']):
				pan.typePan = panType['type']
	
	# Défaut: consécutif
	# Check if le panneau left is primaire or fermeture
	for pan in panneauList:
		if pan.typePan == 'cons':
			panLeft = pan
			panRight = pan
			# Check all panneaux on left till spécial panneau (ferm, prim, dispo)
			i = pan.id-2
			if i >= 0:
				while (i > 0) & (panneauList[i].typePan in ['cons', 'none', 'bar']):
					i -= 1
				panLeft = panneauList[i]
			
			# Check all panneaux on right till spécial panneau (ferm, prim, dispo)
			i = pan.id
			if i <= (len(panneauList)-1):
				while (i < (len(panneauList)-1)) & (panneauList[i].typePan in ['cons', 'none', 'bar']):
					i += 1
				panRight = panneauList[i]
			
			# print(pan.label, panLeft.label, panLeft.typePan, panRight.label, panRight.typePan)
			if panLeft.typePan == 'ferm':
				pan.WS = "start"
			elif panLeft.typePan == 'prim':
				pan.WS = "end"
			elif panRight.typePan == 'prim':
				pan.WS = "start"
			elif panRight.typePan == 'ferm':
				pan.WS = "end"
				
