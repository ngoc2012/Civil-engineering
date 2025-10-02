# -*- coding: utf-8 -*-

import os,sys, inspect
currentdir = os.path.dirname(os.path.abspath(inspect.getfile(inspect.currentframe())))

def getTable(obj, dispList):
	import re
	from Core.unite import getUnite
	from Core.attr import getChildAttr, getParentAttrTxt, getAttrLevel, getEleListAttrLevel, getLastChildAttrTxt

	# * ======================================================
	# TODO: Get attrList and first row
	table = []
	nElement = 0
	for element in dispList['list']:
		show = True
		if 'show' in element.keys():
			show = element['show']
		if show:
			nElement += 1
			# * ======================================================
			# TODO: Get parentAttr and attrChild
			# obj: pieuList
			# level: 0
			# "attr": "sectionP.out['COMP']['FOND'].ebMax"
			# parentAttr: pieuList[i]
			if element['level'] == 0:
				parentAttr = obj
			else:
				# obj: pieuList
				# level: 1
				# "attr": "sectionP.out['COMP']['FOND'].ebMax"
				# parentAttr: pieuList.sectionP[i]
				parentAttr = getChildAttr(obj,getAttrLevel(element['attr'], element['level']))
				# print(getAttrLevel(element['attr'], element['level']))
			# obj: pieuList
			# level: 0
			# "attr": "ebMax"
			attrChild = getLastChildAttrTxt(element['attr'])
			# print(parentAttr)

			# * ======================================================
			# TODO: Get unity
			unite = ""
			if hasattr(obj, "limite"):
				if element['unite']:
					if hasattr(parentAttr, "limite"):
						unite = getUnite(attrChild, parentAttr.limite)
					else:
						unite = ""
			# Scale value
			if element['scale'] != 1:
				import math
				unite =  unite + "." + "1e" + str(int(math.log10(element['scale'])))

			if len(unite) > 0:
				unite = '(' + unite + ')'

			# * ======================================================
			# TODO: Print out the first line
			# ? Remove ' [ ] from the attribute name
			txtAttrChild = re.sub(r"[\'\]\[]", '', attrChild)
			txtAttrChild = txtAttrChild[:(element['width']-1)]
			
			# Get rows
			if nElement == 1:
				table.append([])
				for j in range(len(parentAttr)):
					condition = True
					if 'condition' in dispList.keys():
						for cond in dispList['condition']:
							if not (getattr(parentAttr[j], cond['attr']) == cond['value']):
								condition = False
					if condition:
						table.append([])
			
			# First row
			table[0].append(txtAttrChild + unite)

			# * ======================================================
			# TODO: Print out the results
			nrow = 0
			for j in range(len(parentAttr)):
				
				# Show only elements with condition:
				# ? Ex: [{"attr": "arma", "value": true, "valide": false},]
				# * =======================================================
				# TODO: Get the condition to show
				condition = True
				if 'condition' in dispList.keys():
					for cond in dispList['condition']:
						if not (getattr(parentAttr[j], cond['attr']) == cond['value']):
							condition = False

				# * =======================================================
				# TODO: Get the column value of the object
				if condition:
					nrow += 1
					if element['level'] == 0:
						# print("getTable", obj[j], element['attr'])
						try:
							value = getChildAttr(obj[j],element['attr'])
						except KeyError as err:
							value = 0.0
							name = "undefined"
							if 'nom' in obj[j].__dict__.keys():
								name = obj[j].nom
							elif 'name' in obj[j].__dict__.keys():
								name = obj[j].name
							import time
							ts = time.time()
							import datetime
							st = datetime.datetime.fromtimestamp(ts).strftime('%Y-%m-%d %H:%M:%S')
							with open(currentdir + "/log.txt", "a") as f:
								f.write("{} KeyError: {}, obj: {}, element['attr']: {}\n".format(st, err, name, element['attr'])) 
							# print("KeyError: {0}, obj: {1}, element['attr']: {2}".format(err, name, element['attr']))
					else:
						# obj: pieuList
						# level: 1
						# "attr": "sectionP.out['COMP']['FOND'].ebMax"
						# parentAttr: pieuList.sectionP[i]
						value = getChildAttr(obj,getEleListAttrLevel(element['attr'], element['level'], j))

					# Scale value
					if (element['scale'] != 1) & (element['scale'] != None):
						value *= element['scale']
						
					if (element['round'] != None) & (not isinstance(value, str)):
						try:
							value = "%g" % round(value, element['round'])
						except TypeError as err:
							value = 0.0
							name = "undefined"
							if 'nom' in obj[j].__dict__.keys():
								name = obj[j].nom
							elif 'name' in obj[j].__dict__.keys():
								name = obj[j].name
							import time
							ts = time.time()
							import datetime
							st = datetime.datetime.fromtimestamp(ts).strftime('%Y-%m-%d %H:%M:%S')
							with open(currentdir + "/log.txt", "a") as f:
								f.write("{} KeyError: {}, obj: {}, element['attr']: {}\n".format(st, err, name, element['attr'])) 
							print("KeyError: {0}, obj: {1}, element['attr']: {2}".format(err, name, element['attr']))
						# if type(value) is float:
						# 	value = round(value, element['round'])
					table[nrow].append(value)
	
	# for i, row in enumerate(table):
	# 	if row == []:
	# 		table.pop(i)
	return table
