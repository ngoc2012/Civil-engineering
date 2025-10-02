# -*- coding: utf-8 -*-

from BA.Pieu.sectionPieu import sectionPieu
from Pieu.pieu import pieu

class pieuCirc(pieu):
    def __init__(self, values = None):
        super(pieuCirc, self).__init__(values)     
        self.diametre = 0.0
        self.diaList = None
        self.diaBarsMax = None
        
        self.sectionP = sectionPieu()
        self.sectionPmini = sectionPieu()
        
        self.output = dict()
        
        self.sectionMetal = dict()
        self.sectionMetalBeche = dict()

        from Core.getVal import getVal
        getVal(self, values)

        self.setDiametre(self.diametre)
        
        self.getDiaList()

        for key in ['B', 'diametre', 'section', 'perimetre', 'inertie']:
            if key in values.keys():
                setattr(self, key, values[key])
                # print(key, values[key], getattr(self, key))

    def setDiametre(self, dia):
        self.diametre = dia
        self.B = dia
        import math
        self.section = math.pi*dia*dia/4.0

        if self.typeFondation in ["M1", "M2", "MIGU"]:
            if self.sectionMetal['beche']:
                Dext = (self.sectionMetalBeche['diaExt'] - 2*self.sectionMetalBeche['corrosion'])/1000.0
                ep = (self.sectionMetalBeche['ep'] - self.sectionMetalBeche['corrosion'])/1000.0
            else:
                Dext = (self.sectionMetal['diaExt'] - 2*self.sectionMetal['corrosion'])/1000.0
                ep = (self.sectionMetal['ep'] - self.sectionMetal['corrosion'])/1000.0

            self.inertie = math.pi*(pow(Dext, 4) - pow(Dext - 2*ep, 4))/64
        else:
            self.inertie = math.pi*pow(dia, 4)/64
            self.EI = math.pi*pow(dia, 4)/64*20000000
        self.perimetre = math.pi*dia
        # print("setDiametre", )
        # TODO: Pour disposer les armatures dans la section
        self.sectionP.diametre = dia
        self.sectionPmini.diametre = dia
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