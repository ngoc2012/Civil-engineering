# -*- coding: utf-8 -*-

def optiNpieux(pieu, ddc, pas = 0.1):
	nPieux = 0
	nrow = len(pieu.foreuse)
	ncol = len(pieu.foreuse[0])
	pieu.longueurMaxi = 0
	while (pieu.longueurMaxi < (pieu.plateforme-pieu.inf)):
		# Pas 1 : Changement de nombre de pieux
		nPieux += 1
		# Pas 2 : Changement de diametre
		for col in range(1,ncol):
			if (not pieu.verifBeton()) | (pieu.longueurMaxi < (pieu.plateforme-pieu.inf)):
				#pprint(vars(pieu))
				pieu.diametre = pieu.foreuse[0][col]
				# Repartir les ddc
				pieu.ddcUpdate()
				pieu.optimiLongueur(pas)
				# Reitilize values
				# pieu.tauxTravail = 10
				# # pieu.inf = pieu.nivAncrageMini
				# pieu.getAncrage()
				# Pas 3 : Changement de profondeur
				# Longueur maximale:
				for row in range(1,nrow):
					if pieu.foreuse[row][col]:
						pieu.longueurMaxi = pieu.foreuse[row][0]
				# while (pieu.tauxTravail > 0.99) & (pieu.longueurMaxi >= (pieu.plateforme-pieu.inf)):
				# 	pieu.inf -= pas
				# 	pieu.getAncrage()
				# 	pieu.getPortance()
				# 	pieu.getTauxTravail()
					pieu.getContrainteBeton()
					#pprint(vars(pieu))
	pieu.getCoucheAncrage()
	return nPieux

def ddcUpdate(self):
	coef = 1.0
	if self.nPieux > 1:
		coef = 1/self.nPieux
		if self.nPieux==3:
			coef += self.excentrement/(3*self.B*pow(3, 0.5)/2)
		else:
			coef += self.excentrement/(3*self.B)
	for i in range(0,len(self.ddcAppui)):
		self.ddc[i].N = coef*self.ddcAppui[i].N