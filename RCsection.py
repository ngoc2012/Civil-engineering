# -*- coding: utf-8 -*-

# ============================ MESH ===============================
def getMesh(edgeListe, max_volume, min_angle):
	import meshpy.triangle as triangle
	points = [(edge[0]['x'], edge[0]['y']) for edge in edgeListe]
		
	def round_trip_connect(start, end):
		result = []
		for i in range(start, end):
		  result.append((i, i+1))
		result.append((end, start))
		return result

	info = triangle.MeshInfo()
	info.set_points(points)
	info.set_facets(round_trip_connect(0, len(points)-1))

	mesh = triangle.build(info, max_volume=max_volume, min_angle=min_angle)

	return mesh

# ===================== SECTION PROPERTIES CHECK ======================
def sectionProp(mesh):
	def distancePoint2(point1, point2):
		return pow(pow((point1[0] - point2[0]),2)+pow((point1[1] - point2[1]),2), 0.5)

	def distancePointLine2(point, pLine1, pLine2):
		a = pLine1[1] - pLine2[1]
		b = pLine2[0] - pLine1[0]
		c = pLine1[0]*pLine2[1] - pLine1[1]*pLine2[0]
		if (a*a + b*b) < 0.00001:
			return 0.0
		return (a*point[0] + b*point[1] + c)/pow(a*a + b*b, 0.5)
	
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
	output['surfaceTot'] = surfaceTot

	return output

# ============= VERIFY REINFORCED CONCRETE CROSS SECTION ==============
def verifSection(folder, param, sectionBeton):

	import pandas as pd
	df = pd.read_csv(folder + param['RCsection']['bars'], encoding = "ISO-8859-1")

	armatures = []
	for index, row in df.iterrows():
		armatures.append({
			'HA': row['HA'],
			'x': row['x'],
			'y': row['y'],
			'section': 3.14159265359*row['HA']*row['HA']/400.0,
			'famax': dict(),
			'famin': dict(),
			'eamax': dict(),
			'eamin': dict()
		})
	
	from verifDict import verifDict
	df = pd.read_csv(folder + param['RCsection']['charges'], encoding = "ISO-8859-1")

	sectionBeton['fbmax'] = dict()
	sectionBeton['ebmax'] = dict()

	for index, row in df.iterrows():
		out = verifDict(param['RCsection'], sectionBeton, armatures, {
			'etat': row['etat'],
			'Mx': row['Mx'],
			'My': row['My'],
			'N': row['N']
		}, param['beton'], param['arma'])

		if row['etat'] not in sectionBeton['fbmax'].keys():
			sectionBeton['fbmax'][row['etat']] = [0.0 for i in range(len(out['fb']))]
			sectionBeton['ebmax'][row['etat']] = [0.0 for i in range(len(out['eb']))]

		sectionBeton['fbmax'][row['etat']] = [max(fb1,fb2) for fb1, fb2 in zip(sectionBeton['fbmax'][row['etat']], out['fb'])]
		sectionBeton['ebmax'][row['etat']] = [max(fb1,fb2) for fb1, fb2 in zip(sectionBeton['ebmax'][row['etat']], out['eb'])]

		for i in range(len(out['fa'])):
			if row['etat'] not in armatures[i]['famax'].keys():
				armatures[i]['famax'][row['etat']] = 0.0
				armatures[i]['famin'][row['etat']] = 0.0
				armatures[i]['eamax'][row['etat']] = 0.0
				armatures[i]['eamin'][row['etat']] = 0.0

			armatures[i]['famax'][row['etat']] = max(armatures[i]['famax'][row['etat']], out['fa'][i])
			armatures[i]['famin'][row['etat']] = min(armatures[i]['famin'][row['etat']], out['fa'][i])
			armatures[i]['eamax'][row['etat']] = max(armatures[i]['eamax'][row['etat']], out['ea'][i])
			armatures[i]['eamin'][row['etat']] = min(armatures[i]['eamin'][row['etat']], out['ea'][i])

	return sectionBeton, armatures

def getEdgeListe(filename, param):
	import os
	if os.path.isfile(filename):
		from getEdgesDXF import getEdgesDXF
		return getEdgesDXF(param['Lmin'], filename, param['dxfLayers'].split('.'), param['dxfEntities'].split('.'))
	else:
		print ("Error : File " + filename + " doesn't exist.")
		raise SystemExit(0)

# ===================== SECTION ======================
def RCsection(folder, param):

	RCsection = param['RCsection']
	
	edgeListe = getEdgeListe(folder + RCsection['filename'], RCsection)
	data = dict()
	mesh = getMesh(edgeListe, RCsection['max_volume'], RCsection['min_angle'])

	# =================================================================
	# Verify cross section theoric
	sectionBeton = sectionProp(mesh)
	
	# =================================================================
	sectionBeton, armatures = verifSection(folder, param, sectionBeton)

	meshDict = []
	for id0, e in enumerate(mesh.elements):
		for i, j in zip([0,1,2], [1,2,0]):
			meshDict.append({
				'id': id0,
				'type': 'mesh',
				'start': {'x': mesh.points[e[i]][0], 'y': mesh.points[e[i]][1]}, 
				'end': {'x': mesh.points[e[j]][0], 'y': mesh.points[e[j]][1]}
			})

	return {
		'edges': edgeListe,
		'mesh': meshDict,
		'arma': armatures,
		'beton': sectionBeton
	}

	'''
	# ============================================================
	# Graph elements
	data['lines'] = []
	data['lines'] += [{
		'type': 'edge',
		'start': {'x': edge[0]['x'], 'y': edge[0]['y']}, 
		'end': {'x': edge[1]['x'], 'y': edge[1]['y']}
	} for edge in edgeListe]
	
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
	} for s in output['arma']]

	data['texts'] = [{
		'type': 'contrainteArma',
		'str': '{:g}'.format(round(-s['famin'])),
		'x': s['x'],
		'y': s['y'],
	} for s in output['arma']]

	# ============================================================
	# Boundary
	data['boundary'] = {
		'x': {
			'max': max([edge[0]['x'] for edge in edgeListe]),
			'min': min([edge[0]['x'] for edge in edgeListe])
		},
		'y': {
			'max': max([edge[0]['y'] for edge in edgeListe]),
			'min': min([edge[0]['y'] for edge in edgeListe])
		}
	}
	'''