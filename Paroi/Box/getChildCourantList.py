# -*- coding: utf-8 -*-

import math

# * ===================================================================
# TODO: Make a list (dict type) of current children and "start and end" elements personalized
# * ===================================================================
def getChildCourantList(box, current):	
	childrenList = []

	# * Longueur totale L0
	L0 = ((box.startChild.x-box.endChild.x)**2+(box.startChild.y-box.endChild.y)**2)**(0.5) - box.startChild.length/2 - box.endChild.length/2

	# * Longueur (sans start et end) prise en compte pour répartition des "children current"
	L = L0 - current['start'] - current['end']
	
	if L < 0.1:
		return []
		
	n1 = 0	# Nombre d'espacement avant l'élément start
	n2 = 0	# Espacement après l'élément end

	if box.startChild.length > 0:
		L -= current['esp']
		n1 = 1
	if box.endChild.length > 0:
		L -= current['esp']
		n2 = 1
	
	# * Prise en compte l'élément start
	if current['start'] > 0:
		childrenList.append({'L': current['start'], 'off': current['start']/2 + n1*current['esp']})
		L -= current['esp']
		n1 += 1
	
	# * Mise à jour longueur (sans start et end) prise en compte pour répartition des children current
	# * dans le cas qu'il y a un "end" élément
	if current['end'] > 0:
		L -= current['esp']
	
	# * Nombre des éléments courants
	Nchild = math.floor(L/current['Ln'])
	
	if Nchild > 0:
		Lchild = (L-(Nchild-1)*current['esp'])/Nchild
		# Round Lchild
		if (current['esp'] > 0) & (Nchild > 1):
			if current['lengthRound'] > 0:
				Lchild = round(Lchild/current['lengthRound'],0)*current['lengthRound']
			else:
				Lchild = round(Lchild,2)
			espacement = (L - Lchild*Nchild)/(Nchild-1)
		else:
			espacement = current['esp']
		
		for n in range(0, int(Nchild)):
			childrenList.append({'L': Lchild, 'off': current['start'] + (n+0.5)*Lchild + (n+n1)*espacement})
	
	# * Prise en compte l'élément end
	if current['end'] > 0:
		childrenList.append({'L': current['end'], 'off': L0 - current['end']/2 - n2*current['esp']})
	
	return childrenList