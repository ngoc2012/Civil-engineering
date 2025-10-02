# -*- coding: utf-8 -*-
def updateRIDOFile(folder, coupeName):
	import pathlib
	import datetime
	lstFile = pathlib.Path(folder + '/' + coupeName + '.LST')
	ridoFile = pathlib.Path(folder + '/' + coupeName + '.RIO')
	if (datetime.datetime.fromtimestamp(lstFile.stat().st_mtime) < datetime.datetime.fromtimestamp(ridoFile.stat().st_mtime)):
		fileRido = folder + '/' + coupeName + '.RIO'
		fileRido = fileRido.replace("/", "\\")
		from threading import Thread
		thread = Thread(target=updateRIDO(fileRido))
		thread.start()

def updateRIDO(param, paroiName):
	from Parser.CSV.readSolCSVRido import updateRIDO
	from readCsv import readCsvJson
	coupesList = readCsvJson(param['panneautage'][paroiName]['coupesCsv'], startLine=2, keyLine=1, colkey=1, delimiter=",", text=True)
	# for coupeName in param['panneautage'][paroiName]['coupes'].keys():
	for coupeName in coupesList.keys():
		# paramCoupe = c['coupes']
		if coupesList[coupeName]['calcul'] == "1":
			print(coupeName)
			import pathlib
			import datetime
			import os.path
			from threading import Thread
			if not os.path.isfile(param['panneautage'][paroiName]['rido'] + '/' + coupeName + '.LST'):
				thread = Thread(target=updateRIDO((param['panneautage'][paroiName]['rido'] + '/' + coupeName + '.RIO').replace("/", "\\")))
				thread.start()
			thread = Thread(target=updateRIDOFile(param['panneautage'][paroiName]['rido'], coupeName))
			thread.start()

