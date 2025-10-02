# -*- coding: utf-8 -*-

def texPlot(obj, param):
	from Core.Display.getTable import getTable
	# print(obj)
	x = []
	y = []

	for lx in param['x']:
		x.append(getTable(obj, {"list": [lx]}))
	for ly in param['y']:
		y.append(getTable(obj, {"list": [ly]}))
	
	# x = getTable(obj, param['x'])
	# y = getTable(obj, param['y'])

	# print("\n")
	# print("\n")
	# print(len(x), len(x[0]), len(x[14]), len(x[258]))
	# print(len(y), len(y[0]), len(y[14]), len(y[258]))

# pgfplots


# \begin{tikzpicture}
#   \begin{axis}[
#       title={Temperature dependence of CuSO$_4\cdot$5H$_2$O solubility},
#       xlabel={Temperature [\textcelsius]},
#       ylabel={Solubility [g per 100 g water]},
#       xmin=0, xmax=100,
#       ymin=0, ymax=120,
#       xtick={0,20,40,60,80,100},
#       ytick={0,20,40,60,80,100,120},
#       legend pos=north west,
#       ymajorgrids=true,
#       grid style=dashed,
#   ]
  
#   \addplot[
#       color=blue,
#       mark=square,
#       ]
#       coordinates {
#       (0,23.1)(10,27.5)(20,32)(30,37.8)(40,44.6)(60,61.8)(80,83.8)(100,114)
#       };
#       \legend{CuSO$_4\cdot$5H$_2$O}
      
#   \end{axis}
#   \end{tikzpicture}

	position = ""
	if "position" in param.keys():
		position = "[" + param['position'] + "]"

	txt = r"\begin{figure}" + position + "\n"
	txt += r"	\begin{tikzpicture}" + "\n"
	txt += r"		\begin{axis}"
	# txt += "[" + "ymin=" + round() "ymax=" + "," + param['axis'] + "]\n"
	txt += "[" + param['axis'] + "]\n"

	csvTxt = "Cas,x,y\n"
	for i, lx in enumerate(x):
		ly = y[i]
		txt += r"			\addplot " + param['style'][i] + " coordinates {"
		for row in range(len(lx)-1):
			txt += "(" + lx[row+1][0] + "," + ly[row+1][0] + ") "
			csvTxt += param['legend'][i] + "," + lx[row+1][0] + "," + ly[row+1][0] + "\n"
		txt += "};\n"
	
	# for col in range(len(x[0])):
	# 	txt += r"			\addplot " + param['style'][col] + " coordinates {"
	# 	for row in range(len(x)-1):
	# 		# print(row, col)
	# 		txt += "(" + x[row+1][col] + "," + y[row+1][col] + ") "
	# 	txt += "};\n"
	
	txt += "			\legend{" + ', '.join(["$" + leg + "$" for leg in param['legend']]) + "}\n"
	txt += "		\end{axis}\n"
	txt += "	\end{tikzpicture}\n"
	txt += "	\caption{" + param['caption'] + "}\n"
	txt += "	\label{table:" + param['label'] + "}\n"
	txt += "\end{figure}"

	return txt, csvTxt
