# -*- coding: utf-8 -*-

# getList("id", pieuPerso)
def getList(param, idKey = None):
	idList = []
	
	for p in param:
		if idKey == None:
			p0 = p
		else:
			p0 = p[idKey]
		
		if isinstance(p0, list):
			for id0 in p0:
			    if id0 not in idList:
			        idList.append(id0)
		
		# "1-111,12" 111 inclu
		if isinstance(p0, str):
			idList0 = txt2List(p0, delimiter = ',')
			for id0 in idList0:
			    if id0 not in idList:
			        idList.append(id0)

		# {"start": 1, "end": 111} Nota: "end" non-inclu
		else:
			for id0 in range(p0['start'], p0['end']):
				if id0 not in idList:
					idList.append(id0)
		
	return idList

def txt2List(txt, delimiter = ','):
	if type(txt) is not str:
		return [txt]
	import re
	idList = []
	txtList = txt.split(delimiter)
	for txt0 in txtList:
		if re.fullmatch(r"\d+", txt0):
			if int(txt0) not in idList:
				idList.append(int(txt0))
		elif re.fullmatch(r"\d+-\d+", txt0):
			txt1 = txt0.split('-')
			for id0 in range(int(txt1[0]), int(txt1[1])+1):
				if id0 not in idList:
					idList.append(id0)
	return idList
