# -*- coding: utf8 -*-

from Pieu.Sollicitation.etat import etat

class element():
	def __init__(self, values = None):
		from Core.getVal import getVal

		self.Fext = etat()
		self.etatSup = etat()
		self.etatInf = etat()

		self.L = 0.0    # (m)
		self.pieu = None
		self.couche = None
		
		self.MT0 = None
		self.MT1 = None
		self.invMT2 = None

		self.Pext = None
		# self.sup = 0.0  # (kN)
		# self.inf = 0.0  # (kN)

		# * ================================================
		# TODO: Réaction frontale
		self.kh = 0.0
		self.khCoef = 0.0

		getVal(self, values)	

	# * ================================================
	# TODO:  Vecteur de pression extérieure
	def getPext(self, etat):
		import numpy as np
		qSup = self.etatSup.pression
		qInf = self.etatInf.pression
		# Pieux en béton
		if self.pieu.typeFondation in ["M1", "M2", "MIGU"]:
			EI = 200.0*1000000.0*self.pieu.inertie     # (kN*m²)
		else:
			EI = self.pieu.sectionP.materiaux.beton.Eb[etat]*1000000.0*self.pieu.inertie     # (kN*m²)

		self.Pext = np.array([	[pow(self.L,4) / (120.0*EI) * (qInf + 4*qSup)],
		            	        [pow(self.L,3) / (24.0*EI)*(qInf + 3*qSup)],
		            	        [self.L*self.L/6*(qInf + 2*qSup)],
		            	        [self.L/2*(qInf + qSup)]
							])

	def getMT0(self, etat):
		import numpy as np
		# EI = self.pieu.sectionP.materiaux.beton.Eb[etat]*1000000.0*self.pieu.inertie     # (kN*m²)

		if self.pieu.typeFondation in ["M1", "M2", "MIGU"]:
			EI = 200.0*1000000.0*self.pieu.inertie     # (kN*m²)
		else:
			EI = self.pieu.sectionP.materiaux.beton.Eb[etat]*1000000.0*self.pieu.inertie     # (kN*m²)

		self.MT0 = np.array([[	1.0,	self.L,	pow(self.L,2)/(2.0*EI),	pow(self.L,3)/(6.0*EI)	],
		                	[	0.0,	1.0,	self.L/(EI),		    pow(self.L,2)/(2.0*EI)	],
		                	[	0.0,	0.0,	1.0,			        self.L			        ],
		                	[	0.0,	1.0,	0.0,			        1.0						]])
	
	# * ===============================================================
	# TODO: MTT1, Matrix de transfert des sollicitations internes inférieures
	def getMT1(self, etat):
		import numpy as np
		# EI = self.pieu.sectionP.materiaux.beton.Eb[etat]*1000000.0*self.pieu.inertie     # (kN*m²)

		if self.pieu.typeFondation in ["M1", "M2", "MIGU"]:
			EI = 200.0*1000000.0*self.pieu.inertie     # (kN*m²)
		else:
			EI = self.pieu.sectionP.materiaux.beton.Eb[etat]*1000000.0*self.pieu.inertie     # (kN*m²)

		self.MT1 = np.array([[	1.0-self.kh*pow(self.L,4)/(30.0*EI),	self.L,	    pow(self.L,2)/(2.0*EI),	pow(self.L,3)/(6.0*EI)	],
		            	    [	-self.kh*pow(self.L,3)/(8.0*EI),	    1.0,		self.L/EI,				pow(self.L,2)/(2.0*EI)	],
		            	    [	-self.kh*pow(self.L,2)/3.0,				0.0,		1.0,					self.L			        ],
		            	    [	-self.kh*self.L/2.0,				    0.0,		0.0,					1.0			            ]])
	
	# * ===============================================================
	# TODO:  MT2, Matrix de transfert des butées (générée par kh)
	# ? invMT2 est l'inverse de MT2 pour résoudre l'équation
	def getInvMT2(self, etat):
		import numpy as np
		# EI = self.pieu.sectionP.materiaux.beton.Eb[etat]*1000000.0*self.pieu.inertie     # (kN*m²)

		if self.pieu.typeFondation in ["M1", "M2", "MIGU"]:
			EI = 200.0*1000000.0*self.pieu.inertie     # (kN*m²)
		else:
			EI = self.pieu.sectionP.materiaux.beton.Eb[etat]*1000000.0*self.pieu.inertie     # (kN*m²)

		x = 1 + self.kh*pow(self.L,4)/(120.0*EI)
		self.invMT2 =  np.array([[	1.0/x,								0.0,	0.0,	0.0	],
		                		[	-self.kh*pow(self.L,3)/(24.0*EI)/x,	1.0,	0.0,	0.0	],
		                		[	-self.kh*pow(self.L,2)/6.0/x,		0.0,	1.0,	0.0	],
		                		[	-self.kh*self.L/2.0/x,				0.0,	0.0,	1.0	]])
	
	# * ================================================
	# TODO: Raideur dépendant du déplacement self.x
	def getKh(self, etat):
		z = self.etatSup.z/2.0 + self.etatInf.z/2.0
		if z == 0.0:
			self.kh = self.couche.kf[etat][0]	
		else:
			delta = self.couche.delta[etat]
			if z > delta[len(delta)-1]:
				self.kh = self.couche.palier[etat][len(delta)-1] / z  # kN/m2
	
			for i in range(len(delta)):
				j = len(delta) - i - 1
				if z < delta[j]:
					self.kh = self.couche.kf[etat][j]
		
		# * ================================================
		# TODO: Réduction près de la surface
		self.kh *= self.khCoef
		
		self.getInvMT2(etat)
		self.getMT1(etat)
		self.getMT0(etat)

# function k = raideur_reelle(dia, z, ks1, pmax1, ks2, pmax2)
# 	// 2 paliers
# 	k = ks1
# 	if z>0 then
# 		if z>(pmax1*dia/ks1+(pmax2-pmax1)*dia/ks2) then
# 			k = pmax2*dia/z
# 		else z>pmax1*dia/ks1
# 			k = ks2
# 		end
# 	end
# endfunction
# def vec_Pext(L,E,I,q0,q1):
#     v = []
#     v[0] = L^4 / 120 / E / I * (q1+4*q0)
#     v[1] = L^3 / 24 / E / I*(q1+3*q0)
#     v[2] = L*L/6*(q1+2*q0)
#     v[3] = L/2*(q1+q0)
#     return v

# def mat_MT0(L,E,I):
#     import numpy as np
#     m = np.zeros(4)
#     m[0][0] = 1.0
#     m[0][1] = L
#     m[0][2] = L * L / 2.0 / E / I
#     m[0][3] = L * L * L / 6.0 / E / I
#     m[1][1] = 1.0
#     m[1][2] = L / E / I
#     m[1][3] = L * L / 2.0 / E / I
#     m[2][2] = 1.0
#     m[2][3] = L
#     m[3][3] = 1.0
#     return m

# def mat_MT1(L,E,I,kh):
#     import numpy as np
#     m = np.zeros(4)
#     m[0][0] = 1 - kh * L * L * L * L / 30.0 / E / I
#     m[0][1] = L
#     m[0][2] = L * L / 2.0 / E / I
#     m[0][3] = L * L * L / 6.0 / E / I
#     m[1][0] = - kh * L * L * L / 8.0 / E / I
#     m[1][1] = 1.0
#     m[1][2] = L / E / I
#     m[1][3] = L * L / 2.0 / E / I
#     m[2][0] = - kh * L * L / 3.0
#     m[2][2] = 1.0
#     m[2][3] = L
#     m[3][0] = - kh * L / 2.0
#     m[3][3] = 1.0
#     return m

# def invmat_MT2(L,E,I,kh):
#     import numpy as np
#     m = np.zeros(4)
#     x = 1.0 + kh * L * L * L * L / 120.0 / E / I
#     m[0][0] = 1.0 / x
#     m[1][0] = - kh * L * L * L / 24.0 / E / I / x
#     m[1][1] = 1.0
#     m[2][0] = - kh * L * L / 6.0 / x
#     m[2][2] = 1.0
#     m[3][0] = - kh * L / 2.0 / x
#     m[3][3] = 1.0
#     return m



