# -*- coding: utf-8 -*-

from Core.getVal import getVal

class coucheRIDO():
    def __init__(self, values = None):
        """
        Re (T/m3, kPa/m, KsF/Ft) et Rp (1/m, 1/Ft) permettent le calcul du coefficient de
        réaction élastique horizontale Kh en un point où la pression verticale due au poids
        des terres au niveau z est P(z) par     Kh = Re + Rp * P(z)
        Si l'on désire un coefficient Kh constant pour la couche ignorer Rp
        """    
        self.sup = 0.0
        self.inf = 0.0
        self.PVh = 0.0
        self.PVd = 0.0
        self.Ka = 0.0
        self.K0 = 0.0
        self.Kp = 0.0
        self.C  = 0.0
        self.phi = 0.0
        self.Da = 0.0
        self.Dp = 0.0
        self.Re = 0.0    
        # Get values
        getVal(self, values)

class solRIDO():
    def __init__(self):
        self.etat = 0
        self.pression = 0.0
        self.surcharge = 0.0
        self.kh = 0.0

class appuiRIDO():
    def __init__(self, values = None):
        self.id = 0
        self.type = ""  # "but" ou "tir"
        self.niveau = 0.0
        self.influence = 0.0
        self.inclinaison = 0.0
        self.precontrainte = 0.0
        self.raideur = 0.0
        self.charge = [] # {'phase': 1, 'val': }

        # Get values
        getVal(self, values)

class niveauRIDO():
    def __init__(self, values = None):
        self.niveau = 0.0
        self.deplacement = 0.0
        self.rotation = 0.0
        self.M = 0.0
        self.V = 0.0
        self.N = 0.0
        self.chargeRepartie = 0.0
        self.sol1 = solRIDO()
        self.sol2 = solRIDO()

        # Get values
        getVal(self, values)

class phaseRido:
    def __init__(self, id = 0):
        self.id = id
        self.table = []
        self.appuis = []
        self.buteeSol1 = 0
        self.buteeSol2 = 0.0
        self.sommeChargeSol1 = 0.0
        self.sommeChargeSol2 = 0.0