# -*- coding: utf-8 -*-

def getEleStr(objValEle, eleParam):
	from six import string_types
	if not isinstance(objValEle, string_types):
	# if not isinstance(objValEle, basestring):
		objValEle *= eleParam['scale']
		if eleParam['round'] != None:
			objValEle = round(objValEle, eleParam['round'])
	return objValEle

def displayCLI(obj, dispList):
	if dispList == None:
		return False
		
	import re
	from Core.unite import getUnite
	from Core.attr import getChildAttr, getParentAttrTxt, getAttrLevel, getEleListAttrLevel, getLastChildAttrTxt
	
	from Core.Display.uniformTxtLen import uniformTxtLen
	from Core.Display.getTable import getTable
	from Core.Display.getLine import getLine

	txtAll = ''
	odsTable = []
	if len(dispList) == 0:
		return False
	
	for element in dispList:
		if 'show' in element.keys():
			if element['show'] == False:
				continue
		
		tableTxt = []

		# * ======================================================
		# TODO: Introduction
		if 'intro' in element.keys():
			print(element['intro'])
			txtAll += str(element['intro'] + '\n')

		# * ======================================================
		# TODO: Table
		if element['type'] in ['table', 'reTable']:
			eleList = []
			for ele in element['list']:
				show = True
				if 'show' in ele.keys():
					if ele['show'] == False:
						show = False
				if show:
					eleList.append(ele)
			
			table = getTable(obj, element)
			# print(table)
			jj = 0
			for row in table:
				txt = ""
				for j, cell in enumerate(row):
					txt += uniformTxtLen(str(cell), eleList[j]['width'])
				print(uniformTxtLen(str(jj),5)  + txt)
				jj += 1
				txtAll += str(txt + '\n')

		# * ======================================================
		# TODO: Line
		# for ele in element['list']:
		# 	show = True
		# 	if 'show' in ele.keys():
		# 		if ele['show'] == False:
		# 			show = False
		# 	if show:
		# 		if element['type'] == 'line':
		# 			txtAll0, valTxt = getLine(obj, ele)
		# 			txtAll += txtAll0

		for ele in element['list']:
			if element['type'] == 'line':
				# print(ele)
				txtAll0, valTxt = getLine(obj, ele)
				print(txtAll0)
				txtAll += txtAll0
		# if element['type'] in ['line']:
	
	return txtAll