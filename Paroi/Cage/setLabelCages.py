# -*- coding: utf-8 -*-

def setLabelCages(panneauList, cageSpecialLabel):
	
	from Paroi.Cage.label import int2letter, getLetters

	i = 0
	listCages = []
	for j in range(1,len(panneauList)+1):
		
		# list of all elements with label == j
		children = [x for x in panneauList if int(x.label) == j]

		if len(children) > 0:
			for pan in children:
				
				panCageList = []
				if pan.startChild.length > 0:
					panCageList.append(pan.startChild)
				for cage in pan.childrenList:
					panCageList.append(cage)
				if pan.endChild.length > 0:
					panCageList.append(pan.endChild)
				
				sameCage = False
				for panCage in panCageList:
					for cage in listCages:
						if (cage['length'] == panCage.length) & (cage['typePan'] == pan.typePan) & (cage['coupe'] == pan.coupe):
							sameCage = True
							panCage.label = int2letter(cage['i']) + str(pan.label)
					
					if (not sameCage) | (pan.id in cageSpecialLabel):
						i += 1
						panCage.label = int2letter(i) + str(pan.label)
						listCages.append({
							'i': i,
							'length': panCage.length,
							'typePan': pan.typePan,
							'coupe': pan.coupe,
						})