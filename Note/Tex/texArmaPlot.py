# -*- coding: utf-8 -*-

from Note.Tex.texCoupeTypePlot import texCoupeTypePlot
from Note.Tex.getStyle import getStyle

def texArmaPlot(param):
	from importJson import importJson
	j = importJson(param["filename"])
	# axis params
	# xlabel={$x$}, \n 
	# ylabel={$y$}, \n
	# ymin=-1, ymax=35, \n
	xmin = min([i[0] for i in j["graphData"]["armaTFOND"]["data"]])
	xmax = max([i[0] for i in j["graphData"]["armaFFOND"]["data"]])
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
	
	# color = 
	# solid, loosely dotted
	style = {
		"armaFFOND": {"color": "green", "style": "solid", "line width": "1pt"},
		"armaFSISM": {"color": "red", "style": "solid", "line width": "1pt"}, 
		"armaFACC": {"color": "red", "style": "solid", "line width": "1pt"}, 
		"armaFCARA": {"color": "blue", "style": "loosely dotted", "line width": "1pt"}, 
		"armaFEB": {"color": "blue", "style": "solid", "line width": "1pt"}, 
		"armaFEH": {"color": "orange", "style": "solid", "line width": "1pt"}, 
		"armaFEE": {"color": "purple", "style": "solid", "line width": "1pt"}, 
		"armaTFOND": {"color": "green", "style": "solid", "line width": "1pt"}, 
		"armaTSISM": {"color": "red", "style": "solid", "line width": "1pt"}, 
		"armaTACC": {"color": "red", "style": "solid", "line width": "1pt"}, 
		"armaTCARA": {"color": "blue", "style": "loosely dotted", "line width": "1pt"}, 
		"armaTEB": {"color": "blue", "style": "solid", "line width": "1pt"}, 
		"armaTEH": {"color": "orange", "style": "solid", "line width": "1pt"}, 
		"armaTEE": {"color": "purple", "style": "solid", "line width": "1pt"},
		"armaFDispo": {"color": "black", "style": "solid", "line width": "1pt"},
		"armaTDispo": {"color": "black", "style": "solid", "line width": "1pt"}
	}

	# armaDispoF => armaFDispo

	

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
				txt += "(" + str(coor[0]) + ", " + str(coor[1]) + ")\n"
			txt += "}; \n \
					\\addlegendentry{" + legend + "} \n"
	
	style0 = {
		"barDispo": {"color": "black", "style": "dashed", "line width": "2pt"},
		"Amin": {"color": "black", "style": "loosely dotted", "line width": "1pt"}
	}
	
	# Amin et Bars disposés
	for p in ['Amin', 'barDispo']:
		for line in j["graphData"][p]["lines"]:
			txt +=	"\\addplot["
			txt += getStyle(style0[p])
			txt += "] coordinates { \n"

			txt += "(" + str(line[0]) + ", " + str(line[1]) + ")\n"
			txt += "(" + str(line[2]) + ", " + str(line[3]) + ")\n"
			txt += "}; \n"

	# # Bars disposés
	# for line in j["graphData"]["barDispo"]["lines"]:
	# 	txt +=	"\\addplot["
	# 	txt += getStyle(styleBarDispo)
	# 	txt += "] coordinates { \n"

	# 	txt += "(" + str(line[0]) + ", " + str(line[1]) + ")\n"
	# 	txt += "(" + str(line[2]) + ", " + str(line[3]) + ")\n"
	# 	txt += "}; \n"

	# 352
	# Bars text
	txt +=	"\\addplot[nodes near coords, only marks, \n \
point meta=explicit symbolic] \n \
table[meta=label] { \n \
    x y label \n"
	for t in j["graphData"]["barTextDispo"]["text"]:
		txt += str(t["coordinate"][0]-1.0) + " " + str(t["coordinate"][1]-0.1) + r" {\scriptsize \rotatebox{90}{ $" + str(t["value"]) + r"$ }}" + "\n"
	txt += "};\n"

	txt +=	"\end{axis} \n \
	\end{tikzpicture} \n \
	\caption{Calcul de la section nécessaire et disposition des barres} \n \
	\label{Label} \n \
	\end{figure} \n "

	return txt

