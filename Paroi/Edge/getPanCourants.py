# -*- coding: utf-8 -*-


def getPanCourants(edge, benne, Lpanlim, edgeList={}):
	import math
	from Paroi.Box.getChildCourantList import getChildCourantList
	from Paroi.Box.getChildCourantRepartitionList import getChildCourantRepartitionList
	if "repartition" in edgeList.keys():
		return getChildCourantRepartitionList(edge, edgeList)

	# from Paroi.cage import cage	
	# Longueur miniamle à considérée : Lpanlim = 0.1 par exemple
	L = ((edge.startChild.x-edge.endChild.x)**2+(edge.startChild.y-edge.endChild.y)**2)**(0.5) - edge.startChild.length/2 - edge.endChild.length/2
	# Ln = 2*benne.LP+benne.LMmin
	childrenList = []
	LpanMax = 2*benne.LP+benne.LMmax
	LpanMin = 2*benne.LP+benne.LMmin

	if (L > LpanMax):
		# Benne hydraulique :	LP = 2,5m
		# Benne cable : 		LP = 2,8m
		# Benne KS : 			LP = 3,15m
		# Merlon:				LM = 0,5m -> 2m
		# Longueur d'un panneau courant : 
		# LMmin->LMmax ou LP ou 2*LP + LMmin->2*LP + LMmax
		# Benne 2.5 : 0,5->2 ou 2,5 ou 5,5 -> 7
		# Benne 2.8 : 0,5->2 ou 2,8 ou 6,1 -> 7.6
		# Exemple: 
		# Problem 1:
		# 16.0 / 5.5 = 2.9 => 3 => L = 5.3 < LpanMin: trop court, 2 => L= 8.0 > LpanMax: trop longue
		# 16.0 / 7.0 = 2.28 => 2 => L= 8.0 > LpanMax: trop longue
		# floor(16.0 / 5.5) = 2.0 < ceil(16.0 / 7.0)
		# Solution: 
		# floor((16.0-2.5) / 5.5) = 2	(2.45)
		# ceil((16.0-2.5) / 7.0) = 2	(1.928)
		# Problem 2: 
		# floor((16.7-2.5) / 5.5) = 2	(2.58)
		# ceil((16.7-2.5) / 7.0) = 3	(2.03)
		# Solution:
		# floor((16.7-2.5*2) / 5.5) = 2	(2.13)
		# ceil((16.7-2.5*2) / 7.0) = 2	(1.67)
		# Problem 3: 
		# floor((7.58-2.5) / 5.5) = 0	(0...)
		# ceil((7.58-2.5) / 7.3) = 1	(0...)
		# Solution:
		if (L < max(3*LpanMin, 2*LpanMax)):
			nLp = 0
			while (math.ceil((L - nLp*benne.LP)/LpanMax) != math.floor((L - nLp*benne.LP)/LpanMin)) & ((L - nLp*benne.LP) > 0):
				# print(nLp, L, benne.LP, LpanMax, LpanMin, math.ceil((L - nLp*benne.LP)/LpanMax), math.floor((L - nLp*benne.LP)/LpanMin))
				nLp += 1

			if nLp==0:
				childrenList = getChildCourantList(edge,{'start': 0.0,	'end': 0.0, 'Ln': LpanMin, 'esp': 0.0})
			elif nLp==1:
				childrenList = getChildCourantList(edge,{'start': 0.0,	'end': benne.LP, 'Ln': LpanMin, 'esp': 0.0})
			elif nLp==2:
				childrenList = getChildCourantList(edge,{'start': benne.LP,	'end': benne.LP, 'Ln': LpanMin, 'esp': 0.0})
			else:
				childrenList = getChildCourantList(edge,{'start': 0.0,	'end': 0.0, 'Ln': L, 'esp': 0.0})
		else:
			childrenList = getChildCourantList(edge,{'start': 0.0,	'end': 0.0, 'Ln': LpanMin, 'esp': 0.0})
		# Périmé:
		# if (L > benne.LP + 2*LpanMin):
		# 	childrenList = getChildCourantList(edge,{'start': 0.0,	'end': 0.0, 'Ln': Ln, 'esp': esp})
		# elif (L > benne.LP + LpanMax):
		# 	childrenList = getChildCourantList(edge,{'start': 0.0,	'end': 0.0, 'Ln': Ln, 'esp': esp})
		# else:
		# 	# 1 panneau avec L = benne.LP et 1 panneau pour le reste
		# 	childrenList = getChildCourantList(edge,{'start': 0.0,	'end': benne.LP, 'Ln': (L-benne.LP-4*esp), 'esp': esp})
		# 	# childrenList = getChildCourantList(edge{'start': benne.LP,	'end': 0.0, 'Ln': (L-benne.LP-4*esp), 'esp': esp})
	elif (L > Lpanlim):
		childrenList = getChildCourantList(edge,{'start': 0.0,	'end': 0.0, 'Ln': L, 'esp': 0.0})

	return childrenList