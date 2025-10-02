# -*- coding: utf-8 -*-

# * =============================================================================================
# TODO: Bout (gauche, droite) des butons
# * =============================================================================================


class bout():
	def __init__(self, values=None):
		from Paroi.Buton.platine import platine
		self.angle = 0.0
		self.platine = platine({'epaisseur' : 0.01})
		self.pan = None				# Panneau d'appui
		self.N = 0.0				# Effort normal
		self.chargeRido = dict()	# Réactions RIDO à tous les états (t/m)
		self.Prido = 0.0			# Réaction maximale RIDO (t/m)
		self.Krido = 0.0			# Raideur RIDO (t/m²)
		self.influence = 0.0		# Largeur d'influence (m)
		self.lit = 0				# Lit d'appui dans RIDO
		self.perso = None
		
		self.limite = {
			'Min' : {
				'Krido': 0.0,   
			},
			'Unite' : {
				'Prido': "t/m",
				'Krido': "t/m2",
			},
			'Legend' : {
				'Prido': "Réaction maximale RIDO (t/m)",
				'Krido': "Raideur RIDO (t/m²)",
				'influence': "Largeur d'influence (m)",
			},
			}

		from Core.getVal import getVal
		getVal(self, values)

	# @param lit Numéro de lit de buton
	# def getPans(self, panneauList, startEnd, lit):
	# 	self.pan = panneauList[startEnd['pan']-1]
	# 	if len(self.pan.nButons) <= n:
	# 		self.pan.nButons.append([1])
	# 	else:
	# 		self.pan.nButons[lit] += 1

	# @param appuiId Id de l'appui id
	def getKP(self, coupeList, appuiId, chargeParam):
		for coupeName in self.pan.coupe:
			coupe = coupeList[coupeName]
			unite = coupe.param.unite
			coef = 1.0
			if unite == "kN":
				coef = 0.1
			for appui in coupe.param.appuis:
				if appui.id == appuiId:
					# * Raideur RIDO des appuis (t/m²)
					self.Krido = appui.raideur*coef
					# * Réactions RIDO à tous les états (t/m)
					for etat in coupe.etatsLimite:
						for charge in appui.charge:
							# ? Il y a des cas que l'effort est nul mais affiché dans le tableau:
							if abs(charge['val']) > 0.001:
								if charge['phase'] in etat['phases']:
									c = charge['val']*etat['coef']*coef
									if etat['name'] in self.chargeRido.keys():
										self.chargeRido[etat['name']]['max'] = max(self.chargeRido[etat['name']]['max'], c)
										self.chargeRido[etat['name']]['min'] = min(self.chargeRido[etat['name']]['min'], c)
									else:
										self.chargeRido[etat['name']] = dict()
										self.chargeRido[etat['name']]['max'] = c
										self.chargeRido[etat['name']]['min'] = c
					
					# * Réaction maximale RIDO (t/m)
					if chargeParam['etat'] in self.chargeRido.keys():
							self.Prido = abs(self.chargeRido[chargeParam['etat']][chargeParam['sens']])
