# -*- coding: utf-8 -*-

def getCagesCourants(pan, defaultStartEndCages):
	from Paroi.Box.getChildCourantList import getChildCourantList
	from Paroi.Cage.cage import cage

	if (pan.typePan == 'dispo'):
		return True

	# ? prim (primaire), ferm (fermeture), cons (consécutif, par défaut), dispo (dispositif, pas de cage)
	# ? none (# aucun type, les cages seront placés jusqu'au bout du panneau)
	if (pan.typePan == 'bar'):
		start = pan.enrobage/100
		end = pan.enrobage/100
	elif (pan.typePan == 'prim'):
		if pan.startContinu:
			start = defaultStartEndCages['offsetWS']
		else:
			start = defaultStartEndCages['offsetNormal']
		if pan.endContinu:	
			end = defaultStartEndCages['offsetWS']
		else:
			end = defaultStartEndCages['offsetNormal']
	elif (pan.typePan == 'ferm'):
		start = defaultStartEndCages['offsetNormal']
		end = defaultStartEndCages['offsetNormal']
	elif (pan.typePan == 'none'):
		start = 0.0
		end = 0.0
	elif (pan.typePan == 'cons'):
		if pan.WS == "start":
			start = defaultStartEndCages['offsetWS']
			end = defaultStartEndCages['offsetNormal']
		else:
			start = defaultStartEndCages['offsetNormal']
			end = defaultStartEndCages['offsetWS']
		
		if pan.type == "start":
			start = pan.enrobage/100
		elif pan.type == "end":
			end = pan.enrobage/100

	pan.startChild.offset(start)
	pan.endChild.offset(-end)

	L = ((pan.startChild.x-pan.endChild.x)**2+(pan.startChild.y-pan.endChild.y)**2)**(0.5) - pan.startChild.length/2 - pan.endChild.length/2

	childrenList = []
	esp = defaultStartEndCages['espacement']
	Lmoy = defaultStartEndCages['lengthMoy']
	Lmax = defaultStartEndCages['lengthMax']
	if (L > Lmax):
		if (L > 2*Lmoy + esp):
			childrenList = getChildCourantList(pan,{'start': 0.0,	'end': 0.0, 'Ln': Lmoy, 'esp': esp, 'lengthRound': defaultStartEndCages['lengthRound']})
		else:
			childrenList = getChildCourantList(pan,{'start': 0.0,	'end': 0.0, 'Ln': (Lmax-esp)/2, 'esp': esp, 'lengthRound': defaultStartEndCages['lengthRound']})

	elif (L > defaultStartEndCages['lengthMin']):
		Ltotal = L
		if (pan.startChild.length > 0):
			Ltotal -= esp
		if (pan.endChild.length > 0):
			Ltotal -= esp
		childrenList = getChildCourantList(pan,{'start': 0.0,	'end': 0.0, 'Ln': Ltotal, 'esp': esp, 'lengthRound': 0})

		# if (pan.startChild.length == 0) & (pan.endChild.length == 0):
		# 	childrenList = getChildCourantList(pan,{'start': 0.0,	'end': 0.0, 'Ln': L, 'esp': esp, 'lengthRound': 0})
		# elif (L-3*esp) < defaultStartEndCages['lengthMin']:
		# 	childrenList = getChildCourantList(pan,{'start': 0.0,	'end': 0.0, 'Ln': (L-3*esp), 'esp': esp, 'lengthRound': 0})
		# else:	
		# 	childrenList = getChildCourantList(pan,{'start': 0.0,	'end': 0.0, 'Ln': (L-3*esp), 'esp': esp, 'lengthRound': 0})
	return childrenList
	# for child in childrenList:
	# 	pan.childrenList.append(cage({
	# 		'type': "current",
	# 		'parentId': pan.id,
	# 		'parent': pan,
	# 		'length': round(child['L'],3),
	# 		'ASpm': pan.ASpm,
	# 		'AIpm': pan.AIpm,
	# 		'rotZ': pan.rotZ,
	# 		'vector': pan.vector,
	# 		'x': pan.startChild.end.x,
	# 		'y': pan.startChild.end.y,
	# 	}))
	# 	pan.childrenList[len(pan.childrenList)-1].offset(child['off'])