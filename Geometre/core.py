# =============================================================================================
# Function definition
# =============================================================================================

import math
"""
Tich vo huong:
a.b = |a||b|cos(a,b)
=> angle = a.b / |a||b|
He qua:
a.b > 0 => cos(a,b) > 0 => alpha < 90° => cung huong
a.b < 0 => cos(a,b) < 0 => alpha > 90° => nguoc huong
"""
def dotProduct3D(a, b):
	return (a.x*b.x + a.y*b.y + a.z*b.z)

def dotProduct2D(a, b):
	return (a.x*b.x + a.y*b.y)

def dot2Ddict(a, b):
	return (a['x']*b['x'] + a['y']*b['y'])

def angle2Ddict(a, b):
	# print(dot2Ddict(a, b), len2Ddict(a), len2Ddict(b) )
	return math.acos(round(dot2Ddict(a, b) / len2Ddict(a) / len2Ddict(b), 8))

def angle2D(start, end):
	return math.acos((start.x*end.x + start.y*end.y)/lengthVector(start)/lengthVector(end))*180/math.pi

def angle3D(a, b):
	return math.acos(dotProduct3D(a, b)/(lengthVector(a)*lengthVector(b)))*180/math.pi

def angleRotation(start, end):
	if (math.fabs(start.x-end.x) < 0.001):
		if (end.y>start.y):
			return 90.0
		else:
			return (-90.0)
	elif (math.fabs(start.y-end.y) < 0.001):
		if (end.x>start.x):
			return 0.0
		else:
			return (180)
	else:
		# return math.atan((start.y-end.y)/(start.x-end.x))*180/math.pi
		phi = math.atan((end.y-start.y)/(end.x-start.x))*180.0/math.pi
		if end.x < start.x:
			return phi+180
		return phi

def angleLineLine(pLine1, pLine2, qLine1, qLine2):
	a1 = pLine1.y - pLine2.y
	b1 = pLine2.x - pLine1.x
	a2 = qLine1.y - qLine2.y
	b2 = qLine2.x - qLine1.x
	return math.acos(math.fabs(a1*a2+b1*b2)/pow(a1*a1 + b1*b1, 0.5)/pow(a2*a2 + b2*b2, 0.5))*180/math.pi

def len2Ddict(a):
	return pow(a['x']*a['x']+a['y']*a['y'], 0.5)

def lengthVector(a):
	return pow(a.x*a.x+a.y*a.y, 0.5)

def	getLettre(n):
	# A => Z : 65 => 90
	if (n < 27):
		return chr(n+64)
	m = int((n-1)/26)
	n -= m*26
	return (chr(m+64)+chr(n+64))
	
def distancePoint(pointList):
	return pow(pow((pointList[0].x - pointList[1].x),2)+pow((pointList[0].y - pointList[1].y),2), 0.5)

def distancePoint2(point1, point2):
	return pow(pow((point1[0] - point2[0]),2)+pow((point1[1] - point2[1]),2), 0.5)

def distance2D(point1, point2):
	return pow(pow((point1.x - point2.x),2)+pow((point1.y - point2.y),2), 0.5)

def distance3D(pointList):
	return math.sqrt(pow((pointList[0].x - pointList[1].x),2)+pow((pointList[0].y - pointList[1].y),2)+pow((pointList[0].z - pointList[1].z),2))

# 2D
"""
Phuong trinh duong thang
A.x + B.y + C = 0
=> VTCP: (A, B), VTPT: (B, -A)
Phuong trinh duong thang qua 2 diem (x1, y1), (x2, y2):
(x2 - x1)(x - x1) + (y2 - y1)(y - y1) = 0
Vi tri tuong doi cua diem va duong thang:
A.x0 + B.y0 + C
(x2 - x1)(x0 - x1) + (y2 - y1)(y0 - y1) = 0 => dot product (p0,p1) (p2,p1)

"""

def distancePointLine2(point, pLine1, pLine2):
	a = pLine1[1] - pLine2[1]
	b = pLine2[0] - pLine1[0]
	c = pLine1[0]*pLine2[1] - pLine1[1]*pLine2[0]
	if (a*a + b*b) < 0.00001:
		return 0.0
	return (a*point[0] + b*point[1] + c)/pow(a*a + b*b, 0.5)

def distancePointLine(point, pLine1, pLine2):
	a = pLine1.y - pLine2.y
	b = pLine2.x - pLine1.x
	c = pLine1.x*pLine2.y - pLine1.y*pLine2.x
	if (a*a + b*b) < 0.00001:
		return 0.0
	return (a*point.x + b*point.y + c)/pow(a*a + b*b, 0.5)
	
def projectPointLine(point1, line1):
	from Geometre.point import point
	xv2 = line1.end.x - line1.start.x
	yv2 = line1.end.y - line1.start.y
	pointOut = point()
	pointOut.x = (xv2*xv2*point1.x + yv2*yv2*line1.start.x + xv2*yv2*(point1.y-line1.start.y))/(xv2*xv2 + yv2*yv2)
	pointOut.y = (yv2*yv2*point1.y + xv2*xv2*line1.start.y + xv2*yv2*(point1.x-line1.start.x))/(xv2*xv2 + yv2*yv2)
	return pointOut

def betweenPoints(pointB, point1, point2):
	from Geometre.point import point
	v1 = point()
	v2 = point()
	v1.x = pointB.x - point1.x
	v1.y = pointB.y - point1.y
	v2.x = pointB.x - point2.x
	v2.y = pointB.y - point2.y
	
	return (dotProduct(v1, v2) <= 0)

def intersectionLines(line1, line2):
	from Geometre.point import point
	v1 = point()
	v1.x = line1.end.x - line1.start.x
	v1.y = line1.end.y - line1.start.y
	v2 = point()
	v2.x = line2.end.x - line2.start.x
	v2.y = line2.end.y - line2.start.y
	a = v2.y*v1.x - v1.y*v2.x
	b = point()
	if abs(a) < 0.0001:
		return False
	else:
		b.x = (v1.x*v2.y*line2.start.x - v2.x*v1.y*line1.start.x + v1.x*v2.x*(line1.start.y-line2.start.y))/a
		b.y = (v1.x*v2.y*line1.start.y - v2.x*v1.y*line2.start.y + v1.y*v2.y*(line2.start.x-line1.start.x))/a
		return b

def touchLines(line1, line2):
	intersectList = []
	for L1 in line1:
		for L2 in line2:
			intersect = intersectionLines(L1, L2)
			if intersect:
				if betweenPoints(intersect, L1.start, L1.end) & betweenPoints(intersect, L2.start, L2.end):
					intersectList.append(intersect)
	return intersectList