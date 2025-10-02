# -*- coding: utf-8 -*-

from Core.getVal import getVal
from Geometre.point import point

def getEtat(etat):
	if etat == "ACC":
		return "ELU Accidentel"
	if etat == "FOND":
		return "ELU Fondamental"
	if etat == "CARA":
		return "ELS Caractéristique"
	if etat == "QP":
		return "ELS Quasi-permanent"

class charge(object):
	def __init__(self, values=None):
		self.limite = {
			'Unite' : {
				'Mx' : "kNm",    
				'My' : "kNm",
				'Mz' : "kNm",
				'Fx' : "kN", 
				'Fy' : "kN",    
				'N' : "kN",       
			},
			'Legend' : {
				'N': "Effort normal (+: compression, -: traction)", 
			},
		}
		self.etat = ""		# Etats limites: "QP", "CARA", "FOND", "ACC"
		self.approche = ""	# "COMP", "TRACTION"
		self.Mx = 0.0		# "kNm"
		self.My = 0.0		# "kNm"
		self.Mz = 0.0		# "kNm"
		self.Fx = 0.0		# "kN"
		self.Fy = 0.0		# "kN"
		self.N = 0.0		# "kN"
		self.output = None
		self.pos = point()
		
		getVal(self, values)
		