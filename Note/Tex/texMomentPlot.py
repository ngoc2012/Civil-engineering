# -*- coding: utf-8 -*-

from Note.Tex.texCoupeTypePlot import texCoupeTypePlot
from Note.Tex.getStyle import getStyle

def texMomentPlot(param):
	from importJson import importJson
	j = importJson(param["filename"])
	# axis params
	# xlabel={$x$}, \n 
	# ylabel={$y$}, \n
	# ymin=-1, ymax=35, \n
	ymin = min([i[1] for i in j["graphData"]["momentMaxFOND"]["data"]+j["graphData"]["momentMinFOND"]["data"]])
	ymax = max([i[1] for i in j["graphData"]["momentMaxFOND"]["data"]+j["graphData"]["momentMinFOND"]["data"]])

	# print("ymin: ", ymin, "ymax: ", ymax)
	txt = ""
	txt += "\pgfplotsset{ \
	tick label style={font=\\tiny}, \n \
	label style={font=\\tiny}, \n \
	legend style={font=\\tiny}, \n \
	}\n"

	# txt += "\\begin{figure}[h!] \n \
	# \\begin{tikzpicture} [baseline] \n \
	# 	\\begin{axis} [\n \
	# 		title=Diagramme des moments, \n \
	# 		grid=both, \n \
	# 		minor y tick num=1, \n \
	# 		ymin=" + str(ymin) + ", ymax=" + str(ymax) + ", \n \
	# 		width=" + str(param['width']) + "cm, height=" + str(param['height']) + "cm \n \
	# 		] \n"
	
	txt += "\\begin{figure}[h!] \n \
	\\begin{tikzpicture} [baseline] \n \
		\\begin{axis} [\n \
			title=Diagramme des moments décalés, \n \
			grid=both, \n \
			minor y tick num=1, \n \
			ymin=" + str(ymin) + ", ymax=" + str(ymax) + ", \n \
			width=" + str(param['width']) + "cm, height=" + str(param['height']) + "cm, \n \
			legend pos=south east \n \
			] \n"

	# color = 
	# solid, loosely dotted
	# momentDecaleMaxACC
	# "data": [
    #     [
    #         5.181,
    #         26.1
    #     ],
	# momentDecaleMaxFOND
	# momentMaxCARA
	# momentMinACC
	style = {
		"momentMaxFOND": {"color": "green", "style": "loosely dotted", "line width": "1pt"},
		"momentMaxSISM": {"color": "red", "style": "loosely dotted", "line width": "1pt"}, 
		"momentMaxACC": {"color": "red", "style": "loosely dotted", "line width": "1pt"}, 
		"momentMaxCARA": {"color": "blue", "style": "loosely dotted", "line width": "1pt"}, 
		"momentMaxEB": {"color": "blue", "style": "loosely dotted", "line width": "1pt"}, 
		"momentMaxEH": {"color": "orange", "style": "loosely dotted", "line width": "1pt"}, 
		"momentMaxEE": {"color": "purple", "style": "loosely dotted", "line width": "1pt"}, 
		"momentMinFOND": {"color": "green", "style": "loosely dotted", "line width": "1pt"}, 
		"momentMinSISM": {"color": "red", "style": "loosely dotted", "line width": "1pt"}, 
		"momentMinACC": {"color": "red", "style": "loosely dotted", "line width": "1pt"}, 
		"momentMinCARA": {"color": "blue", "style": "loosely dotted", "line width": "1pt"}, 
		"momentMinEB": {"color": "blue", "style": "loosely dotted", "line width": "1pt"}, 
		"momentMinEH": {"color": "orange", "style": "loosely dotted", "line width": "1pt"}, 
		"momentMinEE": {"color": "purple", "style": "loosely dotted", "line width": "1pt"},
		"momentDecaleMaxFOND": {"color": "green", "style": "solid", "line width": "1pt"},
		"momentDecaleMaxSISM": {"color": "red", "style": "solid", "line width": "1pt"}, 
		"momentDecaleMaxACC": {"color": "red", "style": "solid", "line width": "1pt"}, 
		"momentDecaleMaxCARA": {"color": "blue", "style": "solid", "line width": "1pt"}, 
		"momentDecaleMaxEB": {"color": "blue", "style": "solid", "line width": "1pt"}, 
		"momentDecaleMaxEH": {"color": "orange", "style": "solid", "line width": "1pt"}, 
		"momentDecaleMaxEE": {"color": "purple", "style": "solid", "line width": "1pt"}, 
		"momentDecaleMinFOND": {"color": "green", "style": "solid", "line width": "1pt"}, 
		"momentDecaleMinSISM": {"color": "red", "style": "solid", "line width": "1pt"}, 
		"momentDecaleMinACC": {"color": "red", "style": "solid", "line width": "1pt"}, 
		"momentDecaleMinCARA": {"color": "blue", "style": "solid", "line width": "1pt"}, 
		"momentDecaleMinEB": {"color": "blue", "style": "solid", "line width": "1pt"}, 
		"momentDecaleMinEH": {"color": "orange", "style": "solid", "line width": "1pt"}, 
		"momentDecaleMinEE": {"color": "purple", "style": "solid", "line width": "1pt"},
	}

	# Diagramme des moments
	for moment in style.keys():
		legend = moment[6:].replace("Max", "")
		legend = legend.replace("Min", "")
		legend = legend.replace("Decale", "")

		if moment in j["graphData"].keys():
			txt +=	"\\addplot["
			txt += getStyle(style[moment])
			txt += "] coordinates { \n"

			for coor in j["graphData"][moment]["data"]:
				txt += "(" + str(coor[0]) + ", " + str(coor[1]) + ")\n"
			txt += "}; \n \
					\\addlegendentry{" + legend + "} \n"

	txt +=	"\end{axis} \n \
	\end{tikzpicture} \n \
	\caption{Diagramme des moments décalés} \n \
	\label{Label} \n \
	\end{figure} \n "

	return txt
