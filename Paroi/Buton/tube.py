# -*- coding: utf-8 -*-

class tube(object):
	def __init__(self, values=None):
		from Geometre.point import point
		self.id = 0
		self.label = ""
		self.diametre = 0.5
		self.length = 0.0
		self.startPoint = point()
		self.endPoint = point()
		self.midPoint = point()
		self.vector = point()
		self.rotZ = 0.0

		from Core.getVal import getVal
		getVal(self, values)

	def getLength(self):
		self.length = pow(pow((self.startPoint.x - self.endPoint.x),2)+pow((self.startPoint.y - self.endPoint.y),2)+pow((self.startPoint.z - self.endPoint.z),2), 0.5)
		return self.length