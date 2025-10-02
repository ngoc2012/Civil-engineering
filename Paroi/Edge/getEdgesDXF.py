# -*- coding: utf-8 -*-

# * ==============================================================
# TODO: Get edges from dxf files
# * ==============================================================
def getEdgesDXF(Lmin, fileDXFname, dxfLayers, dxfEntities):
	from Geometre.point import point
	from Geometre.core import distancePoint
	from Parser.DXF.dxf import readDXF

	lineListe = []
	
	entList = readDXF(fileDXFname)
	start = point()
	n = 0
	for ent in entList:
		# print(ent.id, ent.layer, ent.isBlock, ent.type)
		if (ent.layer in dxfLayers) & (ent.isBlock == False) & (ent.type in dxfEntities):
			if ent.type == "LWPOLYLINE":
				for i, p in enumerate(ent.p):
					if (i > 0):
						# Longueur minimale d'une edge = 0.1m
						if (distancePoint([start, p]) > Lmin) :
							n += 1
							lineListe.append((point({'x': start.x, 'y': start.y, 'z': 0.0}), point({'x': p.x, 'y': p.y, 'z': 0.0})))
							# print(len(lineListe), start.x, start.y, p.x, p.y)
					start.x = p.x
					start.y = p.y
					# print(i+1, p.x, p.y)
				# lineListe.append((point({'x': p.x, 'y': p.y, 'z': 0.0}), point({'x': ent.p[0].x, 'y': ent.p[0].y, 'z': 0.0})))
			elif ent.type == "LINE":
				if (distancePoint(ent.p) > Lmin):
					n += 1
					lineListe.append((ent.p[0], ent.p[1]))
					# print(len(lineListe), ent.p[0].x, ent.p[0].y, ent.p[1].x, ent.p[1].y)
	
			elif ent.type == "ARC":
				if (abs(ent.startAngle - ent.endAngle) > Lmin):
					n += 1
					lineListe.append((ent.p[0], ent.p[1]))
					# print(len(lineListe), ent.p[0].x, ent.p[0].y, ent.p[1].x, ent.p[1].y)

	# print(len(lineListe))
	return lineListe

	