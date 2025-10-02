# -*- coding: utf-8 -*-

# ==================================================
# DISPOSITION DES ARMATURES
# ==================================================
from BA.dispoParoi import dispoParoi
data = dispoParoi({
    'filename': r"new 1.txt",
    'loi': {
    	'lengthMaxBar': 12.0,	# m
    	'espacementMax': 25.0,	# cm
        'espacementMin': 17.0,	# cm
    	'recouvrement':	50.0,	# phi, HA20 => 1.0m
    	'Amin': 10.98,
    },
    'maille': 2,
    'ecart': 1000,
    'action': 'load',   # save or load
    'dispList': 
	[
		{
			'intro':    	'',
			'type':     	'table',
			# level: 1: parentAttr.attr[i], 2: parentAttr[i].attr
			'list': [
				{'attr': 'poids', 'level': 1, 'round': 2, 'width': 10, 'scale': 1, 'unite': True, 'legend': True},
                {'attr': 'LRmax', 'level': 1, 'round': 2, 'width': 10, 'scale': 1, 'unite': True, 'legend': True},
				{'attr': 'espacementList', 'level': 1, 'round': 2, 'width': 10, 'scale': 1, 'unite': True, 'legend': True},
				{'attr': 'At', 'level': 1, 'round': 2, 'width': 10, 'scale': 1, 'unite': True, 'legend': True},
			],
		},
	],
})

# from Core.display import display
# display(data)
# print data.espacementList

i = 163
data.getCombiArm(data.At[i], data.Af[i], data.combiTerre[i], data.combiFouille[i], data.espacementList[i])
print data.dispoTerre[0].poids + data.dispoFouille[0].poids
data.plotDispo(0, str(i))