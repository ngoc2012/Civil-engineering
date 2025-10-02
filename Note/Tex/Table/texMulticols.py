# -*- coding: utf-8 -*-

def texMulticols(table, param):
	from Note.Tex.Table.colTxt import colTxt
	from Note.Tex.Table.contents import contents
	from Note.Tex.Table.totTable import totTable, totcsvTable
	
	txt = r"\begin{multicols*}{2}" + "\n"
	txt += "\TrickSupertabularIntoMulticols\n"
	txt += r"\begin{center}" + "\n"
	if "size" in param.keys():
		txt += "\\" + param['size'] + "\n"
	
	ncol = len(table[0])
	valTable = []
	txt += "\\topcaption{" + param['caption'] + "}\n"
	txt += "\\tablefirsthead{\n"
	txt += "	\hline\n"

	# headTxt = ""
	# # First row
	# if "usecols" in param.keys():
	# 	headTxt += ''.join(["	$" + param['usecols'][col] + '$ &' for col in range(ncol-1)])
	# 	headTxt += "	$" + param['usecols'][ncol-1] + r"$\\" + "\n"
	# 	csvTxt = ''.join([param['usecols'][col] + ';' for col in range(ncol)])  + "\n"
	# else:
	# 	headTxt += ''.join(["	$" + table[0][col] + '$ &' for col in range(ncol-1)])
	# 	headTxt += "	$" + table[0][ncol-1] + r"$\\" + "\n"
	# 	csvTxt = ''.join([table[0][col] + ';' for col in range(ncol)])  + "\n"
	
	# # Units row
	# startRow = 1
	# if "unite" in param.keys():
	# 	if isinstance(param['unite'], list):
	# 		headTxt += ''.join(["	$" + param['unite'][col] + '$ &' for col in range(ncol-1)])
	# 		headTxt += "	$" + param['unite'][ncol-1] + r"$\\" + "\n"
	# 	elif param['unite']:
	# 		# row = 1
	# 		startRow = 2
	# 		headTxt += ''.join(["	$" + str(table[1][col]) + '$ &' for col in range(ncol-1)])
	# 		headTxt += "	$" + str(table[1][ncol-1]) + '$' + r"\\" + "\n"

	from Note.Tex.Table.startTable import startTable
	headTxt, csvTxt = startTable(table, param)

	txt += headTxt

	txt += "	\hline\n"
	txt += "	}\n"

	txt += "\\tablehead{\n"
	txt += "	\hline\n"
	txt += "	\multicolumn{" + str(ncol) + "}{|r|}{{" + param['caption'] + r" (continue)}}" + r"\\" + "\n"
	txt += "	\hline\n"
	txt += "	\hline\n"

	txt += headTxt

	txt += "	\hline\n"
	txt += "	}\n"

	txt += "\\tabletail{\n"
	txt += "	\hline\n"
	txt += "	\multicolumn{" + str(ncol) + "}{|r|}{{...continue sur la page suivante}}" + r"\\" + "\n"
	txt += "	\hline\n"
	txt += "	}\n"

	txt += "\\tablelasttail{\hline}\n"
	txt += "\\bottomcaption{" + param['caption'] + "}\n"
	txt += r"    \begin{supertabular}{|*{" + str(ncol) + colTxt(param) + "\n"

	txt0, valTable, csvTxt0 = contents(table, param, 1)
	txt += txt0
	csvTxt += csvTxt0

	if "total" in param.keys():
		if param['type'] == "table":
			txt += totTable(valTable, param)
		elif param['type'] == "csvtable":
			txt += totcsvTable(table, valTable, param)
		txt += "	\hline\n"

	txt += "	\end{supertabular}\n"
	txt += "\end{center}\n"
	txt += "\end{multicols*}\n"

	return txt, csvTxt

"""
Exemple:

\begin{multicols*}{2}
\TrickSupertabularIntoMulticols
\begin{center}
\tiny
\topcaption{Descentes de charges BET}
\tablefirsthead{
	\hline
	$Appui$ &	$Cas$ &	$Fx$ &	$Fy$ &	$N$\\
	$ $ &	$ $ &	$kN$ &	$kN$ &	$kN$\\
	\hline
	}
\tablehead{
	\hline
	\multicolumn{5}{|r|}{{Descentes de charges BET(continue)}}\\
	\hline
	\hline
	$Appui$ &	$Cas$ &	$Fx$ &	$Fy$ &	$N$\\
	$ $ &	$ $ &	$kN$ &	$kN$ &	$kN$\\
	\hline
	}
\tabletail{
	\hline
	\multicolumn{5}{|r|}{{...continue sur la page suivante}}\\
	\hline
	}
\tablelasttail{\hline}
\bottomcaption{Descentes de charges BET}
    \begin{supertabular}{|*{5}{c|}}
	\hline
	$C1$ &	$CRANE.MAX$ &	$0.0$ &	$0.0$ &	$0.0$\\\hline
	$C1$ &	$CRANE.MIN$ &	$-0.0$ &	$-1.0$ &	$-0.0$\\\hline
	$C1$ &	$DEAD$ &	$-0.0$ &	$104.0$ &	$1451.0$\\\hline
	$C1$ &	$LIVE.MAX$ &	$0.0$ &	$127.0$ &	$1569.0$\\\hline
	....s
	$C108$ &	$WIND2(+X)$ &	$-6.0$ &	$-3.0$ &	$-1.0$\\\hline
	$C108$ &	$WIND2(+Y)$ &	$-8.0$ &	$10.0$ &	$-1.0$\\\hline
	$C108$ &	$WIND2(-X)$ &	$1.0$ &	$-3.0$ &	$-3.0$\\\hline
	$C108$ &	$WIND2(-Y)$ &	$-8.0$ &	$-14.0$ &	$-3.0$\\\hline
	\end{supertabular}
\end{center}
\end{multicols*}

"""