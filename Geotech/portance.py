# -*- coding: utf8 -*-

import math

from Geotech.fondation import fondation
# from Charges.charge import charge

from Core.importJson import importJson

gammaCrt = importJson("C:/Users/mnnguyen/Documents/Gcpm/codes/Geotech/" + "gammaCrt.json")
gammaRd1Json = importJson("C:/Users/mnnguyen/Documents/Gcpm/codes/Geotech/" + "gammaRd1.json")

class portance(fondation):
	def __init__(self, values=None):
		super(portance, self).__init__(values)

		from Core.importJson import importJson
		self.qst = 0.0
		self.ple = 0.0
		self.Eme = 0.0
		self.Def = 0.0
		self.kp = 0.0
		self.gammaRd1 = {
			"COMP": 1.15,
			"TRAC": 1.4
		}
		self.gammaRd2 = {
			"CARA": {
				"TRAC": 1.15,
				"COMP": 1.1
			},
			"ACC": {
				"TRAC": 1.05,
				"COMP": 1.0
			}
		}

		# Effet de groupe
		self.Ce = 1.0
		self.paramCe = {
			"n": 1.0,
			"m": 1.0,
			"d": 10.0
		}
		self.coucheList = []

		# * ======================================
		# TODO: Résistance
		self.Rb = 0.0
		self.Rs = 0.0
		self.Rst = 0.0
		self.Rck = 0.0
		self.Rtk = 0.0

		# * ======================================
		# TODO: Raideurs verticales
		self.Kt = 0.0
		self.Kq = 0.0
		self.Kqmax = 0.0
		self.Kqmin = 0.0

		# * ======================================
		# TODO: Arrachement
		self.Rta = {
			"calcul": False,
			# "DtubeMax": 0.0,
			"niveau": [],
			"qstCumul": [],
			"RtaCumul": [],
			"RsTotal": []
		}
		self.DtubeMax = 0.0
		self.nivFrotAbsoluArra = None
		self.niveau = []
		self.qstCumul = []
		self.RtaCumul = []
		self.RsTotal = []
		self.Rrupture = []

		self.eleList = []
		self.RstGtotal = []
		self.RstCtotal = []
		self.Ri = []
		
		self.val = importJson("C:/Users/mnnguyen/Documents/Gcpm/codes/Geotech/" + "etatList.json")
		self.craie = False
		
		from Core.getVal import getVal
		getVal(self, values)

	def getRtaCumul(self, eleList, niveau, Rpieu):
		import math

		# §C.3.2 Facteurs partiels pour les paramètres des sols et les résistances
		gammaPhip = 1.25
		gammaCp = 1.25

		RtaCumul = 0.0
		# for k in range(len(eleList)-1, -1, -1):
		R = [0.0 for i in range(len(eleList) + 1)]
		Rta = [0.0 for i in range(len(eleList) + 1)]
		Vt = [0.0 for i in range(len(eleList))]
		h = [0.0 for i in range(len(eleList))]
		tan = [0.0 for i in range(len(eleList))]
		Gt = [0.0 for i in range(len(eleList))]
		c = [0.0 for i in range(len(eleList))]
		R[-1] = Rpieu

		GtTotal = 0.0
		cTotal = 0.0
		R[-1] = self.diametre

		#print("portance", self.section)
		# print("portance gammaS", eleList[0].couche.gammaS)
		for i in range(len(eleList)-1, -1, -1):
			gammaRd1 = gammaRd1Json['TRAC'][eleList[i].couche.typeSol][self.categorie-1]
			if eleList[i].etatSup.niveau > niveau:
				# Rayons
				h[i] = eleList[i].etatSup.niveau - max(eleList[i].etatInf.niveau, niveau)
				tan[i] = math.tan(math.radians(eleList[i].couche.phi/gammaPhip))
				R[i] = min(R[i+1] + h[i]*tan[i], self.DtubeMax/2.0)

				# Volume de terre d'une couche
				if R[i] == R[i+1]:
					Vt[i] = math.pi*R[i]*R[i]*h[i]
				else:
					hConei1 = R[i+1]/tan[i]
					hConei = hConei1 + h[i]
					Vt[i] = math.pi/3.0*(hConei*R[i]*R[i] - hConei1*R[i+1]*R[i+1])

				# Poids de sols + béton
				if eleList[i].etatSup.niveau > self.nappe:
					# print("portance gamma", eleList[i].couche.gamma)
					#Gt[i] = (Vt[i]-math.pi*pow(self.diametre,2)/4.0)*eleList[i].couche.gamma + math.pi*pow(self.diametre,2)/4.0*24.0
					Gt[i] = max(Vt[i] - self.section, 0.0)*eleList[i].couche.gamma + self.section*24.0
				else:
					# print("portance gammaS", eleList[i].couche.gammaS)
					#Gt[i] = (Vt[i]-math.pi*pow(self.diametre,2)/4.0)*Vt[i]*eleList[i].couche.gammaS + math.pi*pow(self.diametre,2)/4.0*14.0
					#Gt[i] = (Vt[i]-math.pi*pow(self.diametre,2)/4.0)*eleList[i].couche.gammaS + math.pi*pow(self.diametre,2)/4.0*14.0
					Gt[i] = max(Vt[i] - self.section, 0.0)*eleList[i].couche.gammaS + self.section*14.0

				# Cohésion
				c[i] = math.pi*(R[i]*R[i] - R[i+1]*R[i+1])*eleList[i].couche.c/gammaCp/tan[i]

			GtTotal += Gt[i]
			cTotal += c[i]
			RtaCumul += (Gt[i] + c[i])/gammaRd1

		return RtaCumul, GtTotal, cTotal, R

	def getRta(self, eleList, Rpieu):
		from Pieu.Sollicitation.maillage import mailleCouche
		# print("Nappe ", self.nappe)

		if len(eleList) == 0:
			# print('maille')
			eleList = mailleCouche(self)
			# print(eleList[0].etatSup.niveau, eleList[-1].etatInf.niveau)

		import math
		
		# self.Rst = 1000000000.0

		self.RtaCumul = [0.0 for i in range(len(eleList) + 1)]
		self.RsTotal = [0.0 for i in range(len(eleList) + 1)]
		self.niveau = [0.0 for i in range(len(eleList) + 1)]

		self.RstGtotal = [0.0 for i in range(len(eleList) + 1)]
		self.RstCtotal = [0.0 for i in range(len(eleList) + 1)]

		qst = [0.0 for i in range(len(eleList))]
		self.qstCumul = [0.0 for i in range(len(eleList) + 1)]

		# range(start, stop, step)
		print("nivFrotAbsoluArra", self.nivFrotAbsoluArra)
		for i in range(len(eleList)-1, -1, -1):
			niveauReduction = self.inf + 25.0
			# Frottement latéral normal
			if (self.typeFondation in ["FS", "FB", "FSR", "FBR", "PU", "barrette"]) & ((self.supEff - self.inf) > 25.0) & (niveauReduction < eleList[i].etatInf.niveau):
				qst[i] = (eleList[i].etatSup.niveau - eleList[i].etatInf.niveau)*self.Ce*self.perimetre*eleList[i].couche.qs*0.5

			elif (self.typeFondation in ["FS", "FB", "FSR", "FBR", "PU", "barrette"]) & ((self.supEff - self.inf) > 25.0) & (niveauReduction < eleList[i].etatSup.niveau):
				qst[i] = (eleList[i].etatSup.niveau - niveauReduction)*self.Ce*self.perimetre*eleList[i].couche.qs*0.5 + (niveauReduction - eleList[i].etatInf.niveau)*self.Ce*self.perimetre*eleList[i].couche.qs

			else:
				qst[i] = (eleList[i].etatSup.niveau - eleList[i].etatInf.niveau)*self.Ce*self.perimetre*eleList[i].couche.qs
			# qst[i] = (eleList[i].etatSup.niveau - eleList[i].etatInf.niveau)*self.Ce*self.perimetre*eleList[i].couche.qs
			
			self.qstCumul[i] = qst[i] + self.qstCumul[i+1]

		
		# print(self, eleList)
		for i in range(len(eleList)):
			self.niveau[i] = eleList[i].etatSup.niveau
			self.RtaCumul[i], self.RstGtotal[i], self.RstCtotal[i], Ri0 = self.getRtaCumul(eleList, eleList[i].etatSup.niveau, Rpieu)
			self.RsTotal[i] = self.RtaCumul[i] + self.qstCumul[i]
			# self.Rst = min(self.Rst, self.RsTotal[i])
			if self.RsTotal[i] < self.Rst:
				Ri = Ri0
		
		self.niveau[i+1] = eleList[i].etatInf.niveau
		self.RtaCumul[i+1], self.RstGtotal[i+1], self.RstCtotal[i+1], Ri0 = self.getRtaCumul(eleList, eleList[i].etatInf.niveau, Rpieu)
		self.RsTotal[i+1] = self.RtaCumul[i+1] + self.qstCumul[i+1]
		# self.Rst = min(self.Rst, self.RsTotal[i+1])
		if self.RsTotal[i+1] < self.Rst:
			Ri = Ri0
		
		if self.nivFrotAbsoluArra != None:
			self.Rst = min(self.Rst, self.Rs['TRAC'], min([self.RsTotal[i] for i in range(len(eleList)) if eleList[i].etatInf.niveau >= self.nivFrotAbsoluArra]))
			self.Rs['TRAC'] = min(self.Rst, self.Rs['TRAC'], min([self.RsTotal[i] for i in range(len(eleList)) if eleList[i].etatInf.niveau >= self.nivFrotAbsoluArra]))
		else:
			self.Rst = min(self.Rst, self.Rs['TRAC'], min(self.RsTotal))
			self.Rs['TRAC'] = min(self.Rst, self.Rs['TRAC'], min(self.RsTotal))
		# for i in range(len(eleList)):
		# 	print(
		# 		round(eleList[i].etatSup.niveau ,3),
		# 		round(eleList[i].etatInf.niveau ,3), 
		# 		eleList[i].couche.phi, 
		# 		eleList[i].couche.gamma, 
		# 		eleList[i].couche.c,
		# 		round(qst[i] ,3),
		# 		# round(qstCumul[i-1] ,3),
		# 		round(qstCumul[i] ,3),
		# 		# round(RtaCumul[i-1] ,3),
		# 		round(RtaCumul[i] ,3),
		# 		# round(RsTotal[i-1] ,3),
		# 		round(RsTotal[i] ,3)
		# 	)

		# print(
		# 	round(eleList[i].etatInf.niveau ,3), 
		# 	eleList[i].couche.phi, 
		# 	eleList[i].couche.gamma, 
		# 	eleList[i].couche.c,
		# 	round(qstCumul[i+1] ,3),
		# 	round(RtaCumul[i+1] ,3),
		# 	round(RsTotal[i+1] ,3)
		# )
		
		# print("Geotech/portance/getRta: inf = ", self.inf, "RsTotalmin = ", self.Rst)

		# return RsTotalmin

	# * ======================================================
	# TODO: Cumul les frottements (kN/m)
	def getQst(self):
		self.qst = 0.0
		for couche in self.coucheList:
			# Réduction à plus de 25m
			# print("================================" + self.typeFondation + str(self.supEff - self.inf))
			if (self.typeFondation in ["FS", "FB", "FSR", "FBR", "PU", "barrette"]) & ((self.supEff - self.inf) > 25.0):
				print("Pieu dépasse 25m de frottement...")
				niveauReduction = self.inf + 25.0
				if niveauReduction > couche.sup:
					self.qst += max(min(self.supEff, couche.sup) - max(self.inf, couche.inf), 0.0)*couche.qs
				if niveauReduction < couche.sup:
					self.qst += max(min(self.supEff, couche.sup) - max(self.inf, niveauReduction), 0.0)*couche.qs*0.5
					self.qst += max(min(self.supEff, niveauReduction) - max(self.inf, couche.inf), 0.0)*couche.qs
			else:
				self.qst += max(min(self.supEff, couche.sup) - max(self.inf, couche.inf), 0.0)*couche.qs
			# print(self.qst,self.inf, couche.nom, couche.qs, couche.sup, couche.inf, min(self.supEff, couche.sup), max(self.inf, couche.inf))

	# * ======================================================
	# TODO: Pression limite nette en point (MPa) (§ F.4.2 (1))
	def getPle(self):
		
		# * ==============================================
		# TODO: Hauteur du pieu dans la formation porteuse
		for couche in self.coucheList:
			if self.inf >= couche.inf:
				# print self.inf, couche.sup, couche.inf
				break
		if self.norme == "EC":
			h = couche.sup - self.inf
			a = max(self.B/2, 0.5)
			# a = max(self.diametre/2, 0.5)
			b = min(a,h)
			self.ple = 0.0
			self.Eme = 0.0
			plmin = 100000000.0
			Emmin = 100000000.0
			homogene = True
			coucheListLocal = []
			for couche in self.coucheList:
				# * ==============================================
				# TODO: Si la couche est consideree
				if (min(self.inf+b, couche.sup) - max(self.inf-3.0*a, couche.inf)) > 0.0:
					plmin = min(plmin, couche.pl)
					Emmin = min(Emmin, couche.Em)
					coucheListLocal.append(couche)
					if len(coucheListLocal) > 1:
						if couche.typeSol != coucheListLocal[len(coucheListLocal)-2].typeSol:
							homogene = False
				self.ple += max(min(self.inf+b, couche.sup) - max(self.inf-3.0*a, couche.inf), 0.0)*couche.pl
				self.Eme += max(min(self.inf+b, couche.sup) - max(self.inf-3.0*a, couche.inf), 0.0)*couche.Em
			
			
			self.ple /= b + 3.0*a
			self.Eme /= b + 3.0*a
			if not homogene:
				self.ple = plmin
				self.Eme = Emmin
		elif self.norme == "DTU":
			self.ple = couche.pl
		
		self.Kq = 11.0*self.Eme/self.B
		self.Kqmax = max(self.Kq, self.Kqmax)
		if self.Kqmin == 0.0:
			self.Kqmin = self.Kq
		else:
			self.Kqmin = min(self.Kq, self.Kqmin)
		
	def getKp(self):
		self.Def = 0.0
			
		for couche in self.coucheList:
			self.Def += max(min(self.inf + 10*self.B, couche.sup, self.sup) - max(self.inf, couche.inf), 0.0)*couche.pl
			# print("Geotech/portance", couche.nom, couche.kpMax)
			if self.inf > couche.inf:
				break
		
		if self.ple == 0.0:
			self.Def = 0.0
		else:
			self.Def /= self.ple

		if self.norme == "EC":
			self.gammaRd1['COMP'] = gammaRd1Json['COMP'][couche.typeSol][self.categorie-1]
			self.gammaRd1['TRAC'] = gammaRd1Json['TRAC'][couche.typeSol][self.categorie-1]
			if self.Def > 5.0*self.B :
				self.kp = couche.kpMax
			else:
				self.kp = min(couche.kpMax, 1.0 + (couche.kpMax - 1.0)*(self.Def/self.B)/5.0)
			
			# print("Geotech/portance", self.Def, self.B, couche.kpMax, self.kp)
		
		elif self.norme == "DTU":
			# for couche in self.coucheList:
			# 	if self.inf > couche.inf:
			# 		break
			if self.typeFondation in ["FTC"]:
				from Core.importJson import importJson
				from Core.Table.table import rowInter
				kpDTU = importJson("C:/Users/mnnguyen/Documents/Gcpm/codes/Geotech/" + 'kpDTU.json')
				self.kp = rowInter(
					(self.sup-self.inf)/self.B*2, 
				kpDTU[self.typeFondation][couche.catDTU-1]['HeR'], 
				kpDTU[self.typeFondation][couche.catDTU-1]['kp'])
	
	def checkCraie(self):
		for couche in self.coucheList:
			if self.inf > couche.inf:
				return couche.craie

	def getPortance(self):
		
		self.getPle()
		self.getKp()

		val = importJson("C:/Users/mnnguyen/Documents/Gcpm/codes/Geotech/" + "etatList.json")

		if self.norme == "EC":
			# print(self.section, self.perimetre, self.qst, self.kp)
			
			self.Rb = self.section*self.ple*self.kp*1000.0 if self.pointe else 0.0	# kN
			# print self.Ce, self.perimetre, self.qst

			# self.Rs = self.Ce*self.perimetre*self.qst		# kN
			self.Rs = {'COMP': 0.0, 'TRAC': 0.0}
			for couche in self.coucheList:
				# print(couche.qs)
				# gammaRd1_COMP = gammaRd1Json['COMP'][couche.typeSol][self.categorie-1]
				# gammaRd1_TRAC = gammaRd1Json['TRAC'][couche.typeSol][self.categorie-1]
				couche.gammaRd1['COMP'] = gammaRd1Json['COMP'][couche.typeSol][self.categorie-1]
				couche.gammaRd1['TRAC'] = gammaRd1Json['TRAC'][couche.typeSol][self.categorie-1]
				# Réduction à plus de 25m

				niveauReduction = self.inf + 25.0
				if (self.typeFondation in ["FS", "FB", "FSR", "FBR", "PU", "barrette"]) & ((self.supEff - self.inf) > 25.0) & (niveauReduction > couche.inf):
					print("Pieu dépasse 25m de frottement...")
					# qst[i] = (eleList[i].etatSup.niveau - eleList[i].etatInf.niveau)*self.Ce*self.perimetre*eleList[i].couche.qs*0.5
					self.Rs['COMP'] += self.Ce*self.perimetre*max(min(self.supEff, couche.sup) - max(self.inf, couche.inf), 0.0)*couche.qs/couche.gammaRd1['COMP']*0.5
					self.Rs['TRAC'] += self.Ce*self.perimetre*max(min(self.supEff, couche.sup) - max(self.inf, couche.inf), 0.0)*couche.qs/couche.gammaRd1['TRAC']*0.5

				elif (self.typeFondation in ["FS", "FB", "FSR", "FBR", "PU", "barrette"]) & ((self.supEff - self.inf) > 25.0) & (niveauReduction < couche.sup):
					
				# if (self.typeFondation in ["FS", "FB", "FSR", "FBR", "PU", "barrette"]) & ((self.supEff - self.inf) > 25.0) & (niveauReduction < couche.sup):
					print("Pieu dépasse 25m de frottement...")
					
					# if niveauReduction > couche.sup:
					# 	self.qst += max(min(self.supEff, couche.sup) - max(self.inf, couche.inf), 0.0)*couche.qs
					# if niveauReduction < couche.sup:
						# self.qst += max(min(self.supEff, couche.sup) - max(self.inf, niveauReduction), 0.0)*couche.qs*0.5
						# self.qst += max(min(self.supEff, niveauReduction) - max(self.inf, couche.inf), 0.0)*couche.qs

					self.Rs['COMP'] += self.Ce*self.perimetre*max(min(self.supEff, couche.sup) - max(self.inf, niveauReduction), 0.0)*couche.qs/couche.gammaRd1['COMP']*0.5
					self.Rs['COMP'] += self.Ce*self.perimetre*max(min(self.supEff, niveauReduction) - max(self.inf, couche.inf), 0.0)*couche.qs/couche.gammaRd1['COMP']

					self.Rs['TRAC'] += self.Ce*self.perimetre*max(min(self.supEff, couche.sup) - max(self.inf, niveauReduction), 0.0)*couche.qs/couche.gammaRd1['TRAC']*0.5
					self.Rs['TRAC'] += self.Ce*self.perimetre*max(min(self.supEff, niveauReduction) - max(self.inf, couche.inf), 0.0)*couche.qs/couche.gammaRd1['TRAC']

				else:
					self.Rs['COMP'] += self.Ce*self.perimetre*max(min(self.supEff, couche.sup) - max(self.inf, couche.inf), 0.0)*couche.qs/couche.gammaRd1['COMP']
					self.Rs['TRAC'] += self.Ce*self.perimetre*max(min(self.supEff, couche.sup) - max(self.inf, couche.inf), 0.0)*couche.qs/couche.gammaRd1['TRAC']
				# print(self.qst,self.inf, couche.nom, couche.qs, couche.sup, couche.inf, min(self.supEff, couche.sup), max(self.inf, couche.inf))

			self.Rst = self.Rs['TRAC']

			if self.Rta['calcul']:
				# print("Vérif Rta")
				# if len(self.eleList) == 0:
				# from Pieu.Sollicitation.maillage import mailleCouche
				# mailleCouche(self)
				# self.getRta(self.eleList)
				self.getRta([], 0.5*self.perimetre/math.pi)
				# self.Rs = self.Ce*self.perimetre*self.qst
				# print(self.Rs, " vs ", self.Ce*self.perimetre*self.qst)
				# print("Vérif Rta", self.Rs['TRAC'], self.Rst, couche.gammaRd1['TRAC'], self.gammaRd2)
			# else:
				
			
			if self.typeFondation in ["M1", "M2", "MIGU"]:
				self.Rck = 0.7*self.Rs['COMP']
				self.Rtk = 0.7*self.Rs['TRAC']
			else:
				self.Rck = 0.7*self.Rs['COMP'] + 0.5*self.Rb/self.gammaRd1['COMP']
				self.Rtk = 0.7*self.Rs['TRAC']
			
			# print self.Rb, self.Rs, self.Rck, self.Rtk
			# 		  Compression					  |			Traction			|	GEO/STR1	  |	GEO/STR2	  |		UPL	
			# 		  	QP		CAR		FOND	ACC	  |	QP		CAR		FOND	ACC	| 	FOND	ACC	  | FOND	ACC	  | FOND	ACC
			# coef = [[1.3915,	1.1385,	1.3915,	1.265,	2.31,	1.694,	1.771,	1.617,	1.771,	1.617,	1.771,	1.617,	2.156,	1.771],
			# [		0.8214,		0.8214,	0.8214,	0.8214,	0.8235,	0.8235,	0.8235,	0.8235,	0.8235,	0.8235,	0.8235,	0.8235,	0.8235,	0.8235]]
			# etatCraie = 'pasCraie'
			# if self.checkCraie():
			# 	etatCraie = 'Craie'
			
			self.val['QP']['COMP'] = round(self.Rck/gammaCrt['QP']['COMP']/self.gammaRd2['CARA']['COMP']*10.0)/10.0					# (kN)
			self.val['CARA']['COMP'] = round(self.Rck/gammaCrt['CARA']['COMP']/self.gammaRd2['CARA']['COMP']*10.0)/10.0				# (kN)
			self.val['FOND']['COMP'] = round((self.Rb/self.gammaRd1['COMP'] + self.Rs['COMP'])/gammaCrt['FOND']['COMP']/self.gammaRd2['CARA']['COMP']*10.0)/10.0	# (kN)
			self.val['ACC']['COMP'] = round((self.Rb/self.gammaRd1['COMP'] + self.Rs['COMP'])/gammaCrt['ACC']['COMP']/self.gammaRd2['ACC']['COMP']*10.0)/10.0		# (kN)

			# self.val['QP']['TRAC'] = -self.Rtk/gammaCrt['QP']['TRAC']/self.gammaRd1['TRAC']/self.gammaRd2				# (kN)
			# self.val['CARA']['TRAC'] = -self.Rtk/gammaCrt['CARA']['TRAC']/self.gammaRd1['TRAC']/self.gammaRd2			# (kN)
			# self.val['QP']['TRAC'] = round(-0.7*self.Rst/gammaCrt['QP']['TRAC']/self.gammaRd2*10.0)/10.0			# (kN)

			self.val['QP']['TRAC'] = round(-self.Rs['TRAC']*0.15*10.0)/10.0			# (kN)
			self.val['CARA']['TRAC'] = round(-0.7*self.Rs['TRAC']/gammaCrt['CARA']['TRAC']/self.gammaRd2['CARA']['TRAC']*10.0)/10.0		# (kN)
			self.val['FOND']['TRAC'] = round(-self.Rs['TRAC']/gammaCrt['FOND']['TRAC']/self.gammaRd2['CARA']['TRAC']*10.0)/10.0			# (kN), QP=CARA=FOND
			self.val['FOND']['GEO/STR2'] = self.Rst + 1.35*self.section*(self.sup - self.inf)*24.0
			self.val['ACC']['TRAC'] = round(-self.Rs['TRAC']/gammaCrt['ACC']['TRAC']/self.gammaRd2['ACC']['TRAC']*10.0)/10.0			# (kN)

			# print("Geotech/portance/getPortance", self.val)

			# self.val['QP']['ARR'] = round(-self.Rst*0.15*10.0)/10.0			# (kN)
			# self.val['CARA']['TRAC'] = round(-0.7*self.Rst/gammaCrt['CARA']['TRAC']/self.gammaRd2['CARA']['TRAC']*10.0)/10.0		# (kN)
			# self.val['FOND']['TRAC'] = round(-self.Rst/gammaCrt['FOND']['TRAC']/self.gammaRd2['CARA']['TRAC']*10.0)/10.0			# (kN)
			# self.val['ACC']['TRAC'] = round(-self.Rst/gammaCrt['ACC']['TRAC']/self.gammaRd2['ACC']['TRAC']*10.0)/10.0			# (kN)
		
		elif self.norme == "DTU":
			self.getQst()
			self.Rb = self.section*self.ple*self.kp*1000.0 if self.pointe else 0.0	# kN

			coefDia = 1.0
			if self.typeFondation == "MIGU":
				coefDia = 1.2
			if self.typeFondation == "MIRS":
				coefDia = 1.5
			
			self.Rs = coefDia*self.perimetre*self.qst		# kN

			self.val['QP']['COMP'] = 0.33*self.Rb + 0.5*self.Rs		# (kN)
			self.val['CARA']['COMP'] = 0.33*self.Rb + 0.5*self.Rs	# (kN)
			self.val['FOND']['COMP'] = 0.5*self.Rb + 0.75*self.Rs	# (kN)
			self.val['ACC']['COMP'] = 0.5*self.Rb + 0.75*self.Rs	# (kN)

			self.val['QP']['TRAC'] = -0.5*self.Rst		# (kN)
			self.val['CARA']['TRAC'] = -0.5*self.Rst	# (kN)
			self.val['FOND']['TRAC'] = -0.75*self.Rst	# (kN)
			self.val['ACC']['TRAC'] = -0.75*self.Rst	# (kN)
		
		# self.val['FREQ']['COMP'] = self.val['CARA']['COMP']
		# self.val['FREQ']['TRAC'] = self.val['CARA']['TRAC']
		# for etat in val.keys():
		# 	for approche in val[etat]:
		# 		self.val[etat][approche] = val[etat][approche]
		# return self.val
	
	def getTauxTravail(self, chargeList):
		self.getPortance()
		for charge in chargeList:
			if (abs(charge.N) > 0.0) & (self.val[charge.etat][charge.approche] != 0.0):
				# print(self.effective, self.val[charge.etat][charge.approche])
				# print charge.etat, charge.approche, self.tauxTravail, charge.N, self.val[charge.etat][charge.approche]
				self.tauxTravail = max(self.tauxTravail, charge.N/(self.effective*self.val[charge.etat][charge.approche]))
				if charge.approche == 'TRAC':
					self.tauxTraction = max(self.tauxTraction, charge.N/(self.effective*self.val[charge.etat][charge.approche]))

					# if self.Rta['calcul']:
					# 	self.tauxTraction = max(self.tauxTraction, charge.N/(self.effective*self.val[charge.etat]['ARR']))
		
		return self.tauxTravail
