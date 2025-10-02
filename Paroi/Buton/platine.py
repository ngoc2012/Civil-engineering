# -*- coding: utf-8 -*-

from Paroi.Box.box import box

class platine(box):
	def __init__(self, values=None):
	    box.__init__(self, values)
	    self.position = None
	    self.length = 0.0
	    self.height = 0.0
	    self.epaisseur = 0.0

	    from Core.getVal import getVal
	    getVal(self, values)

	def getLength(self, diaButon, angleButon):
		import math
		# angleButon: degré
		# Projetion du diametre sur la platine
		TG = diaButon/math.cos(math.radians(90-angleButon))
		# Longueur de la cornière
		LC = math.ceil(diaButon*100)/100
		self.height = LC + 0.150*2
		self.length = max(self.height, math.ceil(TG*100)/100 + 0.150*2)