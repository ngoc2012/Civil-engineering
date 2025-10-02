# -*- coding: utf-8 -*-

def totcsvTable(table, valTable, param):
	txt = ""
	# print(valTable)
	total = dict()
	keysList = []
	# print(param['total'].keys())

	ncol = len(table[0])

	for tot in param['total'].keys():

		total[tot] = 0.0
		for row in valTable:
			rowVal = 1.0
			for attr in param['total'][tot]:
				if isinstance(attr, str):
					for i in range(ncol -1):
						if table[0][i] == attr:
							rowVal *= float(row[i])
				else:
					rowVal *= attr

			total[tot] += rowVal
	
	for i in range(ncol-1):
		if table[0][i] in param['total'].keys():
			txt += "	$" + str(round(total[table[0][i]],2)) + '$ &' 
		else:
			txt += "	 &" 
	
	if table[0][i] in param['total'].keys():
		txt += "	$" + str(round(total[table[0][i]],2)) + '$' + r"\\" + "\n"
	else:
		txt += r"\\" + "\n"
	
	return txt

def totTable(valTable, param):
	# print(valTable)
	total = dict()
	keysList = []
	# print(param['total'].keys())
	txt = ""
	for tot in param['total'].keys():

		total[tot] = 0.0
		for row in valTable:
			rowVal = 1.0
			for attr in param['total'][tot]:
				if isinstance(attr, str):
					for i in range(len(param['list'])-1):
						if param['list'][i]['attr'] == attr:
							rowVal *= float(row[i])
				else:
					rowVal *= attr

			total[tot] += rowVal
	
	for i in range(len(param['list'])-1):
		if param['list'][i]['attr'] in param['total'].keys():
			txt += "	$" + str(round(total[param['list'][i]['attr']],2)) + '$ &' 
		else:
			txt += "	 &" 
	
	if param['list'][i+1]['attr'] in param['total'].keys():
		txt += "	$" + str(round(total[param['list'][i+1]['attr']],2)) + '$' + r"\\" + "\n"
	else:
		txt += r"\\" + "\n"
	
	return txt
