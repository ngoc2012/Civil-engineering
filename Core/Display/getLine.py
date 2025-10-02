# -*- coding: utf-8 -*-

import os,sys, inspect
currentdir = os.path.dirname(os.path.abspath(inspect.getfile(inspect.currentframe())))

def getLine(obj, ele):
	import re
	from Core.unite import getUnite
	from Core.legend import getLegend
	from Core.attr import getChildAttr, getParentAttrTxt, getAttrLevel, getEleListAttrLevel, getLastChildAttrTxt

	txtAll = ""
	valTxt = ""
    # {
	# 	'intro':    "Armatures côté terre :",
	# 	'type':     'line',
	# 	'list': [
	# 		{'attr': 'poids', 'round': None, 'scale': [], 'unite': True, 'legend': True},
	# 		],
	# },
	
	# "obj": pieu
	# "attr": "sectionP.out['COMP']['FOND'].ebMax"
	# Get children attribute => "ebMax"
	attrChild = getLastChildAttrTxt(ele['attr'])

	# Get parent attribute
	# If the object has limite attribute
	# "obj": pieu
	# "attr": "diametre"
	# parentAttr: pieu
	if getParentAttrTxt(ele['attr']) == ele['attr']:
		parentAttr = obj
	# "obj": pieu
	# "attr": "sectionP.out['COMP']['FOND'].ebMax"
	# parentAttr: pieu.sectionP.out['COMP']['FOND'] => "ebMax"
	else:
		parentAttr = getChildAttr(obj,getParentAttrTxt(ele['attr']))

	# * ======================================================
	# TODO: Get legend and unity
	unite = ""
	legend = ""
	if hasattr(obj, "limite"):
		if ele['unite']:
			if hasattr(parentAttr, "limite"):
				unite = getUnite(attrChild, parentAttr.limite)
			else:
				unite = ""
		if ele['legend']:
			if hasattr(parentAttr, "limite"):
				legend = getLegend(attrChild, parentAttr.limite)
				# legend = legend.encode('utf8')	# decode('utf8') Because JSON string format
			else:
				legend = ""
			if legend != "":
				legend = legend + ' : '
	# Scale value
	if 'scale' in ele.keys():
		if ele['scale'] != 1:
			import math
			unite =  unite + "." + "1e" + str(int(math.log10(ele['scale'])))
	
	if len(unite) > 0:
		unite = '(' + unite + ')'

	objVal = getChildAttr(obj,ele['attr'])
	print(ele['attr'], objVal)
	if isinstance(objVal,dict):
		for key in objVal.keys():
			val = objVal[key]
			if 'round' in ele.keys():
				if ele['round'] != None:
					val = round(val, ele['round'])
			# print(legend + attrChild + '(' + key + ')' + " = " +  str(val) + ' ' + unite)
			txtAll += str(legend + attrChild + '(' + key + ')' + " = " +  str(val) + ' ' + unite + '\n')
			valTxt = str(val)
			# txt = legend + attrChild + '(' + key + ')' + " = " +  str(val) + ' ' + unite
			# txtAll += txt.encode('utf-8')
	else:
		val = objVal

		if 'scale' in ele.keys():
			# Scale value
			if (ele['scale'] != 1) & (ele['scale'] != None):
				val *= ele['scale']

		if 'round' in ele.keys():
			if ele['round'] != None:
				val = round(val, ele['round'])
		
		if 'legend' in ele.keys():
			if ele['legend']:
				print(legend)
		# print("%s = %s %s" % (attrChild, str(val), unite))
		txtAll += str(attrChild + " = " +  str(val) + ' ' + unite + '\n')
		valTxt = str(val)
		# txt = legend + attrChild + " = " +  str(val) + ' ' + unite
		# txtAll += txt.encode('utf-8')

	
	return txtAll, valTxt
