# -*- coding: utf-8 -*-

# * =============================================================================================
# TODO: Buton
# * =============================================================================================

from Paroi.Buton.tube import tube
from Metal.tubeMetal import tubeMetal

def angleButon(angle):
	if angle < 0:
		angle += 360
	if angle >= 180:
		angle -= 180
	return angle

class buton(tube, tubeMetal):
	def __init__(self, values=None):
		from Paroi.Buton.bout import bout
		super(buton, self).__init__()
		self.start = None
		self.end = None
		self.n = 1			# Position de buton dans la liste des lits
		self.startBout = bout()
		self.endBout = bout()

		from Core.getVal import getVal
		# self.K = 10000.0 # (t/m)/m
		getVal(self, values)
		
	def getAngles(self):
		from Geometre.point import point
		from Geometre.core import angleRotation, dot2Ddict

		self.rotZ = angleRotation(self.startPoint, self.endPoint)
		self.startBout.angle = angleButon(self.rotZ - self.startBout.pan.rotZ)
		self.endBout.angle = angleButon(self.rotZ - self.endBout.pan.rotZ)
		dot = dot2Ddict({
			'x': self.startBout.pan.start.x - self.startBout.pan.x,
			'y': self.startBout.pan.start.y - self.startBout.pan.y, 
			},
			{
			'x': self.endBout.pan.start.x - self.endBout.pan.x,
			'y': self.endBout.pan.start.y - self.endBout.pan.y,
			})
		minLength = min(self.startBout.pan.length/2, self.endBout.pan.length/2)
		if dot < minLength:
			self.endBout.angle = 180 - self.endBout.angle
		if (self.startBout.angle > 90) & (self.endBout.angle > 90):
			self.startBout.angle = 180 - self.startBout.angle
			self.endBout.angle = 180 - self.endBout.angle
		if (dot > minLength) & (self.startBout.angle < 90) & (self.endBout.angle < 90):
			self.startBout.angle = 180 - self.startBout.angle
	
	def predim(self):
		next