# -*- coding: utf-8 -*-

def length(v):
	return pow((v['end']['x'] - v['start']['x'])*(v['end']['x'] - v['start']['x']) + (v['end']['y'] - v['start']['y'])*(v['end']['y'] - v['start']['y']), 0.5)

# from Charges.charge import charge
# from BA.Section.Rectangle.rectangle import rectangle
# from BA.Section.armRectangle import armRectangle

def sectionTParoi(projetParam, paramSection, sectionName):

	# from BA.bar import encombrBar
	# from BA.Section.armELU import armELU
	# from BA.Section.armELS import armELS

	output = dict()

	from BA.Materiaux.fckEff import getFckEff
	output['fckEff'] = getFckEff({
		'fck': projetParam['materiaux']['beton']['fck'],
        'typeFondation': 'FB',
        'B': projetParam['coupes'][paramSection['coupe']]['epaisseur'],
        'L': projetParam['coupes'][paramSection['coupe']]['ASpm']-projetParam['coupes'][paramSection['coupe']]['AIpm'],
        'arme': True,
        'controleRenforce': False
	})

	from BA.Materiaux.beton import beton
	beton0 = beton(projetParam['materiaux']['beton'])
	
	import os
	if os.path.isfile(paramSection['filename']):
		# * ==========================================================
		# TODO: Get edges from dxf files
		from Paroi.Edge.getEdgesDXFDict import getEdgesDXFDict
		output['edgeListe'] = getEdgesDXFDict(paramSection['Lmin'], paramSection['filename'], paramSection['dxfLayers'].split('.'), paramSection['dxfEntities'].split('.'))
		
	else:
		print ("Error : File " + paramSection['filename'] + " doesn't exist.")
		raise SystemExit(0)
	
	data = dict()

	import meshpy.triangle as triangle

	points = [(edge[0]['x'], edge[0]['y']) for edge in output['edgeListe']]
		
	def round_trip_connect(start, end):
		result = []
		for i in range(start, end):
		  result.append((i, i+1))
		result.append((end, start))
		return result

	info = triangle.MeshInfo()
	info.set_points(points)
	info.set_facets(round_trip_connect(0, len(points)-1))

	# mesh = triangle.build(info, max_volume=1e-3, min_angle=25)
	mesh = triangle.build(info, max_volume=paramSection['max_volume'], min_angle=paramSection['min_angle'])
	# print(mesh.points[0])
	# print(mesh.elements[0])
	output['points'] = mesh.points
	output['elements'] = mesh.elements

	from Geometre.core import distancePointLine2, distancePoint2

	def sectionProp(mesh):
		output = dict()
		surfaceTot = 0.0
		surface = []
		center = []
		cdg = [0.0,0.0]
		inertie = [0.0, 0.0]
		for m in mesh.elements:
			s = distancePointLine2(mesh.points[m[0]], mesh.points[m[1]], mesh.points[m[2]])*distancePoint2(mesh.points[m[1]], mesh.points[m[2]])/2.0

			surface.append(s)
			surfaceTot += s

			center.append([
				mesh.points[m[0]][0]/3.0 + mesh.points[m[1]][0]/3.0 + mesh.points[m[2]][0]/3.0,
				mesh.points[m[0]][1]/3.0 + mesh.points[m[1]][1]/3.0 + mesh.points[m[2]][1]/3.0,
			])

			cdg[0] += s*center[-1][0]
			cdg[1] += s*center[-1][1]

			inertie[0] += s*center[-1][0]*center[-1][0]
			inertie[1] += s*center[-1][1]*center[-1][1]

			# cdg[0] = center[-1][0]
			# cdg[1] = center[-1][1]
		
		cdg[0] /= surfaceTot
		cdg[1] /= surfaceTot

		inertieCDG = [0.0, 0.0]

		for i, s in enumerate(surface):
			inertieCDG[1] += s*pow(cdg[0] - center[i][0], 2)
			inertieCDG[0] += s*pow(cdg[1] - center[i][1], 2)

		output['surface'] = surface
		output['centre'] = center
		output['cdg'] = cdg
		output['inertie'] = inertieCDG
		return output
	
	section = sectionProp(mesh)
	print(section['inertie'])
	
	section['boucle'] = paramSection['boucle']
	section['influence'] = paramSection['influence']

	from BA.Materiaux.beton import setFck
	section['materiaux'] = projetParam['materiaux']
	section['materiaux']['beton'] = {**section['materiaux']['beton'], **setFck(output['fckEff']['fck'])}
	section['materiaux']['beton']['fck'] = output['fckEff']['fck']
	section['materiaux']['beton']['fcd'] = output['fckEff']['fcd']

	import pandas as pd
	df = pd.read_csv(paramSection['arma'], encoding = "ISO-8859-1")

	from BA.bar import sectionBar
	section['arma'] = []
	for index, row in df.iterrows():
		section['arma'].append({
			'HA': row['HA'],
			'x': row['x'],
			'y': row['y'],
			'section': sectionBar(row['HA']/10.0)
		})
	
	from BA.Section.verifDict import verifDict
	df = pd.read_csv(paramSection['charges'], encoding = "ISO-8859-1")
	for index, row in df.iterrows():
		out = verifDict(section, {
			'etat': row['etat'],
			'Mx': row['Mx'],
			'My': row['My'],
			'N': row['N']
		})

	# print(out)

	print('My = ', out['My'])
	print('Mx = ', out['Mx'])
	print('N = ', out['N'])
	print('eaMin = ', out['eaMin'])
	print('ebMax = ', out['ebMax'])
	print('faMin = ', out['faMin'])
	print('faMax = ', out['faMax'])
	print('fbMax = ', out['fbMax'])

	for i,s in enumerate(section['arma']):
		s['fa'] = round(out['fa'][i], 1)

	# print([[out['Xa'][i], out['Ya'][i], out['Sa'][i], fa] for i, fa in enumerate(out['fa'])])

	# print(sectionProp(mesh))
	# import numpy as np
	# mesh_points = np.array(mesh.points)
	# mesh_tris = np.array(mesh.elements)

	# import matplotlib.pyplot as pt
	# pt.triplot(mesh_points[:, 0], mesh_points[:, 1], mesh_tris)
	# pt.show()
	
	"""
	Area:                    6.2976
	Perimeter:               17.0000
	Bounding box:         X: -1.2500  --  1.2500
						Y: 0.0018  --  6.0018
	Press ENTER to continue:
	Centroid:             X: 0.0000
						Y: 3.5684
	Moments of inertia:   X: 102.2469
						Y: 1.3057
	Product of inertia:  XY: 0.0000
	Radii of gyration:    X: 4.0294
						Y: 0.4553
	Principal moments and X-Y directions about centroid:
						I: 1.3057 along [0.0000 -1.0000]
						J: 22.0568 along [1.0000 0.0000]
	"""
	# output['section'] = section
	
	Xmin = 0.0
	Ymin = 0.0
	Xmax = 0.0
	Ymax = 0.0

	for edge in output['edgeListe']:
		Xmin = min(edge[0]['x'], Xmin)
		Ymin = min(edge[0]['y'], Ymin)
		Xmax = max(edge[0]['x'], Xmax)
		Ymax = max(edge[0]['y'], Ymax)

	data['lines'] = []
	data['lines'] += [{
		'type': 'edge',
		'start': {'x': edge[0]['x'], 'y': edge[0]['y']}, 
		'end': {'x': edge[1]['x'], 'y': edge[1]['y']}
	} for edge in output['edgeListe']]
	
	for id0, e in enumerate(mesh.elements):
		for i, j in zip([0,1,2], [1,2,0]):
			data['lines'].append({
				'id': id0,
				'type': 'mesh',
				'start': {'x': mesh.points[e[i]][0], 'y': mesh.points[e[i]][1]}, 
				'end': {'x': mesh.points[e[j]][0], 'y': mesh.points[e[j]][1]}
			})
	
	data['circles'] = [{
		'type': 'barre',
		'd': s['HA']/1000.0,
		'x': s['x'],
		'y': s['y'],
	} for s in section['arma']]

	import math
	data['texts'] = [{
		'type': 'contrainteArma',
		'str': '{:g}'.format(math.ceil(s['fa'])),
		'x': s['x'],
		'y': s['y'],
	} for s in section['arma']]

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

	# print(output)
	return data

def getDxf(filename):
    # * ==========================================================
	print("\r Reading file dxf : " + filename)
	data = {}
	if os.path.isfile(filename):
		extension = filename.split('.')[-1]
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
			edgeListe1 = getEdgesDXF(0.01, filename, "0.PM.PAROI".split('.'), "LINE.LWPOLYLINE.ARC".split('.'))
			edgeListe = edgeListe1
			# print(edgeListe)
			print("Nombre de segments :", len(edgeListe))
			from getList import txt2List
			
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
	else:
		print("File " + filename + " does not exist")

if __name__ == "__main__":
	
	import os
	from importJson import importJson
	import sys

	# if len(sys.argv) < 5:
	# 	print("Paramètres insuffisantes")
	# 	raise SystemExit(0)

	filename = sys.argv[1]
	print(filename)
	# version = sys.argv[2] + '/'
	# paroiName = sys.argv[3]

	# folder = "C:/Users/mnnguyen/Documents/Gcpm/users/ngoc2012/"

	# projetDir = folder + projetName
	# projetVerDir = projetDir + '/' + version

	# for f in [projetDir, projetVerDir]:
	# 	if not os.path.isdir(f):
	# 		print ("Error : dossier %s n'existe pas" % projetDir )
	# 		raise SystemExit(0)
	
	# param = importJson(projetVerDir + 'param.json')
	# param['projetFolder'] = projetVerDir

	# if sys.argv[4] == "main":
	# 	paroiProjet(param, paroiName)
	
	# if sys.argv[4] == "LSTpdf":
	# 	LSTpdf(param)

	# if sys.argv[4] == "buton":
	# 	from readCsv import readCsvList
	# 	solli = readCsvList(projetVerDir + param['repartition']['inputCharges'], startLine=3)

	# if sys.argv[4] == "updateSols":
	# 	print("updateSols")
	# 	from readCsv import readCsvJson
	# 	coupesList = readCsvJson(param['panneautage'][paroiName]['coupesCsv'], startLine=2, keyLine=1, colkey=1, delimiter=",", text=True)
	# 	from Parser.CSV.readSolCSVRido import updateSols
	# 	for coupeName in param['panneautage'][paroiName]['coupes'].keys():
	# 		print(coupeName)
	# 		paramCoupe = param['panneautage'][paroiName]['coupes'][coupeName]
	# 		if coupesList[coupeName]['calcul'] == "1":
	# 			fileRido = param['panneautage'][paroiName]['rido'] + '/' + coupeName + '.RIO'
	# 			fileRido = fileRido.replace("/", "\\")
	# 			updateSols(param['panneautage'][paroiName]['sondagesFolder'] + "/" + coupesList[coupeName]['sondage'] + '.csv', fileRido)