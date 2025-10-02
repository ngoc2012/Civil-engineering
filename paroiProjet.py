# -*- coding: utf-8 -*-


def checkRidoUpdated(fileName):
	import os
	from Parser.CSV.readSolCSVRido import updateRIDO
	import pathlib
	import datetime
	lstFile = pathlib.Path(fileName + '.LST')
	ridoFile = pathlib.Path(fileName + '.RIO')
	if not os.path.isfile(lstFile):
		from Parser.CSV.readSolCSVRido import updateSols
		# fileRido = fileName + '.RIO'
		# fileRido = fileRido.replace("/", "\\")
		from threading import Thread
		thread = Thread(target=updateRIDO((fileName + '.RIO').replace("/", "\\")))
		thread.start()
	elif (datetime.datetime.fromtimestamp(lstFile.stat().st_mtime) < datetime.datetime.fromtimestamp(ridoFile.stat().st_mtime)):
		from Parser.CSV.readSolCSVRido import updateSols
		# fileRido = fileName + '.RIO'
		# fileRido = fileRido.replace("/", "\\")
		from threading import Thread
		thread = Thread(target=updateRIDO((fileName + '.RIO').replace("/", "\\")))
		thread.start()

def paroiProjet(param, paroiName):
	import os
	import math

	from tableJson import tableJson
	projetParam = tableJson(param)
	paroiParam = param['panneautage'][paroiName]
	    
	from Paroi.getData import getData
	data, edgeListe = getData(param, paroiName)


	from pieuxSecants import pieuxSecants
	from pieuxSecantsCirculaire import pieuxSecantsCirculaire
	from paroiLutecienne import paroiLutecienne
	from paroiBerlinoise import paroiBerlinoise
	from paroiMicroBerlinoise import paroiMicroBerlinoise
	from paroiMouleeCirculaire import paroiMouleeCirculaire
	from paroiEnT import paroiEnT
	from paroiMoulee import paroiMoulee
	
	from Parser.DXF.dxfCoupeType import dxfCoupeType

	from Core.Dict.getList import txt2List

	from readCsv import readCsvJson, readCsvList
	from Paroi.output import getOutput
	output = getOutput(param)

	coupesList = readCsvJson(param['panneautage'][paroiName]['coupesCsv'], startLine=2, keyLine=1, colkey=1, delimiter=",", text=True)
	
	armaDispo = []
	# print(paroiParam.keys())
	if "armaDispose" in paroiParam.keys():
		# print(paroiParam['armaDispose'])
		armaDispo = readCsvList(paroiParam['armaDispose'], startLine=2)

	import math

	for coupeName in output['coupes'].keys():
		print(coupeName)
		print(output['coupes'][coupeName]['etats'])

	for coupeName in coupesList.keys():

		# paramCoupe = param['panneautage'][paroiName]['coupes'][coupeName]
		paramCoupe = {}
		
		# print(coupesList)
		if coupesList[coupeName]['calcul'] == "1":
			print(coupeName)
			
			checkRidoUpdated(param['panneautage'][paroiName]['rido'] + '/' + coupeName)
			LSTfileName = param['panneautage'][paroiName]['rido'] + '/' + coupeName + '.LST'

			from RIDOLSTdonnees import RIDOLSTdonnees
			paramLST = RIDOLSTdonnees(LSTfileName)
			paramLST['nom'] = coupeName
			paramLST['folder'] = param['panneautage'][paroiName]['rido']
			paramCoupe['coupeFolder'] = paroiParam['folder']
			paramCoupe['coucheList'] = {}
			for sondage in coupesList[coupeName]['sondage'].split(':'):
				paramCoupe['coucheList'][sondage] = param['panneautage'][paroiName]['sondagesFolder'] + '/' + sondage + '.csv'

			from RIDOLSTtables import RIDOLSTtables
			phases = RIDOLSTtables(LSTfileName, paramLST)
			
			
			for etat in ["ACC", "CARA", "FOND", "EB", "EC", "EH", "EE"]:
				if etat in coupesList[coupeName].keys():
					
					if coupesList[coupeName][etat] == "x":
						paramCoupe[etat] = []
					else:
						# print(coupesList[coupeName][etat])
						paramCoupe[etat] = txt2List(coupesList[coupeName][etat], ';', [i+1 for i in range(len(phases))])
					# print(etat, paramCoupe[etat])
				# else:
				# 	paramCoupe[etat] = txt2List(paramCoupe[etat])

			for p in ['Renard', 'Boulance', 'verifSection']:
				paramCoupe[p] = True
				if p in coupesList[coupeName].keys():
					if coupesList[coupeName][p] == "0":
						paramCoupe[p] = False
			
			for p in ['sondage']:
				if p in coupesList[coupeName].keys():
					paramCoupe[p] = coupesList[coupeName][p]

			# print(paramCoupe.keys())
			# print(coupesList[coupeName])
			for p in ['diaTirant']:
				paramCoupe[p] = float(coupesList[coupeName][p])
			for p in ['type', 'pieuxType', 'stabiliteType', 'pCARA', 'pFOND', 'coupeName1', 'coupeName2', 'coupeName3', 'typeTirant', 'deplacements']:
				paramCoupe[p] = coupesList[coupeName][p]

			for p in ['ratio', 'Vmax']:
				paramCoupe[p] = math.ceil(float(coupesList[coupeName][p])/5.0)*5.0

			# print(coupesList[coupeName]['pCARA'], coupesList[coupeName]['pFOND'])

			from Charges.charge import charge
			chargeList = []
			# paramCoupe['chargeList'] = []
			for c in coupesList[coupeName].keys():
				if (c[:3] == "ddc"):
					if float(coupesList[coupeName][c]) > 0.0:
						chargeList.append({
							'etat': c[3:][:-1],
							'approche': 'COMP',
							'N': float(coupesList[coupeName][c])*10.0
						})
					elif float(coupesList[coupeName][c]) < 0.0:
						chargeList.append({
							'etat': c[3:][:-1],
							'approche': 'TRAC',
							'N': float(coupesList[coupeName][c])*10.0
						})
			
			# COUPE TYPE
			if param['panneautage'][paroiName]['dxfCoupe']:
				dxfCoupeType(paramLST, coupesList[coupeName]['logiciel'])

			# Disposition des armatures
			paramCoupe['arma'] = [a for a in armaDispo if a['Coupe'] == coupeName]

			if coupesList[coupeName]['type'] == "PMP":
				output['coupes'][coupeName] = paroiMoulee(param, paramCoupe, paroiName, coupeName, edgeListe, phases, paramLST, chargeList)
				# for key in paramCoupe['dxfElementsOutput']:
				for key in ['panneaux']:
					data[key] += output['coupes'][coupeName]['panneautage'][key]

				# for lit in output[coupeName]['panneautage']['butons'].keys():
				# 	for but in output[coupeName]['panneautage']['butons'][lit]:
				# 		but['lit'] = lit
				# 	data['butons'] += output[coupeName]['panneautage']['butons'][lit]

				# data['cages'] += output['panneautage']['cages']
				
			if coupesList[coupeName]['type'] == "SEC":
				output['coupes'][coupeName] = pieuxSecants(param, paramCoupe, paroiName, coupeName, edgeListe, phases, paramLST, chargeList)
				data['pieux'] += output['coupes'][coupeName]['dispoPieux']
			if coupesList[coupeName]['type'] == "LUT":
				output['coupes'][coupeName] = paroiLutecienne(param, paroiName, coupeName, edgeListe)
				data['pieux'] += output['coupes'][coupeName]['dispoPieux']
			if coupesList[coupeName]['type'] == "BER":
				output['coupes'][coupeName] = paroiBerlinoise(param, paramCoupe, paroiName, coupeName, edgeListe, phases, paramLST, chargeList)
				data['pieux'] += output['coupes'][coupeName]['dispoPieux']
			if coupesList[coupeName]['type'] == "MICROBER":
				output['coupes'][coupeName] = paroiMicroBerlinoise(param, paroiName, coupeName, edgeListe)
				data['pieux'] += output['coupes'][coupeName]['dispoPieux']
			if coupesList[coupeName]['type'] == "PMC":
				# print(paramCoupe.keys())
				# print(param['panneautage'][paroiName]['coupes'][coupeName].keys())
				output['coupes'][coupeName] = paroiMouleeCirculaire(param, paroiName, coupeName)
			
			if coupesList[coupeName]['type'] == "PSC":
				output['coupes'][coupeName] = pieuxSecantsCirculaire(param, paroiName, coupeName)
				data['pieux'] += output['coupes'][coupeName]['dispoPieux']
			

			if coupesList[coupeName]['type'] == "PMT":
				# output['coupes'][coupeName] = paroiEnT(param, paroiName, coupeName, edgeListe)
				# # data['paroiT'] += output[coupeName]['panneautage']
				# data['panneaux'] += output['coupes'][coupeName]['panneautage']['panneaux']

				output['coupes'][coupeName] = paroiMoulee(param, paramCoupe, paroiName, coupeName, edgeListe, phases, paramLST, chargeList)
				# for key in paramCoupe['dxfElementsOutput']:
				for key in ['panneaux']:
					data[key] += output['coupes'][coupeName]['panneautage'][key]
			
			# Errors:
			from Paroi.error import getError
			er1, output['coupes'][coupeName]["avertissments"], output['coupes'][coupeName]["etats"] = getError(param, paroiName, coupeName, paramCoupe, phases)
			output['coupes'][coupeName]["errors"] = er1 + output['coupes'][coupeName]["errors"]

			if 'dalleExistante' in paramCoupe.keys():
				for a in paramLST['appuis']:
					if a['id'] in txt2List(paramCoupe['dalleExistante']):
						a['type'] = 'dalle'

			output['coupes'][coupeName]['arma'] = paramCoupe['arma']
			
			coupesList[coupeName]['paramLST'] = paramLST
			coupesList[coupeName]['paramCoupe'] = paramCoupe
			coupesList[coupeName]['phases'] = phases

	for i, pan in enumerate(data['panneaux']):
		pan['id0'] = i+1

	from Core.Dict.getList import txt2List
	
	

	"""
	def setLabelPanneau(panneauList, txtId0, label):
		for pan in panneauList:
			if pan['id0'] == id0:
				pan['label'] = label
				# print("1", pan['id0'], id0, pan['label'])

	# =========================== PANNEAUX ======================================
	if "label" in param['panneautage'][paroiName].keys():
		# print(param['panneautage'][paroiName]['label'])
		idList = 1
		for g in param['panneautage'][paroiName]['label'].split(";"):
			if (g[0] == "(") & (g[-1] == ")"):
				txtId0 = g[1:]
				txtId0 = txtId0[:-1]
				# print(txtId0)
				# print(txt2List(txtId0), idList)
				for id0 in txt2List(txtId0):
					setLabelPanneau(data['panneaux'], id0, idList)
				idList += 1
			else:
				# print(txt2List(g), idList)
				for id0 in txt2List(g):
					setLabelPanneau(data['panneaux'], id0, idList)
					idList += 1
				
	# for p in data['panneaux']:
	# 	print(p['id0'], p['label'])

	for pan in data['panneaux']:
		pan['typePan'] = 'cons'
		
	for t in ['prim', 'ferm']:
		if t in paroiParam:
			for pan in data['panneaux']:
				if pan['label'] in txt2List(paroiParam[t]):
					pan['typePan'] = t

	# =========================== CAGES =============================================
	labels = [int(pan['label']) for pan in data['panneaux']]
	# print(labels)
	labels0 = []
	for lab in sorted(labels):
	    if lab not in labels0:
	        labels0.append(lab)

	import math
	
	def getPolyline(start, end, ep, vv):
		vp = {'x': -vv['y'], 'y': vv['x']}
		return [
			(start['x'] + vp['x']*ep/2.0, start['y'] + vp['y']*ep/2.0),
			(start['x'] - vp['x']*ep/2.0, start['y'] - vp['y']*ep/2.0),
			(end['x'] - vp['x']*ep/2.0, end['y'] - vp['y']*ep/2.0),
			(end['x'] + vp['x']*ep/2.0, end['y'] + vp['y']*ep/2.0),
			(start['x'] + vp['x']*ep/2.0, start['y'] + vp['y']*ep/2.0)
		]

	for lab in labels0:
		for pan in [p for p in data['panneaux'] if p['label'] == lab]:
			startD = 0.075
			endD = 0.075
			d = 0.2
			Lmoy = 2.7

			Ltot = pan['length'] - startD - endD
			nCages = round((Ltot + d)/(Lmoy + d))
			if nCages == 1:
				Lcage = Ltot
				d = 0
			else:
				nCages = max(nCages, 2)
				Lcage = math.floor(((Ltot + d)/nCages - d)*100.0)/100.0
				# Lcage = (Ltot + d)/nCages - d
				d = (Ltot - nCages*Lcage)/(nCages - 1)

			# print("Ltot", Ltot, "Lcage", Lcage, "nCages", nCages, "d", d)

			vv = {'x': (pan['end']['x'] - pan['start']['x'])/pan['length'], 'y': (pan['end']['y'] - pan['start']['y'])/pan['length']}
			
			for i in range(nCages):
				start = {
					'x': pan['start']['x'] + vv['x']*(startD + Lcage*i + d*i),
					'y': pan['start']['y'] + vv['y']*(startD + Lcage*i + d*i)
				}
				end = {
					'x': pan['start']['x'] + vv['x']*(startD + Lcage*(i+1) + d*i),
					'y': pan['start']['y'] + vv['y']*(startD + Lcage*(i+1) + d*i)
				}

				data['cages'].append({
					'label': pan['label'],
					'length': Lcage,
					'x': start['x']/2.0 + end['x']/2.0,
					'y': start['y']/2.0 + end['y']/2.0,
					'poly': getPolyline(start, end, pan['Eppm'] - 0.15, vv)
				})

	for i, cage in enumerate(data['cages']):
		cage['id'] = i+1
	
	# print(data['cages'])
	
	"""

	output['projetParam'] = {}
	from Paroi.butonEdge import butonEdge
	if 'butonPython' in paroiParam.keys():
		# * ==========================================================
		# TODO:  ********************* EDGES *************************
		filename = paroiParam['folder'] + "/" +  paroiParam['coffrage']
		print("\r Reading file dxf : " + filename)
		if os.path.isfile(filename):
			# * ==========================================================
			# TODO: Get edges from dxf files
			from Paroi.Edge.getEdgesDXF import getEdgesDXF
			edgeListe1 = getEdgesDXF(paroiParam['LpanMin'], filename, paroiParam['dxfLayers'].split('.'), paroiParam['dxfEntities'].split('.'))
			edgeListe1 = [{
                'start': {
                    'x': e[0].x,
                    'y': e[0].y
                    },
                'end': {
                    'x': e[1].x,
                    'y': e[1].y
                    }
                } for e in edgeListe1]
			edgeListe = edgeListe1
			from Core.Dict.getList import txt2List
			if "edgeOrderList" in paroiParam.keys():
				edgeOrderListe = txt2List(paroiParam["edgeOrderList"])
				# print(edgeOrderListe)
				edgeListe = [edgeListe1[i-1] for i in edgeOrderListe]
		else:
			print ("Error : File " + filename + " doesn't exist.")
			raise SystemExit(0)

		data['butons'] += butonEdge(coupesList, param, paroiParam, paroiName, data['edges'], data['panneaux'])
		from Paroi.Buton.dimButon import butonPython
		butonPython(paroiParam, projetParam, data)
		output['projetParam']['butonRecap'] = {
            'nButons': len(data['butons']),
            'poidsButon': sum([but['LA']/1000.0*but['profile']['G (kg/m)'] for but in data['butons']]),
            'poidsPlatines': sum([but['platine1']['Hp0']*but['platine1']['Lp0']*but['platine1']['tp']/1000.0*7850 for but in data['butons']]) + sum([but['platine2']['Hp0']*but['platine2']['Lp0']*but['platine2']['tp']/1000.0*7850 for but in data['butons']]),
            'tiges': sum([but['assemblage1']['tige']['nt'] for but in data['butons']]) + sum([but['assemblage2']['tige']['nt'] for but in data['butons']]),
            'beches': sum([7.4*but['assemblage1']['beche']['La']*but['assemblage1']['beche']['nbeches'] for but in data['butons']]) + sum([7.4*but['assemblage2']['beche']['La']*but['assemblage2']['beche']['nbeches'] for but in data['butons']])
            }

		print("Nombre des butons : " + str(output['projetParam']['butonRecap']['nButons']) + ",")
		print("Poids total des butons : " + str(math.ceil(output['projetParam']['butonRecap']['poidsButon']/100.0)/10.0) + " t,")
		print("Poids total des platines : " + str(math.ceil(output['projetParam']['butonRecap']['poidsPlatines']/100.0)/10.0) + " t,")
		print("Nombre des tiges : " + str(output['projetParam']['butonRecap']['tiges']) + ",")
		print("Poids des bêches : " + str(math.ceil(output['projetParam']['butonRecap']['beches']/100.0)/10.0) + " t,")
		
		# params = ['lit']
		# print([{'label': but['label'], 'lit': b['lit'], 'profile': but['profile']['Profils']} for b in data['butons']])

	

	output['butonList'] = data['butons']
	output['projetParam'] = projetParam

	data['elevation'] = paroiParam['elevation']
	data['params'] = param['panneautage'][paroiName]
	if paroiParam['dxfPanneautagePython']:
		from Paroi.dxfParoi import dxfParoi
		filedxf = paroiParam['folder'] + '/' + paroiParam['dxfFilename']
		dxfParoi(data, filedxf, {'dxfLayOff': paroiParam['dxfLayOff'].split('.')})
	
	# =========================== Métré =============================================
	#from Paroi.metre import metre
	#metre(param, paroiName, output, data)
	
	# * ======================= TEX - PDF =========================
	# TODO: Notes de calculs
	# for coupeName in output['coupes'].keys():
	# 	print(coupeName, "sdfsdfqsdf")
	# 	print(output['coupes'][coupeName]['etats'])

	# Get file paroi1.json
	import os.path
	from importJson import importJson
	if os.path.isfile(paroiParam['folder'] + '/' + paroiName + ".json"):
	    output["paroiJson"] = importJson(paroiParam['folder'] + '/' + paroiName + ".json")
	    #print(paroiParam['folder'] + '/' + paroiName + ".json")
	else:
	    print(paroiParam['folder'] + '/' + paroiName + ".json file does not exist")
	from Paroi.note import getNotes
	getNotes(param, paroiName, coupesList, output)

	# from projetPieu import getTables
	# tables = getTables(projetParam, output['COUPE1'])
	# print(output['COUPE1']['portance'][0].coucheList)
	# print(output)
	
	# for coupeName in output['coupes'].keys():
	# 	print(coupeName)
	# 	print(output['coupes'][coupeName]['etats'])
	# output['coupes']['COUPE1T']["etats"] = etats
	print("End paroiProjet")
	return output


if __name__ == "__main__":
	
	import os
	from importJson import importJson
	import sys

	if len(sys.argv) < 5:
		print("Paramètres insuffisantes")
		raise SystemExit(0)

	projetName = sys.argv[1]
	version = sys.argv[2] + '/'
	paroiName = sys.argv[3]

	folder = "C:/Users/mnnguyen/Documents/Gcpm/users/ngoc2012/"

	projetDir = folder + projetName
	projetVerDir = projetDir + '/' + version

	for f in [projetDir, projetVerDir]:
		if not os.path.isdir(f):
			print ("Error : dossier %s n'existe pas" % projetDir )
			raise SystemExit(0)
	
	param = importJson(projetVerDir + 'param.json')
	param['projetFolder'] = projetVerDir

	if sys.argv[4] == "main":
		paroiProjet(param, paroiName)
	
	from Paroi.LST import LSTpdf
	if sys.argv[4] == "LSTpdf":
		LSTpdf(param)

	if sys.argv[4] == "buton":
		from readCsv import readCsvList
		solli = readCsvList(projetVerDir + param['repartition']['inputCharges'], startLine=3)

	if sys.argv[4] == "updateSeisme":
		print("updateSeisme")
		from readCsv import readCsvJson
		coupesList = readCsvJson(param['panneautage'][paroiName]['coupesCsv'], startLine=2, keyLine=1, colkey=1, delimiter=",", text=True)
		from Parser.CSV.readSolCSVRido import updateSeisme
		for coupeName in coupesList.keys():
			print(coupeName)
			if coupesList[coupeName]['calcul'] == "1":
				fileRido = param['panneautage'][paroiName]['rido'] + '/' + coupeName + '.RIO'
				fileRido = fileRido.replace("/", "\\")
				updateSeisme(param['panneautage'][paroiName]['sondagesFolder'] + "/" + coupesList[coupeName]['sondage'] + '.csv', fileRido, param["seisme"])

	if sys.argv[4] == "updateSols":
		print("updateSols")
		from readCsv import readCsvJson
		coupesList = readCsvJson(param['panneautage'][paroiName]['coupesCsv'], startLine=2, keyLine=1, colkey=1, delimiter=",", text=True)
		from Parser.CSV.readSolCSVRido import updateSols
		for coupeName in coupesList.keys():
			print(coupeName)
			if coupesList[coupeName]['calcul'] == "1":
				fileRido = param['panneautage'][paroiName]['rido'] + '/' + coupeName + '.RIO'
				fileRido = fileRido.replace("/", "\\")
				updateSols(param['panneautage'][paroiName]['sondagesFolder'] + "/" + coupesList[coupeName]['sondage'] + '.csv', fileRido)


	if sys.argv[4] == "updateRIDO":
		from Paroi.updateRIDO import updateRIDO
		updateRIDO(param, paroiName)
	
	if sys.argv[4] == "refreshRIDO":
		from Parser.CSV.readSolCSVRido import updateRIDO
		from readCsv import readCsvJson
		coupesList = readCsvJson(param['panneautage'][paroiName]['coupesCsv'], startLine=2, keyLine=1, colkey=1, delimiter=",", text=True)
		# for coupeName in param['panneautage'][paroiName]['coupes'].keys():
		for coupeName in coupesList.keys():
			# paramCoupe = c['coupes']
			if coupesList[coupeName]['calcul'] == "1":
				print(coupeName)
				# import pathlib
				# import datetime
				# import os.path
				from threading import Thread
				thread = Thread(target=updateRIDO((param['panneautage'][paroiName]['rido'] + '/' + coupeName + '.RIO').replace("/", "\\")))
				thread.start()
				# thread = Thread(target=updateRIDOFile(param['panneautage'][paroiName]['rido'], coupeName))
				# thread.start()
	

	def texPreTermes(matchobj, preTermes):
		if matchobj.group(1) in preTermes:
			# print(matchobj.group(1))
			return preTermes[matchobj.group(1)]
			# return re.sub(r"(-?\d+(\.\d*)?((e|E)(\+|-)\d+)?)", lambda func: texNumber(func), txt)
		else:
			return matchobj.group(1)

	def getPreTermes(txt, preTermes):
		import re

		pattern= r'<<<([a-zA-Z0-9_]+)>>>'
		# pattern= r'<<<(\S+)>>>'
		return re.sub(pattern, lambda func: texPreTermes(func, preTermes), txt)
		# return txt

	if sys.argv[4] == "preambleTxt":
		from Paroi.preamble import preambleTxt
		preambleTxt(param, paroiName)
	
	if sys.argv[4] == "preamble":
		from Paroi.preamble import preamble
		preamble(param, paroiName)
				
	def getWMF(griFile, griFileOutput, i):
		import subprocess
		cmd = "\"C:/Program Files (x86)/RIDO424/RIDO/GRID.exe\" " + "\"" + griFile + "\" \"" + griFileOutput + "\" /NN /WMF /G" + str(i)
		# print(cmd)
		proc = subprocess.Popen(cmd)
		proc.communicate()
		retcode = proc.returncode
		print("Files " + griFileOutput + " generated.")

	def kranz(paramLST, phases):
		import math
		for phase in phases:
			tirants = [appui for appui in phase['appuis'] if appui['type'] == "tirant"]
			if len(tirants) > 0:
				# print(phase['id'], len(tirants))
				# print(phase['niveauVnul'], phase['niveauVnulFF'])
				print("Phase n°", phase['id'])
				for tirant in tirants:
					print("Vérification tirant n°", tirant['id'], ", Ll = ", tirant['Ll'], ", Ls = ", tirant['Ls'])
					xC = tirant['Lu']*math.cos(tirant['angle']*math.pi/180.0) # Epaisseur négligée
					yC = tirant['niveau'] - tirant['Lu']*math.sin(tirant['angle']*math.pi/180.0)
					print("Point C: x = ", xC, ", y = ", yC)
					surcharge = 0.0
					for charge in paramLST['charges']:
						if charge['type'] == 'Caquot':
							surcharge += charge['F']*xC
					print("Surcharge = ", surcharge, "(t/m)")
					poidsDeTerre = 0.0
					# Poids de terre 
					# Poids du massif (humide au-dessus de la nappe, et déjaugé en-dessous). La nappe est supposée horizontale ;

	# def griFileOutput
	if sys.argv[4] in ["graphs", "kranz"]:
		from PIL import Image
		from readCsv import readCsvJson
		coupesList = readCsvJson(param['panneautage'][paroiName]['coupesCsv'], startLine=2, keyLine=1, colkey=1, delimiter=",", text=True)
		# for coupeName in param['panneautage'][paroiName]['coupes'].keys():
		for coupeName in coupesList.keys():
			# paramCoupe = param['panneautage'][paroiName]['coupes'][coupeName]
			# folder0 = param['panneautage'][paroiName]['rido'].replace("/", "\\") + "\\Graphs\\"
			# griFile = param['panneautage'][paroiName]['rido'] + '/' + coupeName + '.GRI'

			folder0 = param['panneautage'][paroiName]['graphs'].replace("/", "\\") + "\\"
			griFile = param['panneautage'][paroiName]['rido'] + '/' + coupeName + '.GRI'

			if (coupesList[coupeName]['calcul'] == "1") & ((coupesList[coupeName]['note'] == "1") | (coupesList[coupeName]['arma'] == "1")):
				lstFile = param['panneautage'][paroiName]['rido'] + '/' + coupeName + '.LST'
				from RIDOLSTtables import RIDOLSTtables
				print(lstFile)
				
				if sys.argv[4] == "graphs":
					phases = RIDOLSTtables(lstFile)
					griFile = griFile.replace("/", "\\")
					nPhases = [i+1 for i in range(len(phases))] + [-1]
					for i in nPhases:
						griFileOutput = folder0 + coupeName + "-" + str(i) + ".WMF"
						from threading import Thread
						thread = Thread(target=getWMF(griFile, griFileOutput, i))
						thread.start()
						griFileOutputPNG = folder0 + coupeName + "-" + str(i) + ".PNG"
						thread = Thread(target=Image.open(griFileOutput).save(griFileOutputPNG))
						thread.start()
				if sys.argv[4] == "kranz":
					print("Vérification kranz: ")
					from RIDOLSTdonnees import RIDOLSTdonnees
					paramLST = RIDOLSTdonnees(lstFile)
					phases = RIDOLSTtables(lstFile, paramLST)
					kranz(paramLST, phases)


		# from PIL import Image
		# Image.open("xxx.wmf").save("xxx.png")
	
	def updateParams(paramCoupe, filename):
		
		# print(filename)
		# print(paramCoupe)

		# import re
		txt = ""
		with open(filename, encoding='latin-1') as f:
			for line in f:
				if line[0] == "#":
					update = True
					txt0 = line[1:].split('=')
					attr = txt0[0]
					if attr in paramCoupe.keys():
						# RaidPHR1a => Eba*EpPHR1/(PorteePHR1/2)
						if paramCoupe[attr] != "":
							txt += "#" + attr + "=" + paramCoupe[attr] + "\n"
							update = False
						elif attr[:4] == "Raid":
							niveau = attr[4:][:-1]
							txt += "#" + attr + "=Eb" +  attr[-1] + "*Ep" + niveau + "/(Portee" + niveau + "/2)\n"
							update = False
					if update:
						txt += line
				else:
					txt += line
		
		# print(txt)

		# print(coupeName)

		from threading import Thread
		from Parser.CSV.readSolCSVRido import writeRIDO
		thread = Thread(target=writeRIDO(filename, txt))
		thread.start()

		# thread = Thread(target=updateRIDO(filename.replace("/", "\\")))
		# thread.start()

	if sys.argv[4] == "updateParams":
		from Parser.CSV.readSolCSVRido import updateRIDO
		from readCsv import readCsvJson
		coupesList = readCsvJson(param['panneautage'][paroiName]['coupesCsv'], startLine=2, keyLine=1, colkey=1, delimiter=",", text=True)
		coupesParams = readCsvJson(sys.argv[5], startLine=2, keyLine=1, colkey=1, delimiter=",", text=True)

		for coupeName in param['panneautage'][paroiName]['coupes'].keys():

			paramCoupe = param['panneautage'][paroiName]['coupes'][coupeName]

			if (coupesList[coupeName]['calcul'] == "1") & (coupeName in coupesParams.keys()):
				import pathlib
				import datetime
				import os.path
				from threading import Thread
				if not os.path.isfile(param['panneautage'][paroiName]['rido'] + '/' + coupeName + '.LST'):
					thread = Thread(target=updateRIDO((param['panneautage'][paroiName]['rido'] + '/' + coupeName + '.RIO').replace("/", "\\")))
					thread.start()
				thread = Thread(target=updateParams(coupesParams[coupeName], param['panneautage'][paroiName]['rido'] + '/' + coupeName + '.RIO'))
				thread.start()
