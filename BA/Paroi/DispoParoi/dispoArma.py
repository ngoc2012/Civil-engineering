# -*- coding: utf-8 -*-

import numpy as np

from Core.getVal import getVal

from Geometre.line import line

from BA.bar import bar

from BA.Paroi.DispoParoi.loi import loi

class dispoArma(object):
	def __init__(self, values=None):
		self.sup = 0.0
		self.inf = 0.0
		self.loi = loi()
		self.barList = []       # mm
		self.longueur = 5		# mm
		self.poids = 0.0		# kg
		self.Alines = []
		self.nBars = 0
		self.arret = []
		self.recouvrement= 0.0  # fois
		self.plt = None
		self.dispList = []
		self.espacement = ''
		# Get values
		getVal(self, values)	

		self.limite = {
        'Min' : {
            'poids': 0,  
        },
        'Unite' : {
            'poids': "kg",
        },
        'Legend' : {
            'poids': "Poids total d'acier (kg)",
        }}


	def plotAlines(self, plt, Alines, prop):
	    for line in Alines:
	        linePlot = plt.plot([line.start.x, line.end.x], [line.start.z, line.end.z])
	        plt.setp(linePlot, color=prop['color'], linewidth=prop['linewidth'])   	
	
	def plotBars(self, plt, prop, firstBar, textDist):
	    A = 0.0
	    for bar in self.barList:
	        # print("Armatures: "+ str(bar.nBars) + "HA"+ str(bar.diametre) + ", A = " + str(bar.section) + ", start = " + str(bar.start.z) + ", end = " + str(bar.end.z))
	        A += firstBar
	        linePlot = plt.plot([A, A], [bar.start.z, bar.end.z])
	        plt.setp(linePlot, color=prop['color'], linewidth=prop['linewidth'])
	        # Text armatures
	        plt.text(A+textDist, bar.start.z/2+bar.end.z/2, str(bar.nBars) + "HA" +str(int(bar.diametre)), rotation=90.0)
	        # Text niveaux
	        plt.text(A, bar.start.z, str(bar.start.z))
	        plt.text(A, bar.end.z-0.2, str(bar.end.z))    

	def getArret(self):
		self.arret = []
		for line1 in self.Alines:
			line2 = line({'start': {'z': line1.start.z}, 'end': {'z': line1.end.z}})
			for bar in self.barList:
				bar.recouvrement = self.recouvrement
				line2.start.x += bar.getAncrageBar(line1.start.z)
				line2.end.x += bar.getAncrageBar(line1.end.z)
			self.arret.append(line2)    

	def getPrincipal(self, Amin, sup, inf):
		Ap = bar({'start':{'z': sup}, 'end':{'z': inf}, 'recouvrement': self.recouvrement, 'type': 'principal'})
		Ap.getBars(Amin, self.loi, self.espacement)
		self.nBars = Ap.nBars
		self.barList.append(Ap) 
		self.getArret()

	def getPrincipalNbars(self, Amin, sup, inf, nBars):
		Ap = bar({'start':{'z': sup}, 'end':{'z': inf}, 'recouvrement': self.recouvrement, 'type': 'principal'})
		Ap.nBars = nBars
		Ap.getDiametre(Amin)
		self.nBars = nBars
		self.barList.append(Ap) 
		self.getArret()

	def getRenfort(self, roundValue):
		Amax = 0.0
		Amax0 = 0.0
		Amax1 = 0.0
		sup = 0.0
		for j, line in enumerate(self.Alines):
			Amax1 = max(line.start.x - self.arret[j].start.x, line.end.x - self.arret[j].end.x)
			# Get the start of the reinforcement
			if ((Amax0 <= 0.0) & (Amax1 > 0.0)) | (j==0):
				sup = np.ceil(line.start.z/roundValue)*roundValue
			# ===========================================
			# Nouveau renfort
			if ((Amax0 > 0.0) & (Amax1 <= 0.0)) | ((j==(len(self.Alines)-1)) & (Amax > 0)):
				# Armatures de renfort
				Ar = bar({'recouvrement': self.recouvrement, 'type': 'renfort'})
				Ar.start.z = sup
				Ar.end.z = np.floor(line.end.z/roundValue)*roundValue
				# Compare 2 case: nBars/2 and nBars
				Ar.nBars = self.nBars/2
				Ar.getDiametre(Amax)	
				section1 = Ar.section
				Ar.nBars = self.nBars
				Ar.getDiametre(Amax)
				if (Ar.section > section1) & (Ar.diametre < 25):
					Ar.nBars = self.nBars/2
					Ar.getDiametre(Amax)
				self.barList.append(Ar)
				Amax = 0.0
			else:
				Amax = max(Amax, Amax1)
			Amax0 = Amax1
		self.getArret()

	def reglage(self, barR, step, roundValue):
		# =================================================
		# Réglage les niveaux
		self.getArret()
		ready = False
		while not ready:
			Lr = barR.recouvrement*barR.diametre/1000
			for j, line in enumerate(self.Alines):
				if max(line.start.x - self.arret[j].start.x, line.end.x - self.arret[j].end.x) >= 0.0:
					if (line.start.z <= barR.start.z) & (line.end.z >= (barR.start.z - Lr)):
						barR.start.z = round(barR.start.z + step, 1)
					if (line.start.z >= barR.end.z) & (line.end.z <= (barR.end.z + Lr)):
						barR.end.z = round(barR.end.z - step, 1)
			self.getArret()
			ready = True
			for j, line in enumerate(self.Alines):
				if max(line.start.x - self.arret[j].start.x, line.end.x - self.arret[j].end.x) >= 0.0:
					if (line.start.z <= barR.start.z) & (line.end.z >= (barR.start.z - Lr)):
						ready = False
					if (line.start.z >= barR.end.z) & (line.end.z <= (barR.end.z + Lr)):
						ready = False
			
		barR.start.z = np.ceil(barR.start.z/roundValue)*roundValue
		barR.start.z = round(barR.start.z/roundValue)*roundValue
		barR.end.z = np.floor(barR.end.z/roundValue)*roundValue
		barR.end.z = round(barR.end.z/roundValue)*roundValue
		self.getArret()

	def getPoids(self):
		self.poids = 0.0
		for bar in self.barList:
			self.poids += bar.nBars*bar.section*(bar.start.z-bar.end.z)*0.7850	# kg
		self.poids = round(self.poids)
	
	def getArma(self, A, step, roundValue, method, nBars):
		if method == 'section':
			self.getPrincipal(A, self.sup, self.inf)
		elif method == 'nBars':
			self.getPrincipalNbars(A, self.sup, self.inf, nBars)
		for barR in self.barList:
			self.reglage(barR, step, roundValue) 	
		self.getRenfort(roundValue)
		for barR in self.barList:
			self.reglage(barR, step, roundValue) 
		self.getPoids()
	
	def replaceRenfort(self, liste, step, roundValue):
		barRlist = []
		for barR in self.barList:
			if barR.type == 'renfort':
				barRlist.append(barR)
		for n in liste:
			if n < len(barRlist):
				barN = barRlist[n]
				sup = max(barN.start.z, barN.end.z)
				inf = min(barN.start.z, barN.end.z)
				Amax = 0.0
				for i in range(len(self.Alines)):
					if (self.Alines[i].start.z <= sup) & (self.Alines[i].start.z >= inf):
						Amax = max(Amax, self.Alines[i].start.x)
					if (self.Alines[i].end.z <= sup) & (self.Alines[i].end.z >= inf):
						Amax = max(Amax, self.Alines[i].end.x)
				print("Amax = " + str(Amax))
				# If section dépasse phi 40 => inpossible de remplacer
				if self.nBars*12.566 >= Amax:
					barN.nBars = self.nBars
					barN.getDiametre(Amax)
					barN.start.z = sup
					barN.end.z = inf
					barN.type = 'principal'
					self.insertPrincipal(barN)
					for i in range(2):
						self.reglage(barN, step, roundValue)
						self.rangePrincipal(barN)
		self.getPoids()

	def insertPrincipal(self, barN):
		for barP in self.barList:
			if (barP.type == 'principal') & (barP is not barN) & (barP.start.z > barN.start.z) & (barP.end.z < barN.end.z):
				LrP = min(barP.recouvrement*barP.diametre/1000, barN.recouvrement*barN.diametre/1000)
				if (barN.start.z > (barP.start.z - LrP)) & (barN.end.z < (barP.end.z + LrP)):
					barN.start.z = barP.start.z
					barN.end.z = barP.end.z
					barP.diametre = 0.0
				elif (barN.start.z > (barP.start.z - 2*LrP)):
					barN.start.z = barP.start.z
					barP.start.z = barN.end.z + LrP
				elif (barN.end.z < (barP.end.z + 2*LrP)):
					barN.end.z = barP.end.z
					barP.end.z = barN.start.z - LrP
				else:
					Ap = bar({'start':{'z': barN.end.z + LrP}, 'end':{'z': barP.end.z}, 'recouvrement': self.recouvrement, 'type': 'principal'})
					Ap.nBars = self.nBars
					Ap.diametre = barP.diametre
					self.barList.append(Ap)
					barP.end.z = barN.start.z - LrP
		self.getArret()
	
	def dividePrincipal(self, recouvrementList):
		for r in recouvrementList:
			# print r
			for i in range(len(self.barList)):
				barP = self.barList[i]
				if (barP.type == 'principal') & (r[0] <= barP.start.z) & (r[1] >= barP.end.z):
					print(barP.start.z, barP.end.z)
					Ap = bar({'start':{'z': r[0]}, 'end':{'z': barP.end.z}, 'recouvrement': self.recouvrement, 'type': 'principal'})
					Ap.nBars = self.nBars
					Ap.diametre = barP.diametre
					self.barList.append(Ap)
					barP.end.z = r[1]

	def rangePrincipal(self, barN):
		for barP in self.barList:
			if (barP.type == 'principal') & (barP is not barN):
				LrP = min(barP.recouvrement*barP.diametre/1000, barN.recouvrement*barN.diametre/1000)
				if (barP.start.z < barN.start.z) & (barP.start.z > (barN.end.z + LrP)):
					barP.start.z = barN.end.z + LrP
				if (barP.end.z > barN.end.z) & (barP.end.z < (barN.start.z - LrP)):
					barP.end.z = barN.start.z - LrP
		self.getArret()
	
	def coupeBarres(self, niveau, position):
		for bar in self.barList:
			if (position == 'start') & (bar.start.z > niveau):
				bar.start.z = niveau
			if (position == 'end') & (bar.end.z < niveau):
				bar.end.z = niveau