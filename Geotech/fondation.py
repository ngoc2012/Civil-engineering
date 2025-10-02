# -*- coding: utf-8 -*-

from Geometre.point import point

class fondation(point):
	def __init__(self, values = None):
		super(fondation, self).__init__(values)

		from Core.getVal import getVal

		self.typeFondation = ""	# NF P 94-262 §A.1 (1)
		self.categorie = 1
		self.classe = 1
		self.norme = "EC"
		self.semelle = ""

		# self.sols = None	
		self.sondages = None
		self.rapport = None
		self.controleRenforce = False
		self.id = 0
		
		self.B = 0.0
		self.section = 0.0		# (m²)
		self.perimetre = 0.0	# (m)
		self.inertie = 0.0		# (m4)
		self.Lf = 0.0			# Longueur forage
		self.Lcage = 0.0		# Longueur cage d'armatures
		self.niveauCageSup = 0.0 # Niveau cage supériere (renforcée)

		# * ==============================================
		# TODO: Niveaux
		self.plateforme = 0.0	# Niveau du plateforme
		self.sup = 0.0			# Niveau supérieur de fondation (inférieur de la semelle)
		self.supEff = 0.0		# Niveau efficace (terrain efficace)
		self.inf = 10000.0		# Niveau inférieur de fondation (fond du forage)
		self.hauteurNeutre = 0.0	# Hauteur de terre à neutraliser
		self.nappe = 0.0

		# Ancrage
		self.nivAncrageMini = 0.0	# Niveau d'ancrage minimal (fiche hydraulique...)
		self.longAncrage = 0	# Longueur d'ancrage
		self.coucheAncrage = ""	# Couche d'ancrage
		self.mailleNiveau = 0.2
		self.eleList = []
		self.increment = 0.1

		self.ouvrage = ""
		self.idDxf = 0
		self.rotation = 0.0
		self.distanceX = 0.0
		self.distanceY = 0.0
		self.translateX = 0.0
		self.translateY = 0.0
		self.angleNpieux = 0.0

		# * ==============================================
		# TODO: Défauts
		self.defautImpl = 0.1	# 10cm
		self.defautIncl = 0.02	# 2%
		self.excentrement = self.defautImpl + max((self.plateforme-self.sup),0)*self.defautIncl

		# * ==============================================
		# TODO: Matériaux
		# * Béton
		self.arme = False
		self.k2 = 1.0			# 
		self.fck = 30			# (MPa)
		self.fck_eff = 20		# (MPa)
		self.k3 = 1.0			#	1.00: Normal	1.20: Controle renforcee		

		self.contBetonCARAmaxLimite = 0	# Contrainte limite maximale du béton à CARA (vérifier la section BA en ELS) (0.6*fck')
		self.contBetonCARAmoy = 0		# Contrainte moyenne du béton (N/Abéton)
		self.contBetonCARAmoyLimite = 0	# Contrainte moyenne limite du béton (0.3*fck')		
		# self.armatures = None  

		self.ratio = 0.0
		self.poidsArma = 0.0
		
		self.nPieuX = 1
		self.nPieuY = 1
		self.nPieux = 1
		self.nAppuis = 1
		self.nElements = 1
		self.portance = None
		self.effective = 1.0	# Pourcentage d'efficacité (effet de groupe)
		self.pointe = True

		self.tauxTravail = 0.0
		self.tauxTraction = 0.0       		
		self.tauxMax = 1.0 

		self.errExit = False
		self.dispList = []

		self.limite = {'Max' : {   
		    'fck': 1000,      
		},
		'Min' : {
		    'fck': 0.01,
			'B': 0.0,
			'section': 0.0,
			'perimetre': 0.0,
			'defautImpl': 0.0,
		    'defautIncl': 0.0, 
			'nPieux': 1,
			'tauxTravail': 0.0,
			'contBetonCARAmaxLimite': 0.0,
			'contBetonCARAmoy': 0.0,
			'contBetonCARAmoyLimite': 0.0,
		},
		'MaxWarning' : { 
		    'fck': 90.0,      
		},
		'MinWarning' : {
		    'fck': 12.0,  
		},
		'Unite' : {
		    'fck': "MPa",
			'B': "m",
			'section': "m2",
			'perimetre': "m",
			'defautImpl': "m",
		    'defautIncl': r"%", 
		},
		'Legend' : {
		    'fck': "contrainte limite caractéristique du béton (MPa)",
		    'B': "Largeur du pieu (diamètre) (m)",
			'section': "Section du pieu (m2)",
			'perimetre': "Largeur du pieu (m)",
			'defautImpl': "Défaut d'implantation du pieu (m)",
		    'defautIncl': "Défaut d'inclinaison du pieu (%)",
			'inf': "Arase inférieure de la fondation",
		},
		'Ref' : {
		    'fck': "NF EN 1992-1-1 - Tableau 3.1",
			'k1': "...",
			'k2': "NF P 94-262 §6.4.1.6",
			'Cmax': "...",
		}}		
		
		getVal(self, values)
		# self.donnes = values

		from Core.importJson import importJson
		typePieu = importJson("C:/Users/mnnguyen/Documents/Gcpm/codes/Pieu/" + 'typePieu.json')
		if self.typeFondation not in typePieu.keys():
			print("Type de fondation ", self.typeFondation , " n'existe pas")
			raise SystemExit(0)
		self.categorie = typePieu[self.typeFondation]['categorie']
		self.classe = typePieu[self.typeFondation]['classe']

		# Methods
		# ================================================
		if self.typeFondation == "FTC":
			# self.foreuse = tarriereCreuse
			self.k1 = 1.35		#	1.35: TC		1.30: FB
			self.Cmax = 30.0		#	30: TC			35: FB
		elif self.typeFondation == "FB":
			# ===============================================================================
			# Forage boue
			# self.foreuse = forageBoue
			self.k1 = 1.30		#	1.35: TC		1.30: FB
			self.Cmax = 35.0		#	30: TC			35: FB      
		else:
			# ===============================================================================
			# Forage boue
			# self.foreuse = forageBoue
			self.k1 = 1.0		#	1.35: TC		1.30: FB
			self.Cmax = 0.0		#	30: TC			35: FB    
		
	def getLf(self):
		self.Lf = self.plateforme - self.inf
	
