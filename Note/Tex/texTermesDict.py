# -*- coding: utf-8 -*-

def getKeysValue(data, attr):
	keys = attr.split('.')
	val = data[keys[0]]
	for i,key in enumerate(keys):
		if i > 0:
			val = val[key]
	return val

def getTxt(val, roundVal):
	if roundVal != None:
		txt = str(round(val, roundVal))
	else:
		txt = str(val)
	return txt

def getObjList(data, attr):
    obj = []
    for a in attr.split(','):
    	data0 = getKeysValue(data, a)
    	# print(data0)
    	if isinstance(data0, dict):
    		obj += [data0[k] for k in data0.keys()]
    	elif type(value) is list:
    		obj += data0
    return obj

def getTable(data, obj, param):
    table = []
    table.append([l['attr'] for l in param['list']])
    for i,o in enumerate(obj):
    	row = []
    	for p in param['list']:
    		row.append(getTxt(getKeysValue(o, p['attr']), p['round']))
    	table.append(row)
    return table

def table2csv(table, filename):
    txt = ""
    for row in table:
        txt += ','.join([str(r) for r in row])
        txt += '\n'
    with open(filename, "w") as f:
        f.write(txt)
    print("File csv: %s created" % filename)

def texTermesDict(matchobj, termes, data):
	
	txt = ""

	print(matchobj.group(1))
	if matchobj.group(1) in termes.keys():
		param = termes[matchobj.group(1)]
		# print(param)
		if 'type' not in param.keys():
			param['type'] = "line"
			txt = getTxt(getKeysValue(data, param['attr']), param['round'])
		
		if param['type'] in ["csvtable", "table"]:
			# print(matchobj.group(1))
			# if "show" in param['spec']:
			# 	from Core.Display.displayCLI import displayCLI
			# 	displayCLI(obj, [param])

			if param['type'] == "csvtable":
				from Note.Tex.Table.texCSVtable import texCSVtable
				table = texCSVtable(matchobj, obj, param)
			else:
				# from Core.Display.getTable import getTable
				# table = getTable(obj, param)
				# print(table)
				
				# Get objects list
				obj = getObjList(data, param['object'])
				table = getTable(data, obj, param)
				# print(table)

			param['spec'] = param['spec'].split(',')

			if "long" in param['spec']:
				from Note.Tex.Table.texLongTable import texLongTable
				txt, csvTxt = texLongTable(table, param)
			elif "multicols" in param['spec']:
				from Note.Tex.Table.texMulticols import texMulticols
				txt, csvTxt = texMulticols(table, param)
			else:
				from Note.Tex.Table.texTable import texTable
				txt, csvTxt = texTable(table, param)
		
		if param['type'] in ["plot"]:
			from Note.Tex.Table.texPlot import texPlot
			txt, csvTxt = texPlot(obj, param)
		
		if "csv" in param.keys():
			# print(csvTxt)
			with open(param['csv'], "w") as f:
				f.write(csvTxt)
			print("File csv: %s created" % param['csv'])
			
	return txt