# -*- coding: utf-8 -*-

from Geometre.arc import arc

class box(arc):
	def __init__(self, values = None):
		from Core.getVal import getVal
		from Geometre.point import point

		self.id = 0
		self.type = ""
		self.label = "0"
		self.coupe = ""	# Coupe de calcul
		self.x = 0.0
		self.y = 0.0
		self.volume = 0.0
		self.ASpm = 1.0
		self.AIpm = 0.0
		self.rotZ = 0.0
		self.offsetValue = 0.0
		self.vector = point()	# Direction
		self.idList = []
		self.parent = None
		self.startChild = None
		self.endChild = None
		self.startContinu = True
		self.endContinu = True
		self.childrenList = []		# List des children
		
		arc.__init__(self, values)
		if values != None:
			getVal(self, values)

	def getLength(self):
		# print("getLength", self.end.x, self.end.y, self.start.x, self.start.y, self.length, pow(pow((self.start.x - self.end.x), 2.0) + pow((self.start.y - self.end.y), 2.0), 0.5))
		self.length = pow(pow((self.start.x - self.end.x), 2.0) + pow((self.start.y - self.end.y), 2.0), 0.5)
		return self.length
		
	def getVolume(self):
		self.volume = (self.ASpm - self.AIpm)*self.length*self.epaisseur
		return self.volume

	# def drawBox(self, textList, roundVal = None):
	# 	import re
	# 	import FreeCAD, Part
	# 	from Core.attr import getChildAttr

	# 	if (self.length <= 0):
	# 		return 0
	# 	Box1 = FreeCAD.ActiveDocument.addObject("Part::Box", "Box"+str(id(self)))
	# 	# APP
	# 	handle = FreeCAD.ActiveDocument.getObject(Box1.Label)
	# 	handle.Length = self.length
	# 	handle.Width = self.epaisseur
	# 	handle.Height = (self.ASpm-self.AIpm)
	# 	handle.Placement=FreeCAD.Placement(FreeCAD.Vector(self.x-self.length/2, self.y-self.epaisseur/2,self.AIpm), FreeCAD.Rotation(FreeCAD.Vector(0,0,1),0), FreeCAD.Vector(0,0,0)).multiply(handle.Placement)
	# 	handle.Placement=FreeCAD.Placement(FreeCAD.Vector(0, 0 ,0), FreeCAD.Rotation(FreeCAD.Vector(0,0,1),self.rotZ), FreeCAD.Vector(self.x, self.y,0)).multiply(handle.Placement)
	# 	FreeCAD.ActiveDocument.getObject(self.__class__.__name__).addObject(handle)

	# 	text = ""
	# 	# print textList
	# 	for t in textList[self.__class__.__name__+"Text"]:
	# 		val = getChildAttr(self,t)
			
	# 		# Get last attribute and eliminate index part
	# 		t1 = t.split('.')
	# 		t2 = re.split(r'\[|\]', t1[len(t1)-1])
			
	# 		if roundVal != None:
	# 			# Check if the value must be round
	# 			for roundV in roundVal:
	# 				if t2[0] in roundV['attrList']:
	# 					val = round(val, roundV['round'])

	# 		text += str(val) + "|"
	# 	if text != "":
	# 		import Draft #, Part, Arch
	# 		text = text[0:len(text)-1]	# Eliminate last "|"
	# 		txt = Draft.makeText(text, point=FreeCAD.Vector(self.x/2 + self.x/2, self.y/2 + self.y/2))
	# 		FreeCAD.ActiveDocument.getObject(self.__class__.__name__+"Text").addObject(txt)
	def getCenter(self):
		self.x = self.start.x/2.0 + self.end.x/2.0
		self.y = self.start.y/2.0 + self.end.y/2.0

	def getStartEnd(self):
		import math
		self.start.x = self.x - self.length/2.0*math.cos(math.radians(self.rotZ))
		self.start.y = self.y - self.length/2.0*math.sin(math.radians(self.rotZ))
		self.end.x = self.x + self.length/2.0*math.cos(math.radians(self.rotZ))
		self.end.y = self.y + self.length/2.0*math.sin(math.radians(self.rotZ))

	def checkStartEndContinu(self, panneauList):
		from Geometre.core import distance2D
		# Vérifier si le panneau est continu avec le panneau avant et après
		# Si start continu => start panneau primire offsetWS
		# Si end continu => end panneau primire offsetWS
		self.startContinu = False
		self.endContinu = False
		for pan in panneauList:
			if self.id != pan.id:
				if (distance2D(self.start, pan.start) < 0.01) | (distance2D(self.start, pan.end) < 0.01):
					self.startContinu = True
				if (distance2D(self.end, pan.start) < 0.01) | (distance2D(self.end, pan.end) < 0.01):
					self.endContinu = True

	def offsetAngle(self, offsetValue):
		import math
		self.getLength()
		self.start.x -= offsetValue*math.cos(math.radians(self.rotZ))
		self.start.y -= offsetValue*math.sin(math.radians(self.rotZ))
		self.end.x += offsetValue*math.cos(math.radians(self.rotZ))
		self.end.y += offsetValue*math.sin(math.radians(self.rotZ))

		self.start.x += offsetValue*math.cos(math.radians(self.rotZ-90))
		self.start.y += offsetValue*math.sin(math.radians(self.rotZ-90))
		self.end.x += offsetValue*math.cos(math.radians(self.rotZ-90))
		self.end.y += offsetValue*math.sin(math.radians(self.rotZ-90))
		

	def offset(self, offsetValue = None):
		import math
		if offsetValue != None:
			self.offsetValue = offsetValue
		if (math.fabs(self.offsetValue) > 0):
			self.x += self.offsetValue*math.cos(math.radians(self.rotZ))
			self.y += self.offsetValue*math.sin(math.radians(self.rotZ))
		# print(self.offsetValue)
		# Update coordinate of the start and end points
		self.getStartEnd()
	
	def getPolyline(self):
		import math
		point1X = self.start.x + self.epaisseur/2.0*math.sin(math.radians(self.rotZ))
		point1Y = self.start.y - self.epaisseur/2.0*math.cos(math.radians(self.rotZ))
		point2X = self.end.x + self.epaisseur/2.0*math.sin(math.radians(self.rotZ))
		point2Y = self.end.y - self.epaisseur/2.0*math.cos(math.radians(self.rotZ))
		point3X = self.end.x - self.epaisseur/2.0*math.sin(math.radians(self.rotZ))
		point3Y = self.end.y + self.epaisseur/2.0*math.cos(math.radians(self.rotZ))
		point4X = self.start.x - self.epaisseur/2.0*math.sin(math.radians(self.rotZ))
		point4Y = self.start.y + self.epaisseur/2.0*math.cos(math.radians(self.rotZ))
		
		# print(self.start.x, self.start.y, self.end.x, self.end.y, self.rotZ)
		# print([point1X, point1Y, point2X, point2Y, point3X, point3Y, point4X, point4Y])
		return [point1X, point1Y, point2X, point2Y, point3X, point3Y, point4X, point4Y]
	
	def getTirantLine(self, pos, Ll, Ls, cote = 1.0):
		# Pos des tirants: 1/2 | 1/4, 3/4 | 1/6, 3/6, 5/6
		import math
		# print(pos, Ll, Ls)
		startX = self.start.x + pos*(self.end.x -self.start.x) - cote*self.epaisseur/2.0*math.sin(math.radians(self.rotZ))
		startY = self.start.y + pos*(self.end.y -self.start.y) + cote*self.epaisseur/2.0*math.cos(math.radians(self.rotZ))
		sin = math.sin(math.radians(self.rotZ))
		cos = math.cos(math.radians(self.rotZ))
		startXS = startX + cote*Ll*sin
		startYS = startY - cote*Ll*cos
		Llibre = [(startX, startY), (startXS, startYS)]
		unitePan = {'x': (self.end.x - self.start.x)/self.length, 'y': (self.end.y - self.start.y)/self.length}
		RS = 0.1
		Lscellement = [
			(startXS + RS*unitePan['x'], startYS + RS*unitePan['y']), 
			(startXS + RS*unitePan['x'] + cote*Ls*sin, startYS + RS*unitePan['y'] - cote*Ls*cos),
			(startXS - RS*unitePan['x'] + cote*Ls*sin, startYS - RS*unitePan['y'] - cote*Ls*cos),
			(startXS - RS*unitePan['x'], startYS - RS*unitePan['y']),
			(startXS + RS*unitePan['x'], startYS + RS*unitePan['y'])
			]
		return {
			'Llibre': Llibre,
			'Lscellement': Lscellement
		}

	