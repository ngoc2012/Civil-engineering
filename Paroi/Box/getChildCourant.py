# -*- coding: utf-8 -*-


def getChildCourant(parent, child):
    from Core.getVal import getVal
    getVal(child, {        
		'type': 'current',
		'ASpm': parent.ASpm,
		'AIpm': parent.AIpm,
		'rotZ': parent.rotZ,
		'vector': parent.vector,
        'parent': parent,
	})
    parent.childrenList.append(child)
			