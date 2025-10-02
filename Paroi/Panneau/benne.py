# -*- coding: utf-8 -*-

# ===========================================================================
# MACHINE

# Longueur d'un panneau courant : 
# LMmin->LMmax ou LP ou 2*LP + LMmin->2*LP + LMmax
# Benne 2.5 : 0,5->2 ou 2,5 ou 5,5 -> 7
# Benne 2.8 : 0,5->2 ou 2,8 ou 6,1 -> 7.6
# Panneaux aux angles	
# Longueur d'un panneau d'angle:
# 0 ou LP ou (LP+LMmin a LP+LMmax)
# Benne 2.5 : 0 ou 2.5 ou (3.0 -> 4.5)
# Benne 2.8 : 0 ou 2.8 ou (3.3 -> 4.8)
# Benne 3.15 : 0 ou 3.15 ou (3.65 -> 5.15)

# Benne hydraulique :	LP = 2,5m
# Benne cable : 		LP = 2,8m
# Benne KS : 			LP = 3,15m
# Merlon:				LM = 0,5m -> 2m
class benne():
	def __init__(self, values = None):
		from Core.getVal import getVal

		self.Id = 0
		self.LP = 2.5
		self.day = 0
		# Longueur merlon
		self.LMmin = 0.5
		self.LMmoy = 1.5
		self.LMmax = 2.0
		self.limite = {'Max' : {   
            'LMmax' : self.LP,  
        },
        'Min' : {
            'LP': 0.0,
            'LMmin': 0.0,
            'LMmoy': 0.0,
			'LMmax': 0.0,          
        },
        'MinWarning' : {
            'LMmin' : 0.5,  
        },
        'Unite' : {
            'LP': "m",
			'LMmin': "m",
			'LMmoy': "m",
			'LMmax': "m",      
        },
        'Legend' : {
            'LP': "Longueur de la Benne (m)",
			'LMmin': "Longueur minimale du merlon (m)",
			'LMmoy': "Longueur moyenne (optimale) du merlon (m)",
			'LMmax': "Longueur maximale du merlon (m)",
        }}
		getVal(self, values)