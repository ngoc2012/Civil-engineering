# -*- coding: utf-8 -*-

from Note.Tex.texTermes import getRound

def contents(table, param, startRow = 1):
	nrow = len(table)
	ncol = len(table[0])

	import re
	fl = re.compile(r"-?\d+(\.\d*)?((e|E)(\+|-)\d+)?")

	import re
	valTable = []
	# Table contents
	txt = "\hline\n"
	csvTxt = ""
	for row in range(startRow, nrow):
		txt0 = []
		for col in range(ncol):
			round0 = None
			if "round" in param.keys():
				for attr in param['round']:
					if param['type'] == "table":
						if param['list'][col]['attr'] == attr['attr']:
							round0 = attr['round']
					elif param['type'] == "csvtable":
						if table[0][col] == attr['attr']:
							round0 = attr['round']
			if round0 == None:
				txt0.append(table[row][col])
			else:
				txt0.append(round(float(table[row][col]), round0))

		# txt += ''.join(["	$" + str(txt0[col]) + '$ &' for col in range(ncol-1)])
		# txt += "	$" + str(txt0[ncol-1]) + '$' + r"\\" + "\n"

		for col, s in enumerate(txt0):
		# for col in range(ncol):
			endline = ' & '
			if col == (ncol - 1):
				endline = r"\\" + "\n"
			
			# if fl.fullmatch(str(s)):
			# 	startline = "	$" + str(s) + '$'
			# else:
			# 	startline = "	 " + str(s)
			# startline = getRound(s)

			startline = s

			if type(s) is str:
				# if (not re.match('[+-]?([0-9]*[.])?[0-9]+', s)) & ('_' not in s):
				# 	startline = s
				# print(s)
				no_special = True
				try:
					s.encode('ascii')
				except UnicodeEncodeError:
					no_special = False
					# print(s)
					startline = s
			else:
				startline = "$" + str(startline) + "$"

			txt += ''.join([startline, endline])

		txt += "\hline\n"

		csvTxt += ''.join([str(txt0[col]).replace('$', '') + ',' for col in range(ncol)])  + "\n"

		valTable.append([])
		for col in range(ncol):
			valTable[len(valTable)-1].append(table[row][col])
	# print(valTable)
	# print(table)
	# print(txt)
	return txt, valTable, csvTxt
