# -*- coding: utf-8 -*-

def getChildStartEnd(parent, child):
    from Core.getVal import getVal
    for i, element in enumerate(['start', 'end']):
        getVal(child[i], {        
			'type': element,
			'ASpm': parent.ASpm,
			'AIpm': parent.AIpm,
			'rotZ': parent.rotZ,
			'vector': parent.vector,
            'parent': parent,
		})
        setattr(parent, element + 'Child', child[i])   # startChild, endChild

# def getPanStartEnd(edge, paroi):
#     for element in ['start', 'end']:
#         setattr(edge, element + 'Child', panneau({        # startChild, endChild
# 			'type': element,
# 			'ASpm': paroi.ASpm,
# 			'AIpm': paroi.AIpm,
# 			'epaisseur': paroi.epaisseur,
# 			'enrobage': paroi.enrobage,
# 			'rotZ': edge.rotZ,
# 			'vector': edge.vector,
# 			'parentId': edge.id,
# 			})
#         )
# # -*- coding: utf-8 -*-

# from Paroi.cage import cage

# def getCagesStartEnd(pan, paroi, epaisseur):
#     elements = ['start', 'end']
#     for ele in elements:
#         setattr(pan, ele + 'Child', cage({        # startChild, endChild
# 			'type': ele,
# 			'ASpm': pan.ASpm,
# 			'AIpm': pan.AIpm,
# 			'epaisseur': pan.epaisseur - 2*pan.enrobage/100,
# 			'enrobage': pan.enrobage,
# 			'rotZ': pan.rotZ,
# 			'vector': pan.vector,
# 			'parentId': pan.id,
# 			})
#         )