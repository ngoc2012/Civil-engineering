# -*- coding: utf-8 -*-


def texPage(param):
	from getList import txt2List
	txt = ""
	# print(param['Page'])

	rotation = ""
	if param['Angle'] != 0:
		rotation = ",angle=" + str(param['Angle'])

	for i in txt2List(str(param['Page'])):
		txt += "\includegraphics[page={" + str(i) + "}, width=" + str(param['Width']) +  r" \textwidth,height=" + str(param['Height']) +  r" \textheight,keepaspectratio" + rotation + r"]{{" + '"' + param['Folder'] + param['File'] + '"}.pdf}' + "\n"
		txt += "\\newpage\n"
	return txt

def texFigure(param):
	txt = r"\begin{figure}[h!]" + "\n"

	if param['SpaceTop'] != 0:
		txt += "\t" + r"\vspace{" + str(param['SpaceTop']) + "cm}" + "\n"

	txt += "\t" + "\centering" + "\n"

	#\includegraphics[page=1, clip, trim= 6.1cm 7.7cm 12cm 7.01cm, width=1.2 \textwidth,height=1.2 \textheight,keepaspectratio, angle=90]{{"/Users/mnnguyen/Documents/Gcpm/users/ngoc2012/Timbo/V4 -CHARGE ACTUALISEE-Model"}.pdf}

	rotation = ""
	if param['Angle'] != 0:
		rotation = ",angle=" + str(param['Angle'])

	txt += "\t" + "\includegraphics[page=" + str(param['Page']) + ", clip, trim= " + str(param['Left']) +  "cm " + str(param['Bottom']) +  "cm " + str(param['Right']) +  "cm " + str(param['Top']) +  "cm, width=" + str(param['Width']) +  r" \textwidth,height=" + str(param['Height']) +  r" \textheight,keepaspectratio" + rotation + r"]{{" + '"' + param['Folder'] + param['File'] + '"}.pdf}' + "\n"

	if param['SpaceBottom'] != 0:
		txt += "\t" + r"\vspace{" + str(param['SpaceBottom']) + "cm}" + "\n"

	if param['Caption'] != "":
		txt += "\t" + r"\caption{" + param['Caption'] + "}\n"

	txt += "\t" + r"\label{image-" + param['Terme'] + "}\n"
	txt += r"\end{figure}" + "\n" 

	return txt

def texSubFigure(param):
	txt = r"\begin{figure}[h!]" + "\n"

	if param['SpaceTop'] != 0:
		txt += "\t" + r"\vspace{" + str(param['SpaceTop']) + "cm}" + "\n"

	txt += "\t" + "\centering" + "\n"

	#\includegraphics[page=1, clip, trim= 6.1cm 7.7cm 12cm 7.01cm, width=1.2 \textwidth,height=1.2 \textheight,keepaspectratio, angle=90]{{"/Users/mnnguyen/Documents/Gcpm/users/ngoc2012/Timbo/V4 -CHARGE ACTUALISEE-Model"}.pdf}


	def subfigure(p):

		txt0 = ""

		txt0 += r"\begin{subfigure}{" + str(p['Width']) + r"\textwidth}" + "\n"
		rotation = ""
		if p['Angle'] != 0:
			rotation = ",angle=" + str(p['Angle'])

		# txt0 += "\t" + "\includegraphics[page=" + str(p['Page']) + ", clip, trim= " + str(p['Left']) +  "cm " + str(p['Bottom']) +  "cm " + str(p['Right']) +  "cm " + str(p['Top']) +  "cm, width=" + str(p['Width']) +  r" \textwidth,height=" + str(p['Height']) +  r" \textheight,keepaspectratio" + rotation + r"]{{" + '"' + p['Folder'] + p['File'] + '"}.pdf}' + "\n"

		# txt0 += "\t" + "\includegraphics[page=" + str(p['Page']) + ", clip, trim= " + str(p['Left']) +  "cm " + str(p['Bottom']) +  "cm " + str(p['Right']) +  "cm " + str(p['Top']) +  "cm, width=1.0" +  r" \textwidth,height=1.0" +  r" \textheight,keepaspectratio" + rotation + r"]{{" + '"' + p['Folder'] + p['File'] + '"}.pdf}' + "\n"
		
		# txt0 += "\t" + "\includegraphics[page=" + str(p['Page']) + ", clip, trim= " + str(p['Left']) +  "cm " + str(p['Bottom']) +  "cm " + str(p['Right']) +  "cm " + str(p['Top']) +  "cm, width=" + str(p['Width']) +  r" \linewidth,keepaspectratio" + rotation + r"]{{" + '"' + p['Folder'] + p['File'] + '"}.pdf}' + "\n"
		
		txt0 += "\t" + "\includegraphics[page=" + str(p['Page']) + ", clip, trim= " + str(p['Left']) +  "cm " + str(p['Bottom']) +  "cm " + str(p['Right']) +  "cm " + str(p['Top']) +  "cm, width=0.9" +  r" \linewidth,keepaspectratio" + rotation + r"]{{" + '"' + p['Folder'] + p['File'] + '"}.pdf}' + "\n"

		# if p['SpaceBottom'] != 0:
		# 	txt0 += "\t" + r"\vspace{" + str(p['SpaceBottom']) + "cm}" + "\n"

		if 'SubCaption' in p.keys():
			if p['SubCaption'] != "":
				txt0 += "\t" + r"\caption{" + p['SubCaption'] + "}\n"

		txt0 += "\t" + r"\label{image-" + p['Terme'] + "}\n"
		txt0 += r"\end{subfigure}" + "\n"

		return txt0

	# print(param['sub'])
	txt += subfigure(param)
	for p in param['sub']:
		txt += subfigure(p)

	if param['SpaceBottom'] != 0:
		txt += "\t" + r"\vspace{" + str(param['SpaceBottom']) + "cm}" + "\n"

	if param['Caption'] != "":
		txt += "\t" + r"\caption{" + param['Caption'] + "}\n"

	txt += "\t" + r"\label{image-" + param['Terme'] + "}\n"
	txt += r"\end{figure}" + "\n" 

	return txt

def texLine(obj, param):
	from Core.attr import getAttrKeyLevel
	return str(getAttrKeyLevel(obj, param['attr']))

def texList(obj, param):
	from Core.attr import getAttrKeyLevel
	# parentAttr = getAttr(obj, convertAttr(param['attr']))
	parentAttr = getAttrKeyLevel(obj, param['attr'])

	import re
	fl = re.compile(r"-?\d+(\.\d*)?((e|E)(\+|-)\d+)?")

	txt = r"\begin{itemize}" + "\n" 
	for key, value in parentAttr.items():
		if key not in param['unlist']:
			if key in param['text']:
				keyTxt = param['text'][key]
			else:
				keyTxt = key

			if fl.fullmatch(str(value)):
				txt += "\t" +  r"\item " + keyTxt + ": $" + str(value) + '$\n'
			else:
				txt += "\t" +  r"\item " + keyTxt + ": " + str(value) + '\n'
	txt += r"\end{itemize}" + "\n"
	return txt

def getObj(projet, param):
	from Core.attr import getChildAttr
	from getList import txt2List

	def getObj1(projet, param, i):
		if "attr" in param.keys():
			try:
				obj = projet[i]
			except IndexError:
				print("Note/Tex/texTermes: list index out of range: len(projet) = ", len(projet))
				print("Note/Tex/texTermes: i = ", i)
				raise SystemExit(0)
			
			# if hasattr(obj, 'nom'):
			# 	print("attr", obj.nom)
			
			# print("Note/Tex/texTermes/projet[param['id']]", projet[param['id']])
			# print("Note/Tex/texTermes/param['attr']", param['attr'])
			# obj = getChildAttr(projet[param['id']], param['attr'])
			return getChildAttr(projet[i], param['attr'])
		else:
			obj = projet[i]
			# if hasattr(obj, 'nom'):
			# 	print(obj.nom)
			return obj

	if "id" in param.keys():
		if type(param['id']) is str:
			return [getObj1(projet, param, i) for i in txt2List(param['id'])]
		else:
			return getObj1(projet, param, param['id'])
	else:
		return getChildAttr(projet, param['attr'])
	
	return False

import re
def getRound(number):
	# 'numpy.float64'
	# isinstance(np.float16(1), np.floating) or isinstance(1.0, (np.floating, float))
	# if type(number) is float:
	if isinstance(number, str):
		number = number.replace('_', '\_')
		# if "_" in number:
		# 	return  r"\begin{verbatim}" + number + r"\end{verbatim}"
		return re.sub(r"(-?\d+(\.\d*)?((e|E)(\+|-)\d+)?)", lambda func: texNumber(func), number)

	import numpy as np
	if isinstance(number, (np.floating, float)):
		if number == 0:
			return number
		import math
		# print(abs(number))
		roundValue0 = min(max(3 - round(math.log10(abs(number))), 0), 5)
		roundValue = pow(10.0,roundValue0)
		return round(number*roundValue)/roundValue
	
	return number

def removeBlankStartEnd(txt):
	if len(txt) == 0:
		return txt
	
	# End
	txt0 = list(txt)
	while txt0[-1] == " ":
		del txt0[-1]

	# Start
	while txt0[0] == " ":
		del txt0[0]
	
	return ''.join(txt0)

def getCondition(condition):
	operation = ""
	left = ""
	right = ""
	for o in ['==', '>', '<', '>=', '<=', '=>', '=<']:
		if o in condition:
			operation = o
			txt = condition.split(o)
			if len(txt) > 1:
				left = removeBlankStartEnd(txt[0])
				right = removeBlankStartEnd(txt[1])

	return left, operation, right

def compare(left, operation, right):
	if operation == "==":
		if left == right:
			return True
	if operation == ">":
		if left > right:
			return True
	if operation == "<":
		if left < right:
			return True
	if operation in [">=", "=>"]:
		if left >= right:
			return True
	if operation in ["<=", "=<"]:
		if left <= right:
			return True
	return False

def getValue(val):
	import re
	fl = re.compile(r"-?\d+(\.\d*)?((e|E)(\+|-)\d+)?")

	if fl.fullmatch(val):
		return float(val)
	else:
		return val

def getTable(obj, param):
	table = []
	from Core.attr import splitAttr, getAttrKeyLevel

	# Columns name
	table.append([splitAttr(p)[-1]['value'] for p in param['list']])
	for i in range(len(table[-1])):
		table[-1][i] = param['usecols'][i]

	# Get all columns values
	if 'condition' in param.keys():
		left, operation, right = getCondition(param['condition'])
		col0 = getAttrKeyLevel(obj, left)
		cols = []
		right = getValue(right)
		for p in param['list']:
			cols.append([val for i, val in enumerate(getAttrKeyLevel(obj, p)) if compare(col0[i], operation, right)])

	else:
		cols = [getAttrKeyLevel(obj, p) for p in param['list']]
	
	# if 'scale' in param.keys():
	# 	print(param["scale"])

	for i, p in enumerate(param['list']):
		if 'scale' in param.keys():
			if p in param['scale'].keys():
				# if (i == param['list'].index(p)):
				# 	print(i, param['scale'][p])
				# 	for j in range(len(cols[i])):
				# 		cols[i][j] *= param['scale'][p]

				for j in range(len(cols[i])):
					# print(j, param['scale'][p])
					cols[i][j] *= param['scale'][p]
	
	# Get rows by transmission cols
	table += [[getRound(c[i]) for c in cols] for i in range(len(cols[0]))]

	if "show" in param['spec']:
		if "caption" in param.keys():
			print("===================", param['caption'], "===================")

		widthMax = []
		cols = []
		for i in range(len(table[0])):
			cols.append([str(getRound(row[i])) for row in table])
			widthMax.append(max([len(txt) for txt in cols[-1]]))

		for i, row in enumerate(table):
			txt = ' '.join([col[i] + ''.join([' ' for i in range(widthMax[j] - len(col[i]))]) for j, col in enumerate(cols)])
			print(txt)
	
	return table

def texVariable(matchobj, note):
	from Core.attr import getAttrKeyLevel
	# print(matchobj.group(1))
	# return ""
	return str(getRound(getAttrKeyLevel(note.projet, matchobj.group(1))))

def texNumber(matchobj):
	if matchobj.group(1) != None:
		return "$" + matchobj.group(1) + "$"
	else:
		return None

def texEquation(txt):
	for t in ["\\", "_", "{"]:
		if (t in txt) & ("$" not in txt):
			# print("1", txt)
			return "$" + txt + "$"
	# print("2", txt)
	return re.sub(r"(-?\d+(\.\d*)?((e|E)(\+|-)\d+)?)", lambda func: texNumber(func), txt)
	# return txt

def texPreTermes(matchobj, note):
	if matchobj.group(1) in note.preTermes:
		# print(matchobj.group(1))
		return note.preTermes[matchobj.group(1)]
		# return re.sub(r"(-?\d+(\.\d*)?((e|E)(\+|-)\d+)?)", lambda func: texNumber(func), txt)
	else:
		return matchobj.group(1)

def texTable(matchobj, obj, param):
	if param['type'] == "csvtable":
		from Note.Tex.Table.texCSVtable import texCSVtable
		table = texCSVtable(matchobj, obj, param)
	else:
		# from Core.Display.getTable import getTable
		table = getTable(obj, param)
		# print(table)

	if "long" in param['spec']:
		from Note.Tex.Table.texLongTable import texLongTable
		txt, csvTxt = texLongTable(table, param)
	elif "multicols" in param['spec']:
		from Note.Tex.Table.texMulticols import texMulticols
		txt, csvTxt = texMulticols(table, param)
	else:
		from Note.Tex.Table.texTable import texTable
		txt, csvTxt = texTable(table, param)
	
	return txt, csvTxt

def texTermesTable(matchobj, termes):
	if matchobj.group(1) in termes.keys():
		return termes[matchobj.group(1)]
	else:
		return matchobj.group(1)

def getTermesTable(txt, termes):
	import re
	return re.sub(r'{{(\S+)}}', lambda func: texTermesTable(func, termes), txt)

def texLST(param):
	txt = ""
	txt += r"\newpage" + "\n"
	# txt += r"\begin{landscape}" + "\n"
	# txt += r"\twocolumn" + "\n"
	txt += r"\begingroup" + "\n"
	# txt += r"\fontfamily{ppl}\fontsize{14}{16}\selectfont" + "\n"
	txt += r"\fontfamily{pcr}\tiny\selectfont" + "\n"
	
	txt += r"\begin{verbatim}" + "\n"
	with open(param["filename"], encoding='latin-1') as f:
		for line in f:
			txt += line
	txt += "\n"
	txt += r"\end{verbatim}" + "\n"
	txt += r"\endgroup" + "\n"
	# txt += r"\onecolumn " + "\n"
	# txt += r"\end{landscape}" + "\n"
	return txt

def texArmaPlot(param):
	from importJson import importJson
	j = importJson(param["filename"])
	# axis params
	# xlabel={$x$}, \n 
	# ylabel={$y$}, \n
	# ymin=-1, ymax=35, \n
	ymin = min([i[1] for i in j["graphData"]["armaFFOND"]["data"]])
	ymax = max([i[1] for i in j["graphData"]["armaFFOND"]["data"]])

	txt = ""
	txt += "\pgfplotsset{ \
	tick label style={font=\\tiny}, \n \
	label style={font=\\tiny}, \n \
	legend style={font=\\tiny}, \n \
}"

	txt += "\\begin{figure} \n \
	\\begin{tikzpicture} [baseline] \n \
		\\begin{axis} [\n \
			title=Armatures, \n \
			minor y tick num=1, \n \
			ymin=" + str(ymin) + ", ymax=" + str(ymax) + ", \n \
			width=19cm, height=25cm \n \
			] \n"
	
	# color = 
	# solid, loosely dotted
	style = {
		"armaFFOND": {"color": "green", "style": "solid", "line width": "1pt"},
		"armaFACC": {"color": "red", "style": "solid", "line width": "1pt"}, 
		"armaFCARA": {"color": "blue", "style": "loosely dotted", "line width": "1pt"}, 
		"armaFEB": {"color": "blue", "style": "solid", "line width": "1pt"}, 
		"armaFEH": {"color": "orange", "style": "solid", "line width": "1pt"}, 
		"armaFEE": {"color": "purple", "style": "solid", "line width": "1pt"}, 
		"armaTFOND": {"color": "green", "style": "solid", "line width": "1pt"}, 
		"armaTACC": {"color": "red", "style": "solid", "line width": "1pt"}, 
		"armaTCARA": {"color": "blue", "style": "loosely dotted", "line width": "1pt"}, 
		"armaTEB": {"color": "blue", "style": "solid", "line width": "1pt"}, 
		"armaTEH": {"color": "orange", "style": "solid", "line width": "1pt"}, 
		"armaTEE": {"color": "purple", "style": "solid", "line width": "1pt"},
		"armaDispoF": {"color": "black", "style": "solid", "line width": "1pt"},
		"armaDispoT": {"color": "black", "style": "solid", "line width": "1pt"}
	}

	# armaDispoF => armaFDispo

	styleBarDispo = {"color": "black", "style": "dashed", "line width": "2pt"}

	def getStyle(param):
		i = 0
		txt = ""
		for s in param.keys():
			if i==0:
				txt += s + "=" + param[s]
			else:
				txt += "," + s + "=" + param[s]
			i += 1
		return txt

	# Armatures nécessaires
	for arma in style.keys():
		legend = arma[5:]
		txt +=	"\\addplot["
		txt += getStyle(style[arma])
		txt += "] coordinates { \n"

		for coor in j["graphData"][arma]["data"]:
			txt += "(" + str(coor[0]) + ", " + str(coor[1]) + ")\n"
		txt += "}; \n \
				\\addlegendentry{" + legend + "} \n"
	
	# Bars disposés
	for line in j["graphData"]["barDispo"]["lines"]:
		txt +=	"\\addplot["
		txt += getStyle(styleBarDispo)
		txt += "] coordinates { \n"

		txt += "(" + str(line[0]) + ", " + str(line[1]) + ")\n"
		txt += "(" + str(line[2]) + ", " + str(line[3]) + ")\n"
		txt += "}; \n"

	# 352
	# Bars text
	txt +=	"\\addplot[nodes near coords,only marks, \n \
point meta=explicit symbolic] \n \
table[meta=label] { \n \
    x y label \n"
	for t in j["graphData"]["barTextDispo"]["text"]:
		txt += str(t["coordinate"][0]) + " " + str(t["coordinate"][1]) + " $" + str(t["value"]) + "$\n"
	txt += "};\n"

	txt +=	"\end{axis} \n \
	\end{tikzpicture} \n \
	\caption{Calcul d'armatures} \n \
	\label{Label} \n \
	\end{figure} \n "

	return txt

def texCoupeTypePlot(param):
	from importJson import importJson
	j = importJson(param["filename"])
	# axis params
	# xlabel={$x$}, \n 
	# ylabel={$y$}, \n
	# ymin=-1, ymax=35, \n
	ymin = min([i[1] for i in j["graphData"]["armaFFOND"]["data"]])
	ymax = max([i[1] for i in j["graphData"]["armaFFOND"]["data"]])

	txt = ""
	txt += "\pgfplotsset{ \
	tick label style={font=\\tiny}, \n \
	label style={font=\\tiny}, \n \
	legend style={font=\\tiny}, \n \
}"

	txt += "\\begin{figure} \n \
	\\begin{tikzpicture} [baseline] \n \
		\\begin{axis} [\n \
			title=Armatures, \n \
			minor y tick num=1, \n \
			ymin=" + str(ymin) + ", ymax=" + str(ymax) + ", \n \
			width=19cm, height=12cm \n \
			] \n"
	
	# color = 
	# solid, loosely dotted
	style = {
		"armaFFOND": {"color": "green", "style": "solid", "line width": "1pt"},
		"armaFACC": {"color": "red", "style": "solid", "line width": "1pt"}, 
		"armaFCARA": {"color": "blue", "style": "loosely dotted", "line width": "1pt"}, 
		"armaFEB": {"color": "blue", "style": "solid", "line width": "1pt"}, 
		"armaFEH": {"color": "orange", "style": "solid", "line width": "1pt"}, 
		"armaFEE": {"color": "purple", "style": "solid", "line width": "1pt"}, 
		"armaTFOND": {"color": "green", "style": "solid", "line width": "1pt"}, 
		"armaTACC": {"color": "red", "style": "solid", "line width": "1pt"}, 
		"armaTCARA": {"color": "blue", "style": "loosely dotted", "line width": "1pt"}, 
		"armaTEB": {"color": "blue", "style": "solid", "line width": "1pt"}, 
		"armaTEH": {"color": "orange", "style": "solid", "line width": "1pt"}, 
		"armaTEE": {"color": "purple", "style": "solid", "line width": "1pt"},
		"armaDispoF": {"color": "black", "style": "solid", "line width": "1pt"},
		"armaDispoT": {"color": "black", "style": "solid", "line width": "1pt"}
	}

	# armaDispoF => armaFDispo

	styleBarDispo = {"color": "black", "style": "dashed", "line width": "2pt"}

	def getStyle(param):
		i = 0
		txt = ""
		for s in param.keys():
			if i==0:
				txt += s + "=" + param[s]
			else:
				txt += "," + s + "=" + param[s]
			i += 1
		return txt

	# Armatures nécessaires
	for arma in style.keys():
		legend = arma[5:]
		txt +=	"\\addplot["
		txt += getStyle(style[arma])
		txt += "] coordinates { \n"

		for coor in j["graphData"][arma]["data"]:
			txt += "(" + str(coor[0]) + ", " + str(coor[1]) + ")\n"
		txt += "}; \n \
				\\addlegendentry{" + legend + "} \n"
	
	# Bars disposés
	for line in j["graphData"]["barDispo"]["lines"]:
		txt +=	"\\addplot["
		txt += getStyle(styleBarDispo)
		txt += "] coordinates { \n"

		txt += "(" + str(line[0]) + ", " + str(line[1]) + ")\n"
		txt += "(" + str(line[2]) + ", " + str(line[3]) + ")\n"
		txt += "}; \n"

	# 352
	# Bars text
	txt +=	"\\addplot[nodes near coords,only marks, \n \
point meta=explicit symbolic] \n \
table[meta=label] { \n \
    x y label \n"
	for t in j["graphData"]["barTextDispo"]["text"]:
		txt += str(t["coordinate"][0]) + " " + str(t["coordinate"][1]) + " $" + str(t["value"]) + "$\n"
	txt += "};\n"

	txt +=	"\end{axis} \n \
	\end{tikzpicture} \n \
	\caption{Calcul d'armatures} \n \
	\label{Label} \n \
	\end{figure} \n "

	return txt

def texTermesIndi(matchobj, obj, param):
	txt = ""
	csvTxt = ""
	if param['type'] == "LST":
		txt = texLST(param)

	if param['type'] == "armaPlot":
		txt = texArmaPlot(param)
	
	if param['type'] == "coupeType":
		txt = texCoupeTypePlot(param)

	if param['type'] == "line":
		txt = texLine(obj, param)
	
	if param['type'] == "list":
		txt = texList(obj, param)
	
	if param['type'] == "figure":
		txt = texFigure(param)

	if param['type'] == "subfigure":
		# print(matchobj)
		txt = texSubFigure(param)
	
	if param['type'] == "page":
		txt = texPage(param)

	if param['type'] in ["csvtable", "table"]:
		txt, csvTxt = texTable(matchobj, obj, param)
	
	if param['type'] in ["plot"]:
		from Note.Tex.Table.texPlot import texPlot
		txt, csvTxt = texPlot(obj, param)
	
	return 
	# if param['type'] in ["csvtable", "table"]:
	if "csv" in param.keys():
		# print(csvTxt)
		with open(param['csv'], "w") as f:
			f.write(csvTxt)
		print("File csv: %s created" % param['csv'])
			
def texTermes(matchobj, note):
	# print(matchobj)
	txt = ""

	from readCsv import readCsvJson, readCsvJsonStr, readCsvList

	if matchobj.group(1) in note.termes:
		param = note.termes[matchobj.group(1)]
		if 'type' not in param.keys():
			param['type'] = "line"
		
		if "json" in param.keys():
			from Core.importJson import importJson
			obj = importJson(param['json'])
		else:
			obj = note.projet
		
		# 

		if param['type'] == "LST":
			if "series" in param.keys():
				txt = ""
				csvTxt = ""
				termesList = readCsvList(note.dir + "/" + param['series'], startLine=2, keyLine=1, delimiter=",")
				for t in termesList:
					if t["show"] == 1:
						# print("termes", t)
						param0 = {}
						for k in param.keys():
							param0[k] = param[k]
							
						param0['list'] = []
						for l in param['list']:
							param0['list'].append(l)

						param0['caption'] = getTermesTable(param0['caption'], t)
						param0['caption'] = getTermesTable(param0['caption'], t)

						# print("param", param)

						if "scale" in param0.keys():
							for key in list(param0["scale"].keys()):
								key0 = getTermesTable(key, t)
								param0["scale"][key0] = param0["scale"][key]
								# param0["scale"][key] = getTermesTable(param0['scale'][key], t)
							
							# print(param0["scale"])

						for i, l in enumerate(param0['list']):
							param0['list'][i] = getTermesTable(l, t)

						if "intro" in param.keys():
							txt += param['intro']

						# print("param0", param0)
						# txt0, csvTxt0 = texTable(matchobj, obj, param0)
						txt += texLST(param0) + "\n\FloatBarrier\n"
			else:
				txt = texLST(param)

		if param['type'] == "armaPlot":
			txt = texArmaPlot(param)
		
		if param['type'] == "coupeType":
			txt = texCoupeTypePlot(param)

		if param['type'] == "line":
			txt = texLine(obj, param)
		
		if param['type'] == "list":
			txt = texList(obj, param)
		
		if param['type'] == "figure":
			txt = texFigure(param)

		if param['type'] == "subfigure":
			# print(matchobj)
			txt = texSubFigure(param)
		
		if param['type'] == "page":
			txt = texPage(param)

		if param['type'] in ["csvtable", "table"]:

			# CHECCCCCKK
			print(matchobj.group(1))

			# if "show" in param['spec']:
			# 	from Core.Display.displayCLI import displayCLI
			# 	displayCLI(obj, [param])

			if "series" in param.keys():
				txt = ""
				csvTxt = ""
				termesList = readCsvList(note.dir + "/" + param['series'], startLine=2, keyLine=1, delimiter=",")
				for t in termesList:
					if t["show"] == 1:
						# print("termes", t)
						param0 = {}
						for k in param.keys():
							param0[k] = param[k]
						param0['list'] = []
						for l in param['list']:
							param0['list'].append(l)

						param0['caption'] = getTermesTable(param0['caption'], t)

						# print("param", param)

						if "scale" in param0.keys():
							for key in list(param0["scale"].keys()):
								key0 = getTermesTable(key, t)
								param0["scale"][key0] = param0["scale"][key]
								# param0["scale"][key] = getTermesTable(param0['scale'][key], t)
							
							# print(param0["scale"])

						for i, l in enumerate(param0['list']):
							param0['list'][i] = getTermesTable(l, t)

						# print("param0", param0)
						txt0, csvTxt0 = texTable(matchobj, obj, param0)
						txt += txt0 + "\n\FloatBarrier\n"
						csvTxt += csvTxt0
			else:
				txt, csvTxt = texTable(matchobj, obj, param)
		
		if param['type'] in ["plot"]:
			from Note.Tex.Table.texPlot import texPlot
			txt, csvTxt = texPlot(obj, param)
		
		# if param['type'] in ["csvtable", "table"]:
		if "csv" in param.keys():
			# print(csvTxt)
			with open(param['csv'], "w") as f:
				f.write(csvTxt)
			print("File csv: %s created" % param['csv'])
			
	return txt

