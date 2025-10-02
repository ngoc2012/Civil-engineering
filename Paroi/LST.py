# -*- coding: utf-8 -*-

def LSTtex(filename):
	txt = ""
	txt += r"%&chapitres/notePreload" + "\n"
	txt += r"\begin{document}" + "\n"
	txt += r"\twocolumn" + "\n"
	txt += r"\begin{verbatim}" + "\n"
	with open(filename + '.LST', encoding='latin-1') as f:
		for line in f:
			txt += line
	txt += "\n"
	txt += r"\end{verbatim}" + "\n"
	txt += r"\end{document}"
	fTex = open(filename + '.tex', "w", encoding='utf-8')
	fTex.write(txt)
	print(filename + '.tex created')

def LSTpdf(param):

	from readCsv import readCsvJson
	coupesList = readCsvJson(param['panneautage'][paroiName]['coupesCsv'], startLine=2, keyLine=1, colkey=1, delimiter=",", text=True)

	from Note.Tex.latex import createPdf

	for coupeName in param['panneautage'][paroiName]['coupes'].keys():
		paramCoupe = param['panneautage'][paroiName]['coupes'][coupeName]
		# print(coupesList)
		if coupesList[coupeName]['calcul'] == "1":
			
			from threading import Thread
			thread = Thread(target=LSTtex(param['panneautage'][paroiName]['rido'] + '/' + coupeName))
			thread.start()

			thread = Thread(target=createPdf(param['panneautage'][paroiName]['rido'], coupeName, ["-interaction", "batchmode"]))
			thread.start()
