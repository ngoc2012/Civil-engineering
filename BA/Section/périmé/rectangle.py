# -*- coding: utf-8 -*-

from Core.getVal import getVal
from Core.unite import setUnite
from Core.limite import checkVal
from Core.Dict.merge_two_dicts import merge_two_dicts

from BA.Section.section import section
from BA.Section.dispoSection import dispoSection

class rectangle(section):
    def __init__(self, values = None):
        super(rectangle, self).__init__()
        self.largeur = 0.0      # cm
        self.hauteur = 0.0      # cm

        self.limite = merge_two_dicts(self.limite, {
        'Min' : {
            'largeur' : 0.0,       
            'hauteur' : 0.0,
            'maille': 20,      # Maille du béton trop petite risque de ne pas tout mobiliser
        },
        'Unite' : {
            'enrobage' : "cm",
            'largeur' : 'cm',      
            'hauteur' : 'cm',     
        },
        'Legend' : {
            'largeur' : "Largeur de la section rectangle", 
            'hauteur' : "Hauteur de a section rectangle",
            'barsLongInf' : "Bars longitudinals (nappe inférieur)",
            'barsLongSup' : "Bars longitudinals (nappe supérieur)",
            'barTrans' : "Bars transversaux",
            'espTrans' : "Espacement des bars transversaux",
        }})
        
        # Get values
        getVal(self, values)
        # self.donnes = values
        
        # Methods
        if self.maille != None:
            self.mailleSection(self.maille)
        
        # self.materiaux.setEtat()

    def getAmin(self, norme = "EC"):
        # NF EN 1992-1-1 §9.2.1.1 (1)
        if norme == "EC":
            self.dispo.Amin = max(0.26*self.materiaux.beton.fctm/self.materiaux.arma.fyk, 0.0013)*self.largeur*0.9*self.hauteur
        
    def mailleSection(self, maille):
        checkVal(self, False)
        nX = maille[0]
        nY = maille[1]
        si = setUnite(self, "largeur", "m")*setUnite(self, "hauteur", "m")/nX/nY
        espX = setUnite(self, "largeur", "m")/nX
        espY = setUnite(self, "hauteur", "m")/nY
        # Nappe inférieure
        for i in range(0, nX):
            for j in range(0, nY):
                self.dispo.Xb.append( -setUnite(self, "largeur", "m")/2 + espX*(i+0.5) )  # m
                self.dispo.Yb.append( -setUnite(self, "hauteur", "m")/2 + espY*(j+0.5) )  # m
                self.dispo.sbi.append(si) # cm2
        
        # Dessiner le rectangle
        L = setUnite(self, "largeur", "m")
        H = setUnite(self, "hauteur", "m")
        self.edges.append([-L/2, -L/2, L/2,  L/2, -L/2])
        self.edges.append([-H/2,  H/2, H/2, -H/2, -H/2])

