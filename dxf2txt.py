# -*- coding: utf-8 -*-

def distancePoint(p1, p2):
    return pow((p1['x']-p2['x'])*(p1['x']-p2['x']) + (p1['y']-p2['y'])*(p1['y']-p2['y']), 0.5)

import os
# from importJson import importJson
import sys
# if len(sys.argv) < 5:
# 	print("Paramètres insuffisantes")
# 	raise SystemExit(0)

folder = sys.argv[1]
fileDXFname = sys.argv[2]
dxfLayers = sys.argv[3].split(",")
dxfEntities = sys.argv[4].split(",")
coorName = sys.argv[5]
segmentName = sys.argv[6]

from readDXF import readDXF
import math
lineListe = []

print(fileDXFname)

entList = readDXF(folder + fileDXFname)
n = 0
start = {}
Lmin = 0.01

roundValue = 100.0
for ent in entList:
	if (ent.layer in dxfLayers) & (ent.isBlock == False) & (ent.type in dxfEntities):
		if ent.type == "LWPOLYLINE":
			for i, p in enumerate(ent.p):
				if (i > 0):
					# Longueur minimale d'une edge = 0.1m
					if (distancePoint(start, p) > Lmin) :
						n += 1
						lineListe.append([{'x': round(start['x']*roundValue)/roundValue, 'y': round(start['y']*roundValue)/roundValue}, {'x': round(p['x']*roundValue)/roundValue, 'y': round(p['y']*roundValue)/roundValue}])
						
				start['x'] = p['x']
				start['y'] = p['y']
		elif ent.type == "LINE":
			if (distancePoint(ent.p[0], ent.p[1]) > Lmin):
				n += 1
				lineListe.append([{'x': round(ent.p[0]['x']*roundValue)/roundValue, 'y': round(ent.p[0]['y']*roundValue)/roundValue}, {'x': round(ent.p[1]['x']*roundValue)/roundValue, 'y': round(ent.p[1]['y']*roundValue)/roundValue}])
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

def checkPointExiste(p0, points):
    for p in points:
        if (p0['x'] == p['x']) & (p0['y'] == p['y']):
            return True
    return False

def getPointId(p0, points):
    for i, p in enumerate(points):
        if (p0['x'] == p['x']) & (p0['y'] == p['y']):
            return i+1
    return -1

points = []
for line in lineListe:
    if not checkPointExiste(line[0], points):
        points.append(line[0])
    if not checkPointExiste(line[1], points):
        points.append(line[1])

for line in lineListe:
    line[0]['p'] = getPointId(line[0], points)
    line[1]['p'] = getPointId(line[1], points)

coorTxt = ""        
for i, p in enumerate(points):
    coorTxt += str(p['x']) + " " + str(p['y']) + " " + str(i+1) + "\n"

segmentTxt = ""
for i, line in enumerate(lineListe):
    segmentTxt += str(line[0]['p']) + " " + str(line[1]['p']) + " " + str(i+1) + "\n"

fCoor = open(folder + coorName, "w", encoding='utf-8')
fCoor.write(coorTxt)

fSegment = open(folder + segmentName, "w", encoding='utf-8')
fSegment.write(segmentTxt)