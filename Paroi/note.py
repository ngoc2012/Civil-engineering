# -*- coding: utf-8 -*-
from Note.Tex.texTermes import getRound
from readCsv import readCsvJson, readCsvJsonStr, readCsvList
from Note.Tex.note import note
from importJson import importJson
# from readCsv import readCsvList
from Core.attr import getAttrKeyLevel

# import json
import os.path
import shutil

def texPreTermes0(txt, preTermes):
    for k, v in preTermes.items():
        txt = txt.replace("<<<" + k + ">>>", str(v))
    return txt

def getPreTermes(termes, preTermes):
    from Note.Tex.texTermes import texPreTermes
    import re

    for key in termes.keys():
        for key1 in termes[key].keys():
            if type(termes[key][key1]) is list:
                for i in range(len(termes[key][key1])):
                    if type(termes[key][key1][i]) is str:
                        termes[key][key1][i] = texPreTermes0(termes[key][key1][i], preTermes)
            elif (key1 in ["scale", "limiteSup"]):
                for k in list(termes[key][key1].keys()):
                    k0 = texPreTermes0(k, preTermes)
                    termes[key][key1][k0] = termes[key][key1][k]
            else:
                if type(termes[key][key1]) is str:
                    termes[key][key1] = texPreTermes0(termes[key][key1], preTermes)

    return termes


def getNotes(param, paroiName, coupesList, output):
	from tableJson import tableJson
	projetParam = tableJson(param)
	paroiParam = param['panneautage'][paroiName]
	for note1 in projetParam['notes']:
		# if note1['tex']:
		if 'series' in note1.keys():
			# noteList = readCsvList(param['projetFolder'] + 'notes/' + note1['nom'] + "/" + note1['series'], startLine=2, keyLine=1, delimiter=",")
			noteList = readCsvList(note1['series'], startLine=2, keyLine=1, delimiter=",")
			for note0 in noteList:
				
				note0['coupeName2'] = str(note0['coupeName2'])
				for p in ['indice', 'numero']:
					note0[p] = str(note0[p])
				# note0['indice'] = getRound(note0['indice'])

				if coupesList[note0['coupes']]['note'] == "1":
					# notei = {
					# 	# **note1,
					# 	**note0
					# }
					
					for key, item in note1.items():
						if key not in ['merge']:
							note0[key] = item

					#note0['nom'] = note0['coupes']
					note0['nom'] = "COUPE" + coupesList[note0['coupes']]['coupeName2']

					# Annuler réféférence
					note0['merge'] = {}
					note0['merge']['execute'] = note1['merge']['execute']
					note0['merge']['list'] = note1['merge']['list'] + []
					note0['merge']['output'] = note1['merge']['output'] + ""

					# print(notei)
					noteClasse = note(note0)
					if 'dir' not in note1.keys():
						noteClasse.dir =  param['projetFolder'] + 'notes/' + note1['nom']
					
					# print((note0['chapitres'].replace("‘", "\\\"")).replace("’", "\\\""))
					noteClasse.chapitres = note0['chapitres'].split("|")

					# print(noteClasse.chapitres[0])
					noteClasse.preTermes = note0
					# print(noteClasse.preTermes)
					
					# noteClasse.getSection()

					if "/" in note1['figures']:
						figuresFileName = note1['figures']
					else:
						figuresFileName = noteClasse.dir + '/' + note1['figures']
					
					with open(figuresFileName,encoding='utf-8') as f:
						txt = f.read()

					txt = noteClasse.getPreTermes(txt)
					for i in range(len(note0['merge']['list'])):
						note0['merge']['list'][i] = noteClasse.getPreTermes(note0['merge']['list'][i])

                    #print(note0['merge']['output'])
					#note0['merge']['output'] = noteClasse.getPreTermes(note0['merge']['output'])

					# print(note0['merge'])
					# print("paroiProjet->note->", note0['coupes'])
					# # <<<numero>>>-<<<indice>>> coupeName2
					# print(noteClasse.preTermes["numero"], noteClasse.preTermes["indice"], noteClasse.preTermes["coupeName2"])
					# print("paroiProjet->note->", notei['merge']['list'])
					# print("paroiProjet->note->", notei['merge']['output'])
					termes = importJson(noteClasse.dir + '/' + note1['termes'])
					# print("Termes : ", noteClasse.dir + '/' + note1['termes'])
					termes = getPreTermes(termes, note0)

					import json
					# print(termes)
					# print(json.dumps(termes, indent=4, sort_keys=True))

					# print(readCsvJsonStr(txt, startLine=2, keyLine=1, colkey=1, delimiter=","))
					figures = readCsvJsonStr(txt, startLine=2, keyLine=1, colkey=1, delimiter=",")

					for f in figures.keys():
						# print()
						if figures[f]['Page'] == "all":
							if os.path.isfile("C:" + figures[f]['Folder'] + figures[f]['File']+ ".pdf"):
								# print("C:" + figures[f]['Folder'] + figures[f]['File']+ ".pdf")
								# print(figures[f]['Page'])
								from PyPDF2 import PdfFileReader
								# "C:\Users\mnnguyen\Documents\Gcpm\users\ngoc2012\Gentilly\RIDO"
								pdf = PdfFileReader(open("C:" + figures[f]['Folder'] + figures[f]['File']+ ".pdf",'rb'))
								nPages = pdf.getNumPages()
								if nPages == 1:
									figures[f]['Page'] = "1"
								else:
									figures[f]['Page'] = "1-" + str(nPages)
								# print(figures[f]['Page'])
							else:
								next
								# print("File C:" + figures[f]['Folder'] + figures[f]['File']+ ".pdf does not exist")
					# print(readCsvJson(noteClasse.dir + '/' + note1['figures'], startLine=2, keyLine=1, colkey=1, delimiter=","))
					noteClasse.termes = {
						# **importJson(noteClasse.dir + '/' + note1['termes']),
						**termes,
						**figures
					}
					# print(readCsvJson(noteClasse.dir + '/' + note1['figures'], startLine=2, keyLine=1, colkey=1, delimiter=","))
					noteClasse.delimiters = note1['delimiters']
					noteClasse.param = note0
					#if "attr" in note0:
					#	attr = (note0['attr'].replace("‘", "'")).replace("’", "'")
					#	print(attr)
					#	#print(output["paroiJson"]['coupes'])
					#	if 'paroiJson' in output.keys():
					#		#if ('coupes' in output['paroiJson'].keys()) & (attr in output["paroiJson"]['coupes'].keys()):
					#		if 'coupes' in output['paroiJson'].keys():
					#			#print(output["paroiJson"]['coupes'])
					#			#print(output['coupes'])
					#			#print(getAttrKeyLevel(output['coupes'], attr))
					#			#print(getAttrKeyLevel(output["paroiJson"]['coupes'], attr))
					#			noteClasse.projet = {
                    #                **getAttrKeyLevel(output['coupes'], attr),
                    #                **getAttrKeyLevel(output["paroiJson"]['coupes'], attr)
                    #                }
					#	else:
					#		noteClasse.projet = getAttrKeyLevel(output['coupes'], attr)
					#	noteClasse.projet['coupes'] = output['coupes']
					#	# print("paroiProjet", getAttrKeyLevel(output['coupes'], attr)['etats'])
					#	# print("1", output['paroiJson'])
					#	# print("paroiProjet", noteClasse.projet['etats'])
					if note0["attr"] == 1:
						attr = "['" + coupesList[note0['coupes']]['coupes'] + "']"
						#print(output["paroiJson"]['coupes'])
						#print(output['coupes'][coupesList[note0['coupes']]['coupes']].keys())
						#print(output['coupes'][coupesList[note0['coupes']]['coupes']]['tirants'])
						if 'paroiJson' in output.keys():
							#if ('coupes' in output['paroiJson'].keys()) & (attr in output["paroiJson"]['coupes'].keys()):
							if 'coupes' in output['paroiJson'].keys():
								#print(output["paroiJson"]['coupes'])
								#print(attr)
								#print(output['coupes'])
								#print(getAttrKeyLevel(output['coupes'], attr))
								#print(getAttrKeyLevel(output["paroiJson"]['coupes'], attr))
								noteClasse.projet = {
                                    **getAttrKeyLevel(output['coupes'], attr),
                                    **getAttrKeyLevel(output["paroiJson"]['coupes'], attr)
                                    }
						else:
							noteClasse.projet = getAttrKeyLevel(output['coupes'], attr)
						noteClasse.projet['coupes'] = output['coupes']
						# print("paroiProjet", getAttrKeyLevel(output['coupes'], attr)['etats'])
						# print("1", output['paroiJson'])
						# print("paroiProjet", noteClasse.projet['etats'])
					else:
						noteClasse.projet = output
						# print(output['paroiJson'])
					# print("paroiProjet->note->getPdf")
					if note1['tex']:
						noteClasse.getTex()
						noteClasse.getTexFigure()
					noteClasse.getPdf()

		else:
			noteClasse = note(note1)
			if 'dir' not in note1.keys():
				# noteClasse.dir =  param['projetFolder'] + 'notes/' + note1['nom']
				noteClasse.dir = note1['folder']
			
			
			# noteClasse.figures = readCsvList(noteClasse.dir + '/' + note1['figures'])
			# noteClasse.termes = importJson(noteClasse.dir + '/' + note1['termes'])
			
			if "/" in note1['figures']:
				figuresFileName = note1['figures']
			else:
				figuresFileName = noteClasse.dir + '/' + note1['figures']
			
			# with open(figuresFileName,encoding='utf-8') as f:
			# 	txt = f.read()

			noteClasse.termes = {
				**importJson(noteClasse.dir + '/' + note1['termes']),
				**readCsvJson(figuresFileName, startLine=2, keyLine=1, colkey=1, delimiter=",")
			}
			# print(readCsvJson(noteClasse.dir + '/' + note1['figures'], startLine=2, keyLine=1, colkey=1, delimiter=","))
			noteClasse.delimiters = note1['delimiters']
			noteClasse.param = note1
			output1 = {
				**output
			}
			if "data" in note1.keys():
				for d in note1['data']:
					output1 = {
						**output1,
						**importJson(d)
					}
			noteClasse.projet = output1

			# print(output['butonList'])
			if note1['tex']:
				noteClasse.getTex()
				noteClasse.getTexFigure()
			noteClasse.getPdf()
		if "copy" in note1["merge"].keys():
			# print(note1["merge"]['output'])
			# print(note1["merge"]["copy"] + "/" + note1['nom'])
			shutil.copyfile(note1["merge"]['output'], note1["merge"]["copy"])
