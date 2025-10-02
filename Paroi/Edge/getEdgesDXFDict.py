# -*- coding: utf-8 -*-

# * ==============================================================
# TODO: Get edges from dxf files
# * ==============================================================
def getEdgesDXFDict(Lmin, fileDXFname, dxfLayers, dxfEntities):
	from Geometre.point import point
	from Geometre.core import distancePoint
	from Parser.DXF.dxf import readDXF

	lineListe = []
	
	entList = readDXF(fileDXFname)
	start = point()
	n = 0
	for ent in entList:
		if (ent.layer in dxfLayers) & (ent.isBlock == False) & (ent.type in dxfEntities):
			if ent.type == "LWPOLYLINE":
				for i, p in enumerate(ent.p):
					if (i > 0):
						# Longueur minimale d'une edge = 0.1m
						if (distancePoint([start, p]) > Lmin) :
							n += 1
							lineListe.append([{'x': start.x, 'y': start.y}, {'x': p.x, 'y': p.y}])
					start.x = p.x
					start.y = p.y
			elif ent.type == "LINE":
				if (distancePoint(ent.p) > Lmin):
					n += 1
					lineListe.append([{'x': ent.p[0].x, 'y': ent.p[0].y}, {'x': ent.p[1].x, 'y': ent.p[1].y}])
					# lineListe.append((ent.p[0], ent.p[1]))
	
			elif ent.type == "ARC":
				if (abs(ent.startAngle - ent.endAngle) > Lmin):
					n += 1
					lineListe.append([{'x': ent.p[0].x, 'y': ent.p[0].y}, {'x': ent.p[1].x, 'y': ent.p[1].y}])
					# lineListe.append((ent.p[0], ent.p[1]))

	return lineListe

	