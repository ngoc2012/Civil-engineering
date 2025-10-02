# -*- coding: utf8 -*-

# * =====================================
# TODO: Etat de sollicitations et déplacements d'une section
class etat():
	def __init__(self, values = None):
		self.niveau = 0.0

		# * =====================================
		# TODO: Etat de pression
		self.pression = 0.0
		self.butee = 0.0

		# * =====================================
		# TODO: Etat compression
		self.u = 0.0	# Déplacement vertical (m)
		self.N = 0.0	# Effort normal (kN)

		# * =====================================
		# TODO: Etat flexion
		self.z = 0.0	# Déplacement (m)
		self.w = 0.0	# Rotation
		self.M = 0.0	# Moment (kNm)
		self.V = 0.0	# Effort tranchant (kN)

		self.sbNonArmeMin = 0.0
		
		from Core.getVal import getVal
		getVal(self, values)
	
	def getEtatFlexion(self):
		import numpy as np
		return np.array([[self.z], [self.w], [self.M], [self.V]])