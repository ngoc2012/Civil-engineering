# -*- coding: utf-8 -*-

# ============================ MESH ===============================
# maille:number of elements
def getMesh(diametre, maille):

	import math

	mesh = []

	# * =====================================
	# TODO: Surface of an element
	Rext = diametre/2
	Rint = 0
	s = math.pi*(Rext*Rext - Rint*Rint)/maille
		
	# * =====================================
	# TODO: Dimension du maillage
	d = pow(s, 0.5)             # Epaisseur de l'anneau (m) (brut)
	nc = round((Rext-Rint)/d)   # Number of circles
	d = (Rext-Rint)/nc          # Epaisseur de l'anneau (m) (final)

	for i in range(int(nc)):
		Rexti = Rext-i*d
		Rinti = Rext-(i+1)*d
		Rmoy = (Rexti+Rinti)/2
		ns = round(2*math.pi*Rmoy/d)    # Number of sildes

		# Section d’un élément:
		si = math.pi*(Rexti*Rexti-Rinti*Rinti)/ns # m2
		phi = math.pi/ns
		Rcdg = (Rexti+Rinti-Rexti*Rinti/(Rexti+Rinti))*(2*math.sin(phi)/3/phi/math.cos(phi/2))
		# Section of a slide
		for j in range(int(ns)):
			mesh.append({
				'Xb': Rcdg*math.cos((j+0.5)/ns*2*math.pi),
				'Yb': Rcdg*math.sin((j+0.5)/ns*2*math.pi),
				'sbi': si
			})

	return mesh

# ===================== SECTION PROPERTIES CHECK ======================
def sectionProp(mesh):
	
	output = dict()
	surfaceTot = 0.0
	surface = []
	center = []
	cdg = [0.0,0.0]
	inertie = [0.0, 0.0]
	for m in mesh:
		s = m['sbi']
		surfaceTot += s
		cdg[0] += s*m['Xb']
		cdg[1] += s*m['Yb']
		inertie[0] += s*m['Xb']*m['Xb']
		inertie[1] += s*m['Yb']*m['Yb']
	
	cdg[0] /= surfaceTot
	cdg[1] /= surfaceTot
	inertieCDG = [0.0, 0.0]
	for m in mesh:
		inertieCDG[1] += s*pow(cdg[0] - m['Xb'], 2)
		inertieCDG[0] += s*pow(cdg[1] - m['Yb'], 2)

	output['surface'] = [m['sbi'] for m in mesh]
	output['centre'] = [[m['Xb'], m['Yb']] for m in mesh]
	output['cdg'] = cdg
	output['inertie'] = inertieCDG
	output['surfaceTot'] = surfaceTot

	return output

# ============= VERIFY REINFORCED CONCRETE CROSS SECTION ==============
def verifSection(folder, param, sectionBeton):

	import math
    from BA.bar import bar, encombrBar, sectionBar
    diametre = dispo.diametre          # cm => m
    enrobage = dispo.enrobage/100    # cm => m

    # =====================================================================
    # TODO: Barres transversales
    barTList = bar()
    barTList.diametre = dispo.barTrans.diametre
    barTransEncomb = encombrBar(barTList.diametre)

    # * =====================================================================
    # TODO: Barres longitudinales
    barList = []
    nBars = dispo.barLong.nBars
    # print nBars
     
    for i in range(nBars):
        
        newbar = bar()
        newbar.diametre = dispo.barLong.diametre
        newbar.nBars = 1
        newbar.getEncombr()

        phi = (0.5 + i)*360/nBars   # °
        distXY = enrobage + barTransEncomb/1000.0 + newbar.encombrant/2/1000.0
        rayon = diametre/2 - distXY

        newbar.start.x = math.sin(math.radians(phi)) * rayon
        newbar.end.x = math.sin(math.radians(phi)) * rayon
        newbar.start.y = math.cos(math.radians(phi)) * rayon
        newbar.end.y = math.cos(math.radians(phi)) * rayon
        newbar.section = sectionBar(newbar.diametre/10.0)
        barList.append(newbar)


	# import pandas as pd
	# df = pd.read_csv(folder + param['RCsection']['bars'], encoding = "ISO-8859-1")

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
def RCsectionC(folder, param):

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