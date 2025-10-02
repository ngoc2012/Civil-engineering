# -*- coding: utf-8 -*-

def paroiEnTRepartition(edge, param, esp):
	import math
	vecteurUnite = {'x': edge[1]['x'] - edge[0]['x'], 'y': edge[1]['y'] - edge[0]['y']}
	vecteurUniteLength = pow(vecteurUnite['x']*vecteurUnite['x'] + vecteurUnite['y']*vecteurUnite['y'], 0.5)

	vecteurUnite['x'] = vecteurUnite['x']/vecteurUniteLength
	vecteurUnite['y'] = vecteurUnite['y']/vecteurUniteLength
	vecteurPerp = {}
	vecteurPerp['x'] = vecteurUnite['y']
	vecteurPerp['y'] = -vecteurUnite['x']
	# { "idList":	"1-4", "startOffset": {"x": 0.0, "y":0.0}, "endOffset": {"x": 0.0, "y":0.0}}
	# print(param)
	start = {}
	start['x'] = edge[0]['x'] + param['startOffset']['x']*vecteurUnite['x']
	start['y'] = edge[0]['y'] + param['startOffset']['x']*vecteurUnite['y']
	start['x'] += param['startOffset']['y']*vecteurPerp['x']
	start['y'] += param['startOffset']['y']*vecteurPerp['y']

	end = {}
	end['x'] = edge[1]['x'] + param['endOffset']['x']*vecteurUnite['x']
	end['y'] = edge[1]['y'] + param['endOffset']['x']*vecteurUnite['y']
	end['x'] += param['endOffset']['y']*vecteurPerp['x']
	end['y'] += param['endOffset']['y']*vecteurPerp['y']

	vecteur = {'x': end['x'] - start['x'], 'y': end['y'] - start['y']}
	length = pow(vecteur['x']*vecteur['x'] + vecteur['y']*vecteur['y'], 0.5)
	n = math.ceil(length/esp)

	panneaux = []
	for i in range(n):
		panneaux.append({
            'start': {
                'x': start['x'] + i*esp*vecteur['x']/length,
			    'y': start['y'] + i*esp*vecteur['y']/length
            },
			'end': {
                'x': start['x'] + (i+1)*esp*vecteur['x']/length,
			    'y': start['y'] + (i+1)*esp*vecteur['y']/length
            }
		})

	return panneaux