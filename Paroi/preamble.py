# -*- coding: utf-8 -*-
import sys
def texPreTermes(matchobj, termes):
	if matchobj.group(1) in termes:
		# print(matchobj.group(1))
		return termes[matchobj.group(1)]
		# return re.sub(r"(-?\d+(\.\d*)?((e|E)(\+|-)\d+)?)", lambda func: texNumber(func), txt)
	else:
		return matchobj.group(1)

def getPreTermes(txt, termes):
	import re

	pattern= r'<<<([a-zA-Z0-9_]+)>>>'
	# pattern= r'<<<(\S+)>>>'
	return re.sub(pattern, lambda func: texPreTermes(func, termes), txt)
	# return txt

def updatePreamble(fileNameTex0):
	
	cmd = 'pdftex -ini -jobname="' + fileNameTex0[:-4] + '" "&pdflatex" mylatexformat.ltx "' + fileNameTex0 + '"'

	import subprocess
	# cmd = "\"C:/Program Files (x86)/RIDO424/RIDO/RIDO.exe\" " + "\"" + rido + "\""
	# cmd = "\"C:/Program Files (x86)/RIDO424/RIDO/RIDEX.exe\" " + "\"" + rido + "\""
	print(cmd)
	proc = subprocess.Popen(cmd)
	proc.communicate()
	retcode = proc.returncode
	# print("File " + rido + " recalculated.")

def preamble(param, paroiName):
	from Parser.CSV.readSolCSVRido import updateRIDO
	from readCsv import readCsvJson
	coupesList = readCsvJson(param['panneautage'][paroiName]['coupesCsv'], startLine=2, keyLine=1, colkey=1, delimiter=",", text=True)
	# for coupeName in param['panneautage'][paroiName]['coupes'].keys():
	
	projetName = sys.argv[1]
	version = sys.argv[2] + '/'
	paroiName = sys.argv[3]

	folder = "C:/Users/mnnguyen/Documents/Gcpm/users/ngoc2012/"

	projetDir = folder + projetName
	projetVerDir = projetDir + '/' + version

	# "NoteCoupe"
	noteName = sys.argv[5]
	# filename = "0-preamble"
	fileName = sys.argv[6]
	folderName = projetVerDir + "notes/" + noteName + "/"
	fileNameTex = folderName + fileName

	for coupeName in coupesList.keys():
		# paramCoupe = c['coupes']
		# print(coupesList[coupeName])
		if coupesList[coupeName]['note'] == "1":
			#fileNameTex0 = fileNameTex + '_' + coupeName + '.tex'
			fileNameTex0 = fileNameTex + '_COUPE' + coupesList[coupeName]['coupeName2'] + '.tex'
			from threading import Thread
			thread = Thread(target=updatePreamble(fileNameTex0))
			thread.start()

def preambleTxt(param, paroiName):
	from Parser.CSV.readSolCSVRido import updateRIDO
	from readCsv import readCsvJson
	coupesList = readCsvJson(param['panneautage'][paroiName]['coupesCsv'], startLine=2, keyLine=1, colkey=1, delimiter=",", text=True)
	# for coupeName in param['panneautage'][paroiName]['coupes'].keys():
	
	projetName = sys.argv[1]
	version = sys.argv[2] + '/'
	paroiName = sys.argv[3]

	folder = "C:/Users/mnnguyen/Documents/Gcpm/users/ngoc2012/"

	projetDir = folder + projetName
	projetVerDir = projetDir + '/' + version

	# "NoteCoupe"
	noteName = sys.argv[5]
	# filename = "0-preamble"
	fileName = sys.argv[6]
	folderName = projetVerDir + "notes/" + noteName + "/"
	fileNameTex = folderName + fileName
	# print(folderName)
	# print(fileNameTex)

	f = open(fileNameTex + '.tex', "r", encoding='utf-8')
	txt0 = f.read()
	for coupeName in coupesList.keys():
		# paramCoupe = c['coupes']
		# print(coupesList[coupeName])
		if coupesList[coupeName]['note'] == "1":
			# print(coupeName)
			import pathlib
			import datetime
			import os.path

			#fileNameTex0 = fileNameTex + '_' + coupeName + '.tex'
			fileNameTex0 = fileNameTex + '_COUPE' + coupesList[coupeName]['coupeName2'] + '.tex'
			# print(fileNameTex0)

			preTermes = coupesList[coupeName]
			
			for p in ['numero']:
				preTermes[p] = preTermes[p][1:]
				preTermes[p] = preTermes[p][:-1]

			# print(preTermes)

			txt = getPreTermes(txt0, preTermes)

			fTex = open(fileNameTex0, "w", encoding='utf-8')
			fTex.write(txt)
