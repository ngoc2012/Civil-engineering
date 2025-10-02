# -*- coding: utf-8 -*-

from Note.Tex.texCoupeTypePlot import texCoupeTypePlot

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

	#print(parentAttr)
	#print(obj.keys())
	#print(obj)
	txt = r"\begin{itemize}" + "\n" 
	for key, value in parentAttr.items():
		if key not in param['unlist']:
			if key in param['text']:
				keyTxt = param['text'][key]
			else:
				keyTxt = key

			if fl.fullmatch(str(value)):
				# txt += "\t" +  r"\item " + keyTxt + ": $" + str(getRound(value)) + '$\n'
				txt += "\t" +  r"\item " + keyTxt + ": $" + str(getRound(value)) + '$\n'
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
		if (len(number) == 0):
			return ""
		if (number[0] == "$") & (number[-1] == "$"):
			return number
		number = number.replace('_', '\_')
		# if "_" in number:
		# 	return  r"\begin{verbatim}" + number + r"\end{verbatim}"
		return re.sub(r"(-?\d+(\.\d*)?((e|E)(\+|-)\d+)?)", lambda func: texNumber(func), number)

	import numpy as np
	if isinstance(number, (np.floating, float)):
		if number == 0:
			return number
		import math
		# if (abs(number) < 0.01):
		# 	print("1", number)
		# print(abs(number))
		# if (abs(number) > 0.0) & (abs(number) < 1.0):
		n = 5
		if (abs(number) < 1.0):
			n = abs(round(math.log10(abs(number)))) + 2 
		roundValue0 = min(max(3 - round(math.log10(abs(number))), 0), n)
		roundValue = pow(10.0,roundValue0)

		# if (abs(number) < 0.01):
		# 	print(math.log10(abs(number)), round(math.log10(abs(number))), 3 - round(math.log10(abs(number))))
		# 	print("2", round(number*roundValue)/roundValue)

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

	# print("1234", param['list'])
	# Get all columns values
	if 'condition' in param.keys():
		left, operation, right = getCondition(param['condition'])
		col0 = getAttrKeyLevel(obj, left)
		cols = []
		if right[0] == "'":
			right = right[1:]
			right = right[:-1]
		else:
			right = getValue(right)
		# print("getCondition", left, operation, right)
		
		for p in param['list']:
			# print(p)
			# for i, val in enumerate(getAttrKeyLevel(obj, p)):
			# 	if compare(col0[i], operation, right):
			# 		cols.append(val)
			cols.append([val for i, val in enumerate(getAttrKeyLevel(obj, p)) if compare(col0[i], operation, right)])

	else:
		cols = [getAttrKeyLevel(obj, p) for p in param['list']]
		# print(param['list'])
		# try:
		# 	cols = [getAttrKeyLevel(obj, p) for p in param['list']]
		# except KeyError:
		# 	print("Oops!  That was no valid number.  Try again...")
		# 	print(param['list'])
	
	# if 'scale' in param.keys():
	# 	print(param["scale"])
	colorSup = {
		'avertiSup': 'magenta',
		'limiteSup': 'red',
	}

	changes = []
	for i, p in enumerate(param['list']):
		if 'scale' in param.keys():
			if p in param['scale'].keys():
				# if (i == param['list'].index(p)):
				# 	print(i, param['scale'][p])
				# 	for j in range(len(cols[i])):
				# 		cols[i][j] *= param['scale'][p]

				for j in range(len(cols[i])):
					# print(j, param['scale'][p])
					if cols[i][j] != 0:
						cols[i][j] *= param['scale'][p]
		
		if 'highlight' in param.keys():
			if p in param['highlight']:
				for j in range(len(cols[i])):
					# str0 = str(cols[i][j])
					# print(str0)
					# if (str0[0] == "$") & (str0[-1] == "$"):
					# 	str0 = r"$\mathbf{" + str0[0:][:-1] + r"}$"
					# 	# changes.append({
					# 	# 	'i': i,
					# 	# 	'j': j,
					# 	# 	# 'txt': r"\textbf{" + str(cols[i][j]) + r"}"
					# 	# 	'txt': 
					# 	# })
					# else:
					# 	str0 = r"\textbf{" + str(cols[i][j]) + r"}"

					if not isinstance(cols[i][j], str):
						str0 = r"$\mathbf{" + str(cols[i][j]) + r"}$"
					else:
						str0 = r"\textbf{" + str(cols[i][j]) + r"}"

					changes.append({
						'i': i,
						'j': j,
						'txt': str0,
						# 'txt': r"\textbf{" + str(cols[i][j]) + r"}"
						# 'txt': r"\mathbf{" + str(cols[i][j]) + r"}"
					})

		for k in colorSup.keys():
			if k in param.keys():
				if p in param[k].keys():
					# if (i == param['list'].index(p)):
					# 	print(i, param['scale'][p])
					# 	for j in range(len(cols[i])):
					# 		cols[i][j] *= param['scale'][p]

					for j in range(len(cols[i])):
						# print(j, param['scale'][p])
						if (cols[i][j] > param[k][p]):
							changes.append({
								'i': i,
								'j': j,
								'txt': r"\textcolor{" + colorSup[k] + r"}{\textbf{" + str(cols[i][j]) + r"}}"
							})
							# cols[i][j] = r"\textcolor{" + colorSup[k] + r"}{" + str(cols[i][j]) + r"}"
							# \textcolor{red}{$0,5$t/m²}
		
		

	for change in changes:
		cols[change['i']][change['j']] = change['txt'] 

	# Get rows by transmission cols
	# print(cols)
	table += [[getRound(c[i]) for c in cols] for i in range(len(cols[0]))]

	#print(param)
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
	#print("texVariable", matchobj.group(1))
	# print(note.projet['etats'])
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
	if note.preTermes == None:
		return matchobj.group(1)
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
	
	if len(table) == 1:
		print("Avertissement: Table", matchobj.group(1) , " n'a pas d'éléments.")
		return "", ""

	# print("length :", len(table))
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
	# print(txt)
	return re.sub(r'{{(\S+)}}', lambda func: texTermesTable(func, termes), txt)

def texLST(param):
	import os.path
	if not os.path.isfile(param["filename"]):
		print("File ", param["filename"], " does not exist")
	else:
		print(param["filename"])

	
	# 	stretch = param['stretch']
	# else:
	# 	stretch = 1.5

	txt = ""
	if "stretch" in param.keys():
		txt += r"{\setstretch{" + str(param['stretch']) + "}" + "\n"
	# txt += r"\newpage" + "\n"
	# txt += r"\begin{landscape}" + "\n"
	# txt += r"\twocolumn" + "\n"
	txt += r"\begingroup" + "\n"
	txt += r"\fontfamily{ppl}\fontsize{14}{16}\selectfont" + "\n"
	# txt += r"\setstretch{1.0}\fontfamily{pcr}\tiny\selectfont" + "\n"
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

	if "stretch" in param.keys():
		txt += r"\par}" + "\n"
	return txt

from Note.Tex.getStyle import getStyle

	

def texRidoGraphs(param):
	from os import listdir
	from os.path import isfile, join
	onlyfiles = [f for f in listdir(param['folder']) if isfile(join(param['folder'], f))]
	# print(param['folder'])
	# print(onlyfiles)
	# print(param['coupe'])
	maxPhase = 0
	txt = ""
	for fileName in onlyfiles:
		if ((param['coupe']+"-") in fileName) & ('PNG' in fileName):
			# print(fileName)
			# listPhases.append(fileName.split('.')[0].replace)
			maxPhase = max(maxPhase, int(fileName.split('.')[0].replace(param['coupe'] + "-", "")))
			

	if (maxPhase > 0):
		for i in [j for j in range(maxPhase)] + [-2]:
			txt += r"\begin{figure}[h!]" + "\n"
			txt += r"\centering" + "\n"
			txt += r'\includegraphics[width=0.9 \textwidth, height=0.7 \textheight, keepaspectratio]{{"'+ param['folder'].replace("\\", "/") + "/" + param['coupe'] + "-" + str(i+1) + "\"}.PNG}" + "\n"
			txt += r"\vspace{-0.5cm}" + "\n"
			txt += r"\end{figure}" + "\n"
			txt += r"\FloatBarrier" + "\n\n"
	
	# print(maxPhase)
	# print(listPhases)
	return txt

def texArrachement(param):
	from RIDOLSTdonnees import RIDOLSTdonnees
	paramCoupe = RIDOLSTdonnees(param["filename"])

	# from RIDOLSTtables import RIDOLSTtables
	# phases = RIDOLSTtables(LSTfileName, paramCoupe)
	import math

	tirants = [appui for appui in paramCoupe['appuis'] if appui['type'] == 'tirant']
	butons = [appui for appui in paramCoupe['appuis'] if appui['type'] == 'buton']
	dalles = [appui for appui in paramCoupe['appuis'] if appui['type'] == 'dalle']
	charges = paramCoupe['charges']
	couches = paramCoupe['couches']
	excavation = paramCoupe['excavation']
	ep = paramCoupe["param"]["Eppm"]

	# print(tirants)
	Ltirant = 0.0
	for tirant in tirants:
	    Ltirant = max(Ltirant, (tirant['Lu'] + tirant['Ls']/2.0)*math.cos(math.radians(tirant['angle'])))
	
	coteTerre = max(10.0, Ltirant + 2.0)
	for charge in charges:
	    if charge['cote'] == 'Gauche':
	        if charge['type'] == 'Boussinesq':
	            coteTerre = max(charge['d'] + 2.0, coteTerre)
	
	# print("Ltirant = ", Ltirant)
	
	coteFouille = 10.0

	scale = round(min(23.0/(paramCoupe["param"]["TN"] - paramCoupe["param"]["AIpmH"]), 17.0/(coteTerre + coteFouille + paramCoupe["param"]["Eppm"]))*1000.0)/1000.0

	# print("scale", scale)
	txt = ""
	txt += "\\begin{figure}[h!] \n \
	\\begin{tikzpicture}[scale=" + str(scale) + "] \n"
	style = {
		"PANNEAU": {"color": "black", "style": "solid", "line width": "1pt"},
		"PANNEAU_HATCH": {"pattern": "north west lines", "pattern color": "blue"},
		"PANNEAU_FICTIF": {"color": "black", "dash pattern": "on 3pt off 3pt", "line width": "0.5pt"},
		"PANNEAU_TEXT": {"anchor": "south west"},
		"EXCAVATION_TEXT": {"anchor": "south east"},
		"COUCHE_TEXT": {"anchor": "north west"},
		"NAPPE": {"color": "blue", "style": "solid", "line width": "1pt"},
	}

	styleBarDispo = {"color": "black", "style": "dashed", "line width": "2pt"}

	# Panneau réel
	txt += "\draw [" + getStyle(style["PANNEAU"]) + "] (0," + str(paramCoupe["param"]["AIpm"]) + ") rectangle (" + str(paramCoupe["param"]["Eppm"]) + "," + str(paramCoupe["param"]["ASpm"]) + ");\n"

	# Panneau hatch
	txt += "\draw [" + getStyle(style["PANNEAU_HATCH"]) + "] (0," + str(paramCoupe["param"]["AIpmH"]) + ") rectangle (" + str(paramCoupe["param"]["Eppm"]) + "," + str(paramCoupe["param"]["ASpm"]) + ");\n"

	# Panneau fictif
	txt += "\draw [" + getStyle(style["PANNEAU_FICTIF"]) + "] (0," + str(paramCoupe["param"]["ASpm"]) + ") rectangle (" + str(paramCoupe["param"]["Eppm"]) + "," + str(paramCoupe["param"]["TN"]) + ");\n"

	# Panneau niveaux
	for p in ["AIpmH", "AIpm", "ASpm", "TN"]:
		str0 = ""
		if (p == "AIpmH") & (paramCoupe["param"]["AIpmH"] != paramCoupe["param"]["AIpm"]):
			str0 = " (fiche hydraulique)"
		txt += "\draw [" + getStyle(style["PANNEAU_TEXT"]) + "] (" + str(paramCoupe["param"]["Eppm"]) + "," + str(paramCoupe["param"][p]) + ") node  {\\tiny $" + str(paramCoupe["param"][p]) + str0 + "$};\n"
	
	txt += "\draw (" + str(ep*0.5) + "," + str(paramCoupe["param"]["AIpm"]*0.5+paramCoupe["param"]["ASpm"]*0.5) + r") node  {\rotatebox{90}{\tiny Paroi $" + str(ep*100.0) + "$cm}};\n"
	
	# # Platine
	# msp.add_lwpolyline([(ep, buton['niveau'] - hPlatine/2.0), (ep + ePlatine, buton['niveau'] - hPlatine/2.0), (ep + ePlatine, buton['niveau'] + hPlatine/2.0), (ep, buton['niveau'] + hPlatine/2.0), (ep, buton['niveau'] - hPlatine/2.0)], dxfattribs={'layer':'APPUI_PROVISOIRE'})

	txt += "\draw [color=black, solid, line width=0.5pt, opacity=" + opacity + "] (" + str(ep) + "," + str(buton['niveau'] - hPlatine/2.0) + ") -- (" + str(ep + ePlatine) + "," + str(buton['niveau'] - hPlatine/2.0) + ") -- (" + str(ep + ePlatine) + "," + str(buton['niveau'] + hPlatine/2.0) + ") -- (" + str(ep + ePlatine) + "," + str(buton['niveau'] - hPlatine/2.0) + ") -- (" + str(ep) + "," + str(buton['niveau'] - hPlatine/2.0) + ");\n"

	# # Buton
	# msp.add_lwpolyline([(ep + ePlatine, buton['niveau'] + Dbuton/2.0), (coteFouille/2.0 - 0.5, buton['niveau'] + Dbuton/2.0)],dxfattribs={'layer': 'APPUI_PROVISOIRE'})
	# msp.add_lwpolyline([(ep + ePlatine, buton['niveau'] - Dbuton/2.0), (coteFouille/2.0 - 0.5, buton['niveau'] - Dbuton/2.0)],dxfattribs={'layer': 'APPUI_PROVISOIRE'})

	txt += "\draw [color=black, solid, line width=0.5pt, opacity=" + opacity + "] (" + str(ep + ePlatine) + "," + str(buton['niveau'] + Dbuton/2.0) + ") -- (" + str(coteFouille/2.0 - 0.5) + "," + str(buton['niveau'] + Dbuton/2.0) + ");\n"

	txt += "\draw [color=black, solid, line width=0.5pt, opacity=" + opacity + "] (" + str(ep + ePlatine) + "," + str(buton['niveau'] - Dbuton/2.0) + ") -- (" + str(coteFouille/2.0 - 0.5) + "," + str(buton['niveau'] - Dbuton/2.0) + ");\n"

	# sign = '-' if buton['niveau'] < 0.0 else '+'
	# msp.add_text(sign + str(buton['niveau']), dxfattribs={'layer': 'COTE', 'style': 'TEXT_STYLE', 'height': 0.35}).set_pos((ep+0.1,buton['niveau'] + 0.1), align='BOTTOM_LEFT')

	txt += "\draw [anchor=south west] (" + str(ep) + "," + str(buton['niveau']) + ") node  {\\tiny $" + str(buton['niveau']) + "$};\n"
	

	txt +="	\end{tikzpicture} \n \
	\caption{" + param["caption"] + "} \n \
	\label{Label} \n \
\end{figure} \n "

	return txt

from Note.Tex.texArmaPlot import texArmaPlot
from Note.Tex.texMomentPlot import texMomentPlot
from Note.Tex.texVerifArmaPlot import texVerifArmaPlot

def texTermesIndi(matchobj, obj, param):
	txt = ""
	csvTxt = ""
	# print(param['type'])
	if param['type'] == "ridoGraphs":
		txt = texRidoGraphs(param)

	if param['type'] == "LST":
		txt = texLST(param)

	if param['type'] == "armaPlot":
		txt = texArmaPlot(param)
	
	if param['type'] == "verifAmaPlot":
		txt = texVerifArmaPlot(param)

	if param['type'] == "momentPlot":
		txt = texMomentPlot(param)
	
	if param['type'] == "coupeType":
		txt = texCoupeTypePlot(param)
	
	if param['type'] == "arrachement":
		txt = texArrachement(param)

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
		# print(param)
		txt, csvTxt = texTable(matchobj, obj, param)
		# print(param['list'])
		if "csv" in param.keys():
			with open(param['csv'], "w", encoding='utf-8') as f:
				f.write(csvTxt)
			print("File csv: %s created" % param['csv'])
	
	# if param['type'] in ["plot"]:
	# 	from Note.Tex.Table.texPlot import texPlot
	# 	txt, csvTxt = texPlot(obj, param)
	
	return txt

def getVariables(matchobj, variables):
	
	# print(matchobj.group(1))
	# from Note.Tex.texTermes import texTermes
	# import re

	# =====================================
	# table
	# pattern = self.delimiters['series'][0] + r'(\w+)' + self.delimiters['series'][1]
	# print(variables[int(matchobj.group(1))])
	return variables[int(matchobj.group(1))]

def texTermes(matchobj, note):
	# print(matchobj)
	txt = ""

	from readCsv import readCsvJson, readCsvJsonStr, readCsvList

	import re
	pattern= r'\[\[(\d+)\]\]'

	if matchobj.group(1) in note.termes:
		print(matchobj.group(1), matchobj.group(2))
		param00 = note.termes[matchobj.group(1)]
		if 'type' not in param00.keys():
			param00['type'] = "line"
		
		if "json" in param00.keys():
			from Core.importJson import importJson
			obj = importJson(param00['json'])
		else:
			obj = note.projet

		param = {}
		if matchobj.group(2) != None:
			variables = matchobj.group(2)[1:][:-1].split(",")
			# print(variables)
			for k in param00.keys():
				if k in ["filename", "caption"]:
					param[k] = re.sub(pattern, lambda func: getVariables(func, variables), param00[k])
					# print(param[k])
				else:
					param[k] = param00[k]
		else:
			for k in param00.keys():
				param[k] = param00[k]

		if "series" in param.keys():
			# termesList = readCsvList(note.dir + "/" + param['series'], startLine=2, keyLine=1, delimiter=",")
			termesList = readCsvList(param['series'], startLine=2, keyLine=1, delimiter=",")
			for t in termesList:
				if t["calcul"] == 1:
					param0 = {}
					for k in param.keys():
						if isinstance(param[k], str):
							if k in ["spec", "list", "usecols", "unite", "series", "scale", "highlight", "stretch"]:
								param0[k] = param[k]
							else:
								# print(k, t)
								param0[k] = getTermesTable(param[k], t)
						else:
							param0[k] = param[k]

					# 'avertiSup': 'magenta',
					# 'limiteSup': 'red',
					if "start" in param.keys():
						# param0['intro'] = getTermesTable(param0['intro'], t)
						txt += getTermesTable(param0['start'], t) + "\n"

					for k in ["highlight", "scale", "limiteSup", "limiteInf"]:
						if k in param0.keys():
							for key in list(param0[k].keys()):
								key0 = getTermesTable(key, t)
								param0[k][key0] = param0[k][key]
						# print(param0)
					if "list" in param0.keys():
						param0['list'] = []
						for l in param['list']:
							param0['list'].append(l)
						for i, l in enumerate(param0['list']):
							param0['list'][i] = getTermesTable(l, t)
						# print(param0['list'])

					if "intro" in param.keys():
						txt += getTermesTable(param0['intro'], t) + "\n"

					# print(param0)
					txt += texTermesIndi(matchobj, obj, param0)
					
					txt += "\n"
					if "end" in param.keys():
						# param0['intro'] = getTermesTable(param0['intro'], t)
						txt += getTermesTable(param0['end'], t) + "\n"

					txt += "\n\FloatBarrier\n"
		else:
			txt = texTermesIndi(matchobj, obj, param)

	return txt
