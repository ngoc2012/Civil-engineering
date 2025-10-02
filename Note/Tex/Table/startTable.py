# -*- coding: utf-8 -*-

import re

def startTable(table, param):
	
	txt = ""
	
	# First row
	# if "usecols" in param['spec']:
	# 	txt += ''.join(["	$" + param['list'][col]['col'] + '$ &' for col in range(ncol-1)])
	# 	txt += "	$" + param['list'][ncol-1]['col'] + r"$\\" + "\n"
	# 	csvTxt = ''.join([param['list'][col]['col'] + ';' for col in range(ncol)])  + "\n"
	# print(table[0])
	# print()

	csvTxt = ""
	from Note.Tex.texTermes import texNumber, texEquation
	if "entete" in param.keys():
		txt += param['entete'] + "\n"
		
	if "usecols" in param.keys():
		ncol = len(param['usecols'])
		usecols = [texEquation(c) for c in param['usecols']]
		# usecols = param['usecols']
	else:
		ncol = len(table[0])
		usecols = [texEquation(c) for c in table[0]]
		# usecols =table[0]
	
	# print(usecols)
	# usecols = [texEquation(c) for c in usecols]

	txt += ''.join([" " + usecols[col] + ' &' for col in range(ncol-1)])
	txt += " " + usecols[ncol-1] + r"\\" + "\n"
	csvTxt += ''.join([param['usecols'][col] + ',' for col in range(ncol)])  + "\n"

	# Units row
	# startRow = 1
	if "unite" in param.keys():
		# if isinstance(param['unite'], list):
		ncol = len(param['unite'])
		unites = [texEquation(c) for c in param['unite']]
		txt += ''.join([" " + unites[col] + ' &' for col in range(ncol-1)])
		txt += " " + unites[ncol-1] + r"\\" + "\n"
		csvTxt += ''.join([param['unite'][col] + ',' for col in range(ncol)])  + "\n"
	
		# elif param['unite']:
		# 	row = 1
		# 	startRow = 2
		# 	txt += ''.join(["	$" + str(table[row][col]) + '$ &' for col in range(ncol-1)])
		# 	txt += "	$" + str(table[row][ncol-1]) + '$' + r"\\" + "\n"
	    
	return txt, csvTxt