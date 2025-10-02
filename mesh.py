# -*- coding: utf-8 -*-

def length(v):
	return pow((v['end']['x'] - v['start']['x'])*(v['end']['x'] - v['start']['x']) + (v['end']['y'] - v['start']['y'])*(v['end']['y'] - v['start']['y']), 0.5)

# from Charges.charge import charge
# from BA.Section.Rectangle.rectangle import rectangle
# from BA.Section.armRectangle import armRectangle

def mesh(edgeListe, maxVolume = 0.01):

	output = {}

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

	# "max_volume": 0.01,
	# "min_angle": 25

	# mesh = triangle.build(info, max_volume=1e-3, min_angle=25)
	
	mesh = triangle.build(info, max_volume=maxVolume, min_angle=25)

	# print(maxVolume)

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
		output['surfaceTot'] = surfaceTot
		output['centre'] = center
		output['cdg'] = cdg
		output['inertie'] = inertieCDG
		return output
	
	section = sectionProp(mesh)
	print("inertie: ", section['inertie'])
	print("cdg: ", section['cdg'])
	print("surface: ", section['surfaceTot'])
	# print("center: ", section['centre'])
	
	# return data

	return mesh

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
			return edgeListe
		# * ==========================================================
		# TODO: Get edges from dxf files
		if extension == "dxf":
			from getEdgesDXF import getEdgesDXF
			edgeListe = getEdgesDXF(0.01, filename, "0.PM.PAROI".split('.'), "LINE.LWPOLYLINE.ARC".split('.'))
			print("Nombre de segments :", len(edgeListe))
			return edgeListe
	else:
		print("File " + filename + " does not exist")

if __name__ == "__main__":
	
	import os
	from importJson import importJson
	import sys

	# if len(sys.argv) < 5:
	# 	print("Paramètres insuffisantes")
	# 	raise SystemExit(0)

	folder = sys.argv[1]
	filename = sys.argv[1] + "/" + sys.argv[2]
	# print(getDxf(filename))
	edgeListe = getDxf(filename)
	
	for i, edge in enumerate(edgeListe):
		print(edge[0]['x'], edge[0]['y'],edge[1]['x'], edge[1]['y'])
		# if i > 0:
		# 	if edgeListe[]
		# i += 1
		

	elementsFile = sys.argv[1] + "/" + sys.argv[3]
	pointsFile = sys.argv[1] + "/" + sys.argv[4]

	maxVolume = float(sys.argv[5])

	m = mesh(edgeListe, maxVolume)
	# Elements
	txt = ""
	for ele in m.elements:
		txt += str(ele[0]) + "," + str(ele[1]) + "," + str(ele[2]) + "\n"

	with open(elementsFile,'w', encoding='utf-8') as f:
		f.write(txt)
	
	# Points
	txt = ""
	for p in m.points:
		txt += str(p[0]) + "," + str(p[1]) + "\n"

	with open(pointsFile,'w', encoding='utf-8') as f:
		f.write(txt)

	