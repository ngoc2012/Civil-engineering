# -*- coding: utf-8 -*-

from Geotech.portance import portance

class pieu(portance):
	def __init__(self, values = None):
		super(pieu, self).__init__(values)  
		self.id = 0
		self.nom = ""
		self.refoulement = False	# True: pieux battus et foncés §14.2.2 (1) NOTE 3
		self.solli = []
		self.chargeList = []
		self.arma = False
		self.nBars = 0
		self.HA = 0
		
		self.horz = {
			"calcul": True, 
			"redSurf": True, 
			"Ls": 0.0				# Frottement tranversaux (NF P 94-262 §I.1.2)
		}

		self.vmin = 0.0
		self.VRdc_min = 0.0

		self.coef = dict()

		from Core.getVal import getVal
		getVal(self, values)

	def getFckEff(self):
		

		# Il faut recalculer le fck_eff pour chaque élément (longueur différence)
		# et fcd_eff pour chaque niveau (s'il n'est pas armé)
		from Core.importJson import importJson
		k1Cmax = importJson("C:/Users/mnnguyen/Documents/Gcpm/codes/Geotech/" + 'k1Cmax.json')
		typePieu = importJson("C:/Users/mnnguyen/Documents/Gcpm/codes/Pieu/" + 'typePieu.json')
		Cmax = k1Cmax[typePieu[self.typeFondation]['classe']-1]['Cmax']
		k1 = k1Cmax[typePieu[self.typeFondation]['classe']-1]['k1']
		
		# print("self.fck = %.2f, Cmax = %.2f, k1 = %.2f" % (self.fck, Cmax, k1))
		
		k2 = self.getK2()
		self.fck_eff = min(self.fck, Cmax)/k1/k2

		# Le coefficient k1 présenté dans le tableau 6.4.1.1 peut être diminué de 0,1, uniquement pour les pieux forés et les
		# barrettes (classe 1), lorsque la nature des terrains traversés garantit la stabilité des parois du forage ou quand le pieu
		# est tubé et bétonné à sec.
		"""
		Classe des pieux:
		1: Pieux forés et barettes,
		2: Pieux tarrière creuse avec enregistrement des paramètres,
		3: Pieux vissés moulés,
		4: pieux battus moulés,
		La valeur du coefficient k2 est égale à 1,0 hormis dans les cas décrits ci-dessous :
			k2 =1,05 pour les pieux forés et les barrettes dont le rapport de la plus petite dimension B à la longueur est
			inférieur à 1/20 ;
			k2 =1,3−B/2 pour les pieux forés et les barrettes dont la plus petite dimension B est inférieure à 0,6 m ;
			k2 =1,35−B/2 pour les pieux forés et les barrettes réunissant les deux conditions ci-dessus.		
		Les valeurs du paramètre Cmax et du coefficient k3 sont en général respectivement égaux à 35 MPa et 1,0. 
		La valeur du coefficient k3 peut être prise égale à 1,2 dans le cas d'un contrôle renforcé de la qualité et de la
		continuité du fût (Tableau 6.4.1.2 ).
		"""
		# avec αcc un coefficient dont la valeur est égale à 1,0 sur la hauteur où le pieu est armé 
		# et 0,8 sur la hauteur où le pieu n'est pas armé.
		acc = 1.0
		if not self.arma:
			acc = 0.8
		k3 = 1.0
		if self.controleRenforce:
			k3 = 1.2
		
		self.contBetonCARAmaxLimite = min(0.6*k3*self.fck_eff, 0.6*self.fck)
		self.contBetonCARAmoyLimite = 0.3*k3*self.fck_eff

		yc = importJson("C:/Users/mnnguyen/Documents/Gcpm/codes/" + 'BA/Materiaux/yc.json')
		# print(k3, self.fck_eff, self.fck, Cmax)
		# print(yc)
		# print(k3, )
		fcd_eff = acc*min(k3*self.fck_eff, self.fck, Cmax)
		# print(k3, self.fck_eff, self.fck, Cmax, fcd_eff)
		self.fcd_eff = { 
			"QP": fcd_eff/yc['QP'], 
			"FREQ": fcd_eff/yc['QP'], 
			"CARA": fcd_eff/yc['CARA'], 
			"FOND": fcd_eff/yc['FOND'], 
			"ACC": fcd_eff/yc['ACC']
		}

		
		
		# print(self.fcd_eff)
		self.coef['fckEff'] = dict()
		self.coef['fckEff']['k1'] = k1
		self.coef['fckEff']['k2'] = k2
		self.coef['fckEff']['k3'] = k3

		self.vmin = 0.23*pow(fcd_eff, 0.5)
		self.VRdc_min = 0.0
	
	def getAncrage(self):
		import math
		# * ==========================================
		# TODO: Vérifier s'il y a une couche non portante => couche suivante à ancrer mini
		# print("getAncrage")
		for couche in self.coucheList:
			if couche.ancrage:
				if self.inf > couche.inf:
					self.inf = min(couche.sup - 3*max(self.B, 0.5), self.inf)
					self.inf = math.floor(self.inf*10)/10

		# * ==========================================
		# TODO: Niveau d'ancrage minimal
		self.inf = min(self.nivAncrageMini, self.inf)
		# Si la fiche trop proche de l'inf de la couche
		# if nivInf < (couche.inf + max(self.diametre/2, 0.5)): 	
	
	def getContBetonMoy(self, ddc, etat):
		fbMoy = 0.0
		for chag in ddc:
			if (chag.etat in etat['etat']) & (chag.approche in etat['approche']):
				fbMoy = max(fbMoy, chag.N/1000.0/self.section)	# MPa
				# print(fbMoy)
		return fbMoy

	def getContBetonMax(self, ddc, etat):
		fbMax = 0.0
		for chag in ddc:
			if (chag.etat in etat['etat']) & (chag.approche in etat['approche']):
				fbMax0 = chag.N/self.section/1000.0	# MPa
			# if (self.__class__.__name__ == "pieuCirc"):
				fbMax0 += pow(chag.Mx*chag.Mx + chag.My*chag.My, 0.5)/1000.0/self.inertie*self.diametre/2.0
				fbMax = max(fbMax, fbMax0)
				# print(fbMax)
		return fbMax
	
	def getContBetonMin(self, ddc, etat):
		fbMin = 0.0
		for chag in ddc:
			if (chag.etat in etat['etat']) & (chag.approche in etat['approche']):
				fbMin0 = chag.N/1000.0/self.section	# MPa
				fbMin0 -= pow(chag.Mx*chag.Mx + chag.My*chag.My, 0.5)/1000.0/self.inertie*self.diametre/2.0
				fbMin = min(fbMin, fbMin0)
				# print(fbMin)
		return fbMin

	def getK2(self):
		# print('getK2', self.B, self.plateforme, self.inf)
		if self.typeFondation == "3TER":
			return 1.0
		k2 = 1.0	#	voir 6.4.1.6 de NF P 94-262
		if (20*self.B < (self.plateforme-self.inf)) & (self.B < 0.6):
			k2 = 1.35 - self.B/2.0
		elif (20*self.B < (self.plateforme-self.inf)):
			k2 = 1.05
		elif self.B < 0.6:
			k2 = 1.3 - self.B/2.0
		return k2

def getK2(B, L):
	# print('getK2', B, self.plateforme, self.inf)
	k2 = 1.0	#	voir 6.4.1.6 de NF P 94-262
	if (20*B < L) & (B < 0.6):
		k2 = 1.35 - B/2.0
	elif (20*B < L):
		k2 = 1.05
	elif B < 0.6:
		k2 = 1.3 - B/2.0
	return k2

# def getFckEff(classe, B, L, fck, arma = True, controleRenforce = False):
		
# 	# Il faut recalculer le fck_eff pour chaque élément (longueur différence)
# 	# et fcd_eff pour chaque niveau (s'il n'est pas armé)
# 	from Core.importJson import importJson
# 	k1Cmax = importJson("C:/Users/mnnguyen/Documents/Gcpm/codes/Geotech/" + 'k1Cmax.json')
# 	typePieu = importJson("C:/Users/mnnguyen/Documents/Gcpm/codes/Pieu/" + 'typePieu.json')
# 	Cmax = k1Cmax[classe-1]['Cmax']
# 	k1 = k1Cmax[classe-1]['k1']
	
# 	# print("self.fck = %.2f, Cmax = %.2f, k1 = %.2f" % (self.fck, Cmax, k1))
	
# 	k2 = getK2(B, L)
# 	fck_eff = min(fck, Cmax)/k1/k2

# 	# Le coefficient k1 présenté dans le tableau 6.4.1.1 peut être diminué de 0,1, uniquement pour les pieux forés et les
# 	# barrettes (classe 1), lorsque la nature des terrains traversés garantit la stabilité des parois du forage ou quand le pieu
# 	# est tubé et bétonné à sec.

# 	"""
# 	Classe des pieux:
# 	1: Pieux forés et barettes,
# 	2: Pieux tarrière creuse avec enregistrement des paramètres,
# 	3: Pieux vissés moulés,
# 	4: pieux battus moulés,
# 	La valeur du coefficient k2 est égale à 1,0 hormis dans les cas décrits ci-dessous :
# 		k2 =1,05 pour les pieux forés et les barrettes dont le rapport de la plus petite dimension B à la longueur est
# 		inférieur à 1/20 ;
# 		k2 =1,3−B/2 pour les pieux forés et les barrettes dont la plus petite dimension B est inférieure à 0,6 m ;
# 		k2 =1,35−B/2 pour les pieux forés et les barrettes réunissant les deux conditions ci-dessus.		
# 	Les valeurs du paramètre Cmax et du coefficient k3 sont en général respectivement égaux à 35 MPa et 1,0. 
# 	La valeur du coefficient k3 peut être prise égale à 1,2 dans le cas d'un contrôle renforcé de la qualité et de la
# 	continuité du fût (Tableau 6.4.1.2 ).
# 	"""
# 	# avec αcc un coefficient dont la valeur est égale à 1,0 sur la hauteur où le pieu est armé 
# 	# et 0,8 sur la hauteur où le pieu n'est pas armé.
# 	acc = 1.0
# 	if not arma:
# 		acc = 0.8
# 	k3 = 1.0
# 	if controleRenforce:
# 		k3 = 1.2
	
# 	contBetonCARAmaxLimite = min(0.6*k3*fck_eff, 0.6*fck)
# 	contBetonCARAmoyLimite = 0.3*k3*fck_eff

# 	yc = importJson("C:/Users/mnnguyen/Documents/Gcpm/codes/" + 'BA/Materiaux/yc.json')
# 	# print(k3, self.fck_eff, self.fck, Cmax)
# 	# print(yc)
# 	fcd_eff = acc*min(k3*fck_eff, fck, Cmax)
# 	fcd_eff = { 
# 		"QP": fcd_eff/yc['QP'], 
# 		"FREQ": fcd_eff/yc['QP'], 
# 		"CARA": fcd_eff/yc['CARA'], 
# 		"FOND": fcd_eff/yc['FOND'], 
# 		"ACC": fcd_eff/yc['ACC']
# 	}
# 	return fck_eff, fcd_eff, contBetonCARAmaxLimite, contBetonCARAmoyLimite