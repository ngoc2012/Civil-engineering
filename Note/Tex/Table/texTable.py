# -*- coding: utf-8 -*-

def texTable(table, param):
	from Note.Tex.Table.contents import contents
	from Note.Tex.Table.totTable import totTable, totcsvTable
	
	position = ""
	if "position" in param.keys():
		position = "[" + param['position'] + "]"

	txt = r"\begin{table}" + position + "\n"
	if "size" in param.keys():
		txt += "\\" + param['size'] + "\n"
	txt += "\centering\n"

	ncol = len(table[0])
	
	colTxt = r"}{c|}}"

	txt += r"    \begin{tabular}{|*{" + str(ncol) + colTxt + "\n"
	txt += "	\hline\n"

	# # First row
	# if "usecols" in param.keys():
	# 	txt += ''.join(["	$" + param['usecols'][col] + '$ &' for col in range(ncol-1)])
	# 	txt += "	$" + param['usecols'][ncol-1] + r"$\\" + "\n"
	# 	csvTxt = ''.join([param['usecols'][col] + ';' for col in range(ncol)])  + "\n"
	# else:
	# 	txt += ''.join(["	$" + table[0][col] + '$ &' for col in range(ncol-1)])
	# 	txt += "	$" + table[0][ncol-1] + r"$\\" + "\n"
	# 	csvTxt = ''.join([table[0][col] + ';' for col in range(ncol)])  + "\n"
	
	# # Units row
	# startRow = 1
	# if "unite" in param.keys():
	# 	if isinstance(param['unite'], list):
	# 		txt += ''.join(["	$" + param['unite'][col] + '$ &' for col in range(ncol-1)])
	# 		txt += "	$" + param['unite'][ncol-1] + r"$\\" + "\n"

	# 	elif param['unite']:
	# 		row = 1
	# 		startRow = 2
	# 		txt += ''.join(["	$" + str(table[row][col]) + '$ &' for col in range(ncol-1)])
	# 		txt += "	$" + str(table[row][ncol-1]) + '$' + r"\\" + "\n"
	from Note.Tex.Table.startTable import startTable
	headTxt, csvTxt = startTable(table, param)
	txt += headTxt
	# print("csvTxt", csvTxt)

	# print(headTxt)
	txt0, valTable, csvTxt0 = contents(table, param, 1)
	txt += txt0
	csvTxt += csvTxt0

	from Note.Tex.Table.endTable import endTable
	txt += endTable(table, valTable, param)
	# if "total" in param.keys():
	# 	if param['type'] == "table":
	# 		txt += totTable(valTable, param)
	# 	elif param['type'] == "csvtable":
	# 		txt += totcsvTable(table, valTable, param)
	# 	txt += "	\hline\n"
	
	txt += "	\end{tabular}\n"
	txt += "\\vspace{-0.2cm}\n"
	txt += "\caption{" + param['caption'] + "}\n"
	# txt += "\\vspace{-0.8cm}\n"
	if 'vspaceEnd' in param:
		txt += "\\vspace{" + str(param['vspaceEnd']) + "cm}\n"
	else:
		txt += "\\vspace{-0.5cm}\n"
		
	txt += "\label{table:" + param['label'] + "}\n"
	txt += "\end{table}\n"

	return txt, csvTxt