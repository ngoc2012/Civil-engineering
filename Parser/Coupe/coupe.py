# -*- coding: utf-8 -*-

# class coupeParam():

class coupe(object):
    def __init__(self, values = None):
        from Core.getVal import getVal

        # JSON
        self.folder = ""
        self.name = ""
        self.filename = ""
        self.etatsLimite = dict()
        self.litButons = []     # Distinguer avec les dalles
        
        # Values
        self.etatList = dict()
        self.unite = "kN"

        self.niveauAf = []
        self.niveauAt = []
        self.AfDispo = []  # Armatures disposées côté fouille
        self.AtDispo = []  # Armatures disposées côté terre
        
        self.ratio = 0.0    # Ratio total
        self.ratio1 = 0.0   # Ratio des bars verticaux
        self.ratio2 = 0.0   # Ratio des bars verticaux avec les cadres
        
        getVal(self, values)
