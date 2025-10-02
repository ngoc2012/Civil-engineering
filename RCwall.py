# -*- coding: utf-8 -*-

# ===================== SECTION ======================
def RCwall(folder, param):

	RCsection = param['RCsection']
	
	edgeListe = getEdgeListe(folder + RCsection['filename'], RCsection)
	data = dict()
	mesh = getMesh(edgeListe, RCsection['max_volume'], RCsection['min_angle'])

	# =================================================================
	# Verify cross section theoric
	sectionBeton = sectionProp(mesh)
	
	# =================================================================
	sectionBeton, armatures = verifSection(folder, param, sectionBeton)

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