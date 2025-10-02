# -*- coding: utf-8 -*-

def texCSVtable(matchobj, obj, param):
	import pandas as pd
	
	d = ','
	
	if 'delimiter' in param.keys():
		d = param['delimiter']

	table = []
	from readCsv import readCsvList
	data = readCsvList(param['url'], startLine=2)
	for d in data:
		table.append([d[c] for c in param['usecols']])
	

	return table