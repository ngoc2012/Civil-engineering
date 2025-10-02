# -*- coding: utf-8 -*-

def texLongTable(table, param):
	from Note.Tex.Table.colTxt import colTxt
	from Note.Tex.Table.contents import contents
	
	txt = r"\begin{center}" + "\n"
	if "size" in param.keys():
		txt += "\\" + param['size'] + "\n"

	ncol = len(table[0])

	txt += r"    \begin{longtable}{|*{" + str(ncol) + colTxt(param) + "\n"
	txt += "	\caption{" + param['caption'] + "}\n"
	txt += "	\label{table:" + param['label'] + r"}\\" + "\n"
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
	# print("csvTxt", csvTxt)

	txt += headTxt
	txt += "	\hline\n"
	txt += "	\endfirsthead\n"
	
	txt += r"	\multicolumn{" + str(ncol) + r"}{c}%" + "\n"
	txt += r"	{{\bfseries \tablename\ \thetable{} - " + param['caption'] + r" (continue)}} \\"
	txt += "	\hline\n"

	txt += headTxt

	txt += "	\hline\n" 
	txt += "	\endhead\n"
	
	txt += r"	\hline \multicolumn{" + str(ncol) + r"}{|r|}{{...continue sur la page suivante}} \\ \hline" + "\n"
	txt += "	\endfoot\n"

	txt += "	\hline\n"
	txt += "	\endlastfoot\n"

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
	
	txt += "	\end{longtable}\n"
	txt += "\end{center}\n"
	
	return txt, csvTxt

"""
Exemple:

\newpage
\begin{center}
\scriptsize
    \begin{longtable}{|*{12}{c|}}
	\caption{Vérification de l'acier des micropieux}
	\label{table:verifAcierMP}\\
	\hline
	$Appui$ &	$n_{pieux}$ &	$\phi$ &	$\sigma_{N,CAR}$ &	$\sigma_{N,FON}$ &	$\sigma_{N,ACC}$ &	$\sigma_{M,CAR}$ &	$\sigma_{M,FON}$ &	$\sigma_{M,ACC}$ &	$niv_{M=0}$ &	$niv_{M=0}$ &	$niv_{M=0}$\\
	$ $ &	$ $ &	$ $ &	$(MPa)$ &	$(MPa)$ &	$(MPa)$ &	$(MPa)$ &	$(MPa)$ &	$(MPa)$ &	$(CAR)$ &	$(FON)$ &	$(ACC)$\\
	\hline
	\endfirsthead
	\multicolumn{12}{c}%
	{{\bfseries \tablename\ \thetable{}Vérification de l'acier des micropieux(continue)}} \\	\hline
	$Appui$ &	$n_{pieux}$ &	$\phi$ &	$\sigma_{N,CAR}$ &	$\sigma_{N,FON}$ &	$\sigma_{N,ACC}$ &	$\sigma_{M,CAR}$ &	$\sigma_{M,FON}$ &	$\sigma_{M,ACC}$ &	$niv_{M=0}$ &	$niv_{M=0}$ &	$niv_{M=0}$\\
	$ $ &	$ $ &	$ $ &	$(MPa)$ &	$(MPa)$ &	$(MPa)$ &	$(MPa)$ &	$(MPa)$ &	$(MPa)$ &	$(CAR)$ &	$(FON)$ &	$(ACC)$\\
	\hline
	\endhead
	\hline \multicolumn{12}{|r|}{{...continue sur la page suivante}} \\ \hline
	\endfoot
	\hline
	\endlastfoot
	\hline
	$C19$ &	$6.0$ &	$0.2$ &	$258.2$ &	$365.8$ &	$230.5$ &	$187.4$ &	$337.3$ &	$135.6$ &	$-5.5$ &	$-6.5$ &	$-4.9$\\\hline
	$C20$ &	$6.0$ &	$0.2$ &	$239.3$ &	$339.2$ &	$212.3$ &	$132.3$ &	$235.3$ &	$120.8$ &	$-2.7$ &	$-4.5$ &	$-2.9$\\\hline
	$C21$ &	$6.0$ &	$0.2$ &	$250.7$ &	$356.1$ &	$222.1$ &	$146.7$ &	$264.7$ &	$131$ &	$-3.5$ &	$-4.7$ &	$-2.9$\\\hline
	...
	$C108$ &	$1.0$ &	$0.2$ &	$75.5$ &	$100.9$ &	$69.2$ &	$41.7$ &	$62.7$ &	$17.3$ &	$-2.3$ &	$-2.5$ &	$-1.9$\\\hline
	$HEB400$ &	$2.0$ &	$0.2$ &	$0$ &	$359.4$ &	$0$ &	$0$ &	$80.3$ &	$0$ &	$0$ &	$-2.5$ &	$0$\\\hline
	$HEB360$ &	$1.0$ &	$0.2$ &	$0$ &	$263$ &	$0$ &	$0$ &	$101.1$ &	$0$ &	$0$ &	$-2.7$ &	$0$\\\hline
	\end{longtable}
\end{center}

"""
