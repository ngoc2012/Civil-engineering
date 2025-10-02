# -*- coding: utf-8 -*-

# * ==============================================================
# TODO: Get edges from dxf files
# * ==============================================================
def distancePoint(p1, p2):
    return pow((p1['x']-p2['x'])*(p1['x']-p2['x']) + (p1['y']-p2['y'])*(p1['y']-p2['y']), 0.5)

def getEdgesDXF(Lmin, fileDXFname, dxfLayers, dxfEntities):
	from readDXF import readDXF
	import math
	lineListe = []
	
	entList = readDXF(fileDXFname)
	start = {}
	n = 0
	for ent in entList:
		if (ent.layer in dxfLayers) & (ent.isBlock == False) & (ent.type in dxfEntities):
			if ent.type == "LWPOLYLINE":
				for i, p in enumerate(ent.p):
					# print(p)
					if (i > 0):
						# Longueur minimale d'une edge = 0.1m
						if (distancePoint(start, p) > Lmin) :
							n += 1
							lineListe.append([{'x': start['x'], 'y': start['y']}, {'x': p['x'], 'y': p['y']}])
					if (i == (len(ent.p)-1)):
						if (distancePoint(ent.p[0], p) > Lmin) :
							lineListe.append([{'x': p['x'], 'y': p['y']}, {'x': ent.p[0]['x'], 'y': ent.p[0]['y']}])
					start['x'] = p['x']
					start['y'] = p['y']
			elif ent.type == "LINE":
				if (distancePoint(ent.p[0], ent.p[1]) > Lmin):
					n += 1
					lineListe.append([{'x': ent.p[0]['x'], 'y': ent.p[0]['y']}, {'x': ent.p[1]['x'], 'y': ent.p[1]['y']}])
					# lineListe.append((ent.p[0], ent.p[1]))
	
			elif ent.type == "ARC":
				# print(ent.startAngle, ent.endAngle)
				if (abs(ent.startAngle - ent.endAngle) > Lmin):
					n += 1
					lineListe.append([{
						'x': ent.p[0]['x'] + ent.radius*math.cos(math.radians(ent.startAngle)), 
						'y': ent.p[0]['y'] + ent.radius*math.sin(math.radians(ent.startAngle))
					},{
						'x': ent.p[0]['x'] + ent.radius*math.cos(math.radians(ent.endAngle)),
						'y': ent.p[0]['y'] + ent.radius*math.sin(math.radians(ent.endAngle))
					}])
					# print(len(lineListe), ent.radius, ent.startAngle, ent.endAngle)
					# print(2*ent.radius*math.sin(math.radians(abs(ent.startAngle-ent.endAngle)/2)), 2*ent.radius*math.pi*abs(ent.startAngle-ent.endAngle)/360)
					# print((2*ent.radius*math.pi*abs(ent.startAngle-ent.endAngle)/360 - 2*ent.radius*math.sin(math.radians(abs(ent.startAngle-ent.endAngle)/2)))/2.0)
					# lineListe.append((ent.p[0], ent.p[1]))

			# elif ent.type == "CIRCLE":
			# 	# print(ent.startAngle, ent.endAngle)
			# 	if (abs(ent.startAngle - ent.endAngle) > Lmin):
			# 		n += 1
			# 		lineListe.append([{
			# 			'x': ent.p[0]['x'] + ent.radius*math.cos(math.radians(ent.startAngle)), 
			# 			'y': ent.p[0]['y'] + ent.radius*math.sin(math.radians(ent.startAngle))
			# 		},{
			# 			'x': ent.p[0]['x'] + ent.radius*math.cos(math.radians(ent.endAngle)),
			# 			'y': ent.p[0]['y'] + ent.radius*math.sin(math.radians(ent.endAngle))
			# 		}])
			# 		# print(len(lineListe), ent.radius, ent.startAngle, ent.endAngle)
			# 		# print(2*ent.radius*math.sin(math.radians(abs(ent.startAngle-ent.endAngle)/2)), 2*ent.radius*math.pi*abs(ent.startAngle-ent.endAngle)/360)
			# 		# print((2*ent.radius*math.pi*abs(ent.startAngle-ent.endAngle)/360 - 2*ent.radius*math.sin(math.radians(abs(ent.startAngle-ent.endAngle)/2)))/2.0)
			# 		# lineListe.append((ent.p[0], ent.p[1]))


	return lineListe

def getEdgesDXFcircle(Lmin, fileDXFname, dxfLayers, dxfEntities):
	from readDXF import readDXF
	import math
	lineListe = []
	
	entList = readDXF(fileDXFname)
	start = {}
	n = 0
	for ent in entList:
		if (ent.layer in dxfLayers) & (ent.isBlock == False) & (ent.type in dxfEntities):
			if ent.type == "CIRCLE":
				n += 1
				lineListe.append({
					'x': ent.p[0]['x'], 
					'y': ent.p[0]['y']
				})
				# print(len(lineListe), ent.radius, ent.startAngle, ent.endAngle)
				# print(2*ent.radius*math.sin(math.radians(abs(ent.startAngle-ent.endAngle)/2)), 2*ent.radius*math.pi*abs(ent.startAngle-ent.endAngle)/360)
				# print((2*ent.radius*math.pi*abs(ent.startAngle-ent.endAngle)/360 - 2*ent.radius*math.sin(math.radians(abs(ent.startAngle-ent.endAngle)/2)))/2.0)
				# lineListe.append((ent.p[0], ent.p[1]))


	return lineListe