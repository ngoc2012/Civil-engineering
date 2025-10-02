# -*- coding: utf-8 -*-

from Note.Tex.texCoupeTypePlot import texCoupeTypePlot
from Note.Tex.getStyle import getStyle

def texVerifArmaPlot(param):
	from importJson import importJson
	j = importJson(param["filename"])
	# axis params
	# xlabel={$x$}, \n 
	# ylabel={$y$}, \n
	# ymin=-1, ymax=35, \n
	xmin = min([i[0] for i in j["graphData"]["faminTEE"]["data"]])
	xmax = -min([i[0] for i in j["graphData"]["faminFEE"]["data"]])
	ymin = min([i[1] for i in j["graphData"]["armaFFOND"]["data"]])
	ymax = max([i[1] for i in j["graphData"]["armaFFOND"]["data"]])

	txt = ""
	txt += "\pgfplotsset{ \
	tick label style={font=\\tiny}, \n \
	label style={font=\\tiny}, \n \
	legend style={font=\\tiny}, \n \
	}\n"

	txt += "\\begin{figure}[h!] \n \
	\\begin{tikzpicture} [baseline] \n \
		\\begin{axis} [\n \
			title=Arrêt des barres, \n \
			grid=both, \n \
			minor y tick num=1, \n \
			ymin=" + str(ymin) + ", ymax=" + str(ymax) + ", \n \
			width=" + str(param['width']) + "cm, height=" + str(param['height']) + "cm \n \
			] \n"
	
	style = {
		"ebmaxFFOND": {"color": "green", "style": "solid", "line width": "1pt"},
		"faminFEB": {"color": "blue", "style": "solid", "line width": "1pt"}, 
		"faminFEH": {"color": "orange", "style": "solid", "line width": "1pt"}, 
		"faminFEE": {"color": "purple", "style": "solid", "line width": "1pt"}, 
		"ebmaxTFOND": {"color": "green", "style": "solid", "line width": "1pt"}, 
		"faminTEB": {"color": "blue", "style": "solid", "line width": "1pt"}, 
		"faminTEH": {"color": "orange", "style": "solid", "line width": "1pt"}, 
		"faminTEE": {"color": "purple", "style": "solid", "line width": "1pt"}
	}

	# armaDispoF => armaFDispo
	coef = {
		"ebmaxFFOND": 100.0,
		"faminFEB": -1.0, 
		"faminFEH": -1.0, 
		"faminFEE": -1.0, 
		"ebmaxTFOND": -100.0, 
		"faminTEB": 1.0, 
		"faminTEH": 1.0, 
		"faminTEE": 1.0
	}

	# % absolute in pgfplots coordinates
	# print(xmin, xmax)
	txt +=	r"\node [anchor=north] at (axis cs: " + str(xmin) + "," + str(ymax) + r") {\large TERRE};" + "\n"
	txt +=	r"\node [anchor=north] at (axis cs: " + str(xmax) + "," + str(ymax) + r") {\large FOUIILE};" + "\n"

	# Amin = 16.7*
	# txt +=	"\\addplot["
	# txt += getStyle(styleBarDispo)
	# txt += "] coordinates { \n"

	# txt += "(" + str(line[0]) + ", " + str(line[1]) + ")\n"
	# txt += "(" + str(line[2]) + ", " + str(line[3]) + ")\n"
	# txt += "}; \n"

	# Armatures nécessaires
	for arma in style.keys():
		legend = arma[5:]

		if arma in j["graphData"].keys():
			txt +=	"\\addplot["
			txt += getStyle(style[arma])
			txt += "] coordinates { \n"

			for coor in j["graphData"][arma]["data"]:
				txt += "(" + str(coor[0]*coef[arma]) + ", " + str(coor[1]) + ")\n"
			txt += "}; \n \
					\\addlegendentry{" + legend + "} \n"
	
	style0 = {
		"barDispo": {"color": "black", "style": "dashed", "line width": "2pt"},
		"Amin": {"color": "black", "style": "loosely dotted", "line width": "1pt"}
	}
	
	limites = {
		"eb": {"style": {"color": "green", "style": "dashed", "line width": "1pt"}, "value": [-350.0, 350.0]},
		"faminEB": {"style": {"color": "blue", "style": "dashed", "line width": "1pt"}, "value": [-200.0, 200.0]},
		"faminEH": {"style": {"color": "orange", "style": "dashed", "line width": "1pt"}, "value": [-200.0, 200.0]},
		"faminEE": {"style": {"color": "purple", "style": "dashed", "line width": "1pt"}, "value": [-200.0, 200.0]}
	}

	# Amin et Bars disposés
	# for p in ['Amin', 'barDispo']:
	for key, item in limites.items():
		for v in item["value"]:
			if (v <= ymax) & (v > ymin):
				txt +=	"\\addplot["
				txt += getStyle(item["style"])
				txt += "] coordinates { \n"

				txt += "(" + str(v) + ", " + str(ymin) + ")\n"
				txt += "(" + str(v) + ", " + str(ymax) + ")\n"
				txt += "}; \n"

	# Bars text
# 	txt +=	"\\addplot[nodes near coords, only marks, \n \
# point meta=explicit symbolic] \n \
# table[meta=label] { \n \
#     x y label \n"
# 	for t in j["graphData"]["barTextDispo"]["text"]:
# 		txt += str(t["coordinate"][0]-1.0) + " " + str(t["coordinate"][1]-0.1) + r" {\scriptsize \rotatebox{90}{ $" + str(t["value"]) + r"$ }}" + "\n"
# 	txt += "};\n"

	txt +=	"\end{axis} \n \
	\end{tikzpicture} \n \
	\caption{Calcul de la section nécessaire et disposition des barres} \n \
	\label{Label} \n \
	\end{figure} \n "

	return txt
	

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
