# -*- coding: utf-8 -*-

from BA.Pieu.sectionPieu import sectionPieu
from Pieu.pieu import pieu

class barrette(pieu):
    def __init__(self, values = None):
        super(barrette, self).__init__(values)     
        self.epaisseur = 0.0
        self.largeur = 0.0
        self.diaList = None
        self.diaBarsMax = None
        
        self.sectionP = sectionPieu()
        self.sectionPmini = sectionPieu()
        
        self.output = dict()
        
        # self.sectionMetal = dict()
        # self.sectionMetalBeche = dict()

        from Core.getVal import getVal
        getVal(self, values)

        self.setEpaisseur(self.epaisseur, self.largeur)
        
        self.getDiaList()

        for key in ['B', 'diametre', 'section', 'perimetre', 'inertie']:
            if key in values.keys():
                setattr(self, key, values[key])
                # print(key, values[key], getattr(self, key))

    def setEpaisseur(self, ep, la):
        self.epaisseur = ep
        self.largeur = la
        self.B = ep
        import math
        self.section = ep*la
        self.inertie = la*ep*ep*ep/12.0

        self.perimetre = (ep + la)*2.0
        self.sectionP.diametre = ep
        self.sectionPmini.diametre = ep
        self.getCe()
    
    def getCe(self):
        Cd = 1.0 - 0.25*(1.0 + self.paramCe['d']/self.diametre)
        self.Ce = min(1.0 - Cd*(2.0 - (1.0/self.paramCe['m'] + 1.0/self.paramCe['n'])), 1.0)

    def getDiaList(self):
        from Core.importJson import importJson
        if self.diaList == None:
            if self.typeFondation == "FTC":
                self.diaList = importJson("C:/Users/mnnguyen/Documents/Gcpm/codes/Pieu/" + "tarriereCreuse.json")
            elif self.typeFondation == "FS":
                self.diaList = importJson("C:/Users/mnnguyen/Documents/Gcpm/codes/Pieu/" + "forageSec.json")
            elif self.typeFondation == "FB":
                self.diaList = importJson("C:/Users/mnnguyen/Documents/Gcpm/codes/Pieu/" + "forageBoue.json")
            
    def getNextDia(self):
        index = self.diaList['diametre'].index(self.diametre)
        if index == (len(self.diaList['diametre'])-1):
            return False  
        else:
            self.setDiametre(self.diaList['diametre'][index + 1])
            return True