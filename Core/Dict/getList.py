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

def txt2List(txt, delimiter = ',', array=[]):
	if type(txt) is not str:
		return [txt]
	import re
	idList = []
	txtList = txt.split(delimiter)
	# print(txt)
	# print(array)
	# print(txtList)
	for txt0 in txtList:
		if re.fullmatch(r"\d+", txt0):
			# print(r"\d+")
			if int(txt0) not in idList:
				idList.append(int(txt0))
		elif re.fullmatch(r"-\d+", txt0):
			# print(r"-\d+")
			idList.append(array[int(txt0)])

		elif re.fullmatch(r"-?\d+:-?\d+", txt0):
			# print(r"-?\d+:-?\d+")
			txt1 = txt0.split(':')
			# print(int(txt1[0]), (int(txt1[1])+1))
			# print(array[int(txt1[0]):][:(int(txt1[1])+1)])
			if int(txt1[1]) == -1:
				idList += array[int(txt1[0]):]
			else:
				idList += array[int(txt1[0]):][:(int(txt1[1])+1)]
		elif re.fullmatch(r"\d+-\d+", txt0):
			# print(r"\d+-\d+")
			txt1 = txt0.split('-')
			
			for id0 in range(int(txt1[0]), int(txt1[1])+1):
				if id0 not in idList:
					idList.append(id0)
		
	return idList

def list2txt(a):
	if len(a) == 0:
		return ""
	# a = [1, 8, 3, 4, 5]
	b = sorted(a)
	b.append(b[-1]+2)
	txt = []
	bmin0 = max(b) + 1
	bmin = bmin0
	for i in range(len(b)-1):
		if b[i+1] - b[i] > 1:
			if bmin != bmin0:
				txt.append(str(bmin) + '-' + str(b[i]))
			else:
				txt.append(str(b[i]))
			bmin = bmin0
		else:
			bmin = min(b[i], bmin)
			# print(bmin)

	# print(','.join(txt))
		
	return ','.join(txt)