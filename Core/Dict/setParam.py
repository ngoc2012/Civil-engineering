# -*- coding: utf-8 -*-

# [
# 	{
# 		"id": {"start": 1, "end":2},
# 		"excentrement":0.139,
# 		"fck_eff": 26.92
# 	},
# 	{
# 		"id": {"start": 1, "end":12},
# 		"excentrement":0.1234,
# 		"fck_eff": 26.92
# 	}
# ]

from Core.Dict.getList import getList

def setParam(idKey, idVal, param):
	from Core.Dict.getDict import getDict
	pOutput = dict()
	for p in param:
		# inList = False

		idList = getList([p], idKey)
		
		if idVal in idList:
			for key in p.keys():
				if key not in [idKey, 'valide']:
					mustGetIt = True
					if 'valide' in p.keys():
						if not p['valide']:
							mustGetIt = False
					
					if mustGetIt:
						if key not in pOutput.keys():
							pOutput[key] = p[key]
						else:
							if isinstance(p[key], dict):
							    getDict(p[key], pOutput[key])
							else:
							    pOutput[key] = p[key]
					
	return pOutput
