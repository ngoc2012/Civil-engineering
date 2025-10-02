# -*- coding: utf-8 -*-

class etat():
	def __init__(self, values = None):
		from Core.getVal import getVal
		self.name = ""
		self.niveau = []
		
		# Valeurs extrêmes
		self.deplacement = dict()
		self.Mmax = []
		self.MmaxDecale = []
		self.Mmin = []
		self.MminDecale = []
		self.Vmax = []
		self.Nmin = []
		
		self.buteeSol1max = 0.0
		self.buteeSol2max = 0.0
		
		self.Af = []  # Armatures côté fouille: calculer avec Mmax
		self.At = []  # Armatures côté terre: calculer avec Mmax
		
		self.outputF = []
		self.fissF = []
		self.outputT = []
		self.fissT = []
		# Get values
		getVal(self, values)