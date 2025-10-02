# -*- coding: utf-8 -*-


from Paroi.Box.box import box

class paroi(box):
	def __init__(self, values):
		box.__init__(self)
		self.FreeCADenviroment = False
		self.LpanMin = 0.0		# Longueur de panneau minimale à considérée
		self.benneList = []		# List des machines
		self.butonList = []		# List des butons
		self.coupeList = dict()		# List des coupes
		self.lierneList = []	# List des liernes
		self.casDeChargeList = []	# List de cas de 
		self.cageOffsetUpdateValue = []
		self.edgeList = []		# List des edges
		self.panneauList = []	# List des panneaux
		self.cageList = []		# List des cages
		self.notes = []
		# self.nTirants = 0
		
		self.materiaux = None
		
		from Core.getVal import getVal
		getVal(self, values)
	
	def getVolume(self):
		volume = 0
		for pan in self.panneauList:
			volume += pan.getVolume()
		return volume

	

	

	
	
	

	

	