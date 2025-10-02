# -*- coding: utf-8 -*-

# * ==============================================================
# TODO: Get edges from dxf files
# * ==============================================================
def distancePoint(p1, p2):
    return pow((p1['x']-p2['x'])*(p1['x']-p2['x']) + (p1['y']-p2['y'])*(p1['y']-p2['y']), 0.5)

def getImplDXF(param):
	from readDXF import readDXF
	appuiListe = []

	dxfLayers = param['dxfLayers'].split('.')
	dxfEntities = param['dxfEntities'].split('.')

	entList = readDXF(param['folder'] + '/' + param['implantation']) 
	n = 0
	for ent in entList:
		if (ent.layer in dxfLayers) & (ent.isBlock == False) & (ent.type in dxfEntities):
			if ent.type == "CIRCLE":
				n += 1
				appuiListe.append({
					'id': n,
					'x': (ent.p[0]['x'] - param['dxfScaleCentre'][0])*param['dxfScale'] + param['dxfScaleCentre'][0] + param['dxfTranslate'][0], 
					'y': (ent.p[0]['y'] - param['dxfScaleCentre'][1])*param['dxfScale'] + param['dxfScaleCentre'][1] + param['dxfTranslate'][1]
				})

	param['folder'] + '/' + param['implantation']

	txt = 'id,x,y\n'
	for appui in appuiListe:
	    txt += str(appui['id']) + ',' + str(appui['x']) + ',' + str(appui['y']) + '\n'
		
	with open(param['folder'] + '/' + param['csv'], "w") as f:
		f.write(txt)
		
	print("File ", param['folder'] + '/' + param['csv'], " created")

	return appuiListe

	