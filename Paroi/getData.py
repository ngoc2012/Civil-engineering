# -*- coding: utf-8 -*-
import os

def length(v):
	return pow((v['end']['x'] - v['start']['x'])*(v['end']['x'] - v['start']['x']) + (v['end']['y'] - v['start']['y'])*(v['end']['y'] - v['start']['y']), 0.5)

def getData(param, paroiName):
	paroiParam = param['panneautage'][paroiName]

	data = {}
	data['paroiT'] = []
	data['paroiName'] = paroiName
	data['pieux'] = []
	data['panneaux'] = []
	data['cages'] = []
	data['butons'] = []

	# * ==========================================================
	filename = paroiParam['folder'] + "/" +  paroiParam['coffrage']
	print("\r Reading file dxf : " + filename)
	if os.path.isfile(filename):
		extension = paroiParam['coffrage'].split('.')[-1]
		# * ==========================================================
		# TODO: Get edges from csv files
		if extension == "csv":
			from readCsv import readCsvList
			nodes = readCsvList(filename, startLine=2)

			# for n in nodes:
			# 	print(n)

			# from getEdgesDXF import getEdgesDXF
			# edgeListe1 = getEdgesDXF(paroiParam['LpanMin'], filename, paroiParam['dxfLayers'].split('.'), paroiParam['dxfEntities'].split('.'))
			edgeListe1 = [[{
				'x': nodes[i-1]['x'],
				'y': nodes[i-1]['y']}, {
				'x': nodes[i]['x'], 
				'y': nodes[i]['y']
				}] for i in range(len(nodes)) if i > 0]

			edgeListe = edgeListe1
			print("Nombre de segments :", len(edgeListe))
			from getList import txt2List
			if "edgeOrderList" in paroiParam.keys():
				edgeOrderListe = txt2List(paroiParam["edgeOrderList"])
				edgeListe = [edgeListe1[i-1] for i in edgeOrderListe]
			
				data['edges'] = [{'id': id0+1, 'id0': edgeOrderListe[id0], 'coupe': '0', 'start': {'x': edge[0]['x'], 'y': edge[0]['y']}, 'end': {'x': 	edge[1]['x'],     'y': edge[1]['y']} } for  id0,edge in enumerate(edgeListe1)]
			
			data['edges'] = [{'id': id0+1, 'id0': id0+1, 'coupe': '0', 'start': {'x': edge[0]['x'], 'y': edge[0]['y']}, 'end': {'x': 	edge[1]['x'],     'y': edge[1]['y']} } for  id0,edge in enumerate(edgeListe1)]
			
			for edge in data['edges']:
				edge['length'] = round(length(edge)*1000.0)/1000.0
				# for coupeName in paroiParam['coupes'].keys():
				# 	if edge['id'] in txt2List(paroiParam['coupes'][coupeName]['edges']):
				# 		edge['coupe'] = coupeName
			
			data['coffrage'] = [{
				'start': {'x': edge[0]['x'], 'y': edge[0]['y']},
				'end': {'x': edge[1]['x'], 'y': edge[1]['y']},
				} for edge in edgeListe]

			Xmax = max([max(edge[0]['x'], edge[1]['x']) for edge in edgeListe1])
			Xmin = min([min(edge[0]['x'], edge[1]['x']) for edge in edgeListe1])
			Ymax = max([max(edge[0]['y'], edge[1]['y']) for edge in edgeListe1])
			Ymin = min([min(edge[0]['y'], edge[1]['y']) for edge in edgeListe1])

			data['canvas'] = {
				'x': {
					'max': Xmax,
					'min': Xmin
				},
				'y': {
					'max': Ymax,
					'min': Ymin
				}
			}
		# * ==========================================================
		# TODO: Get edges from dxf files
		if extension == "dxf":
			from getEdgesDXF import getEdgesDXF
			edgeListe1 = getEdgesDXF(paroiParam['LpanMin'], filename, paroiParam['dxfLayers'].split('.'), paroiParam['dxfEntities'].split('.'))
			edgeListe = edgeListe1
			# print(edgeListe)
			print("Nombre de segments :", len(edgeListe))
			from getList import txt2List
			if "edgeOrderList" in paroiParam.keys():
				edgeOrderListe = txt2List(paroiParam["edgeOrderList"])
				edgeListe = [edgeListe1[i-1] for i in edgeOrderListe]
			
				data['edges'] = [{'id': id0+1, 'id0': edgeOrderListe[id0], 'coupe': '0', 'start': {'x': edge[0]['x'], 'y': edge[0]['y']}, 'end': {'x': 	edge[1]['x'],     'y': edge[1]['y']} } for  id0,edge in enumerate(edgeListe)]

			data['edges'] = [{'id': id0+1, 'id0': id0+1, 'coupe': '0', 'start': {'x': edge[0]['x'], 'y': edge[0]['y']}, 'end': {'x': 	edge[1]['x'],     'y': edge[1]['y']} } for  id0,edge in enumerate(edgeListe)]
			
			for edge in data['edges']:
				edge['length'] = round(length(edge)*1000.0)/1000.0
				# for coupeName in paroiParam['coupes'].keys():
					# if edge['id'] in txt2List(paroiParam['coupes'][coupeName]['edges']):
						# edge['coupe'] = coupeName
			
			data['coffrage'] = [{
				'start': {'x': edge[0]['x'], 'y': edge[0]['y']},
				'end': {'x': edge[1]['x'], 'y': edge[1]['y']},
				} for edge in edgeListe]

			Xmax = max([max(edge[0]['x'], edge[1]['x']) for edge in edgeListe])
			Xmin = min([min(edge[0]['x'], edge[1]['x']) for edge in edgeListe])
			Ymax = max([max(edge[0]['y'], edge[1]['y']) for edge in edgeListe])
			Ymin = min([min(edge[0]['y'], edge[1]['y']) for edge in edgeListe])

			data['canvas'] = {
				'x': {
					'max': Xmax,
					'min': Xmin
				},
				'y': {
					'max': Ymax,
					'min': Ymin
				}
			}
	return data, edgeListe
