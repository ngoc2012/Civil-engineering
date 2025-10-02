# -*- coding: utf-8 -*-

from Metal.profil import profil
from Metal.Profil.tubeProfils import tubeProfils

class tubeMetal(profil):
    def __init__(self, values=None):
        self.t = 10     # 
        self.d = 1000   # 
        
        from Core.getVal import getVal
        getVal(self, values)

        self.limite = {
        'Min' : {
            't' : 0,       
            'd' : 0,
        },
        'Unite' : {
            't' : "mm",
            'd' : 'mm',      
        },
        'Legend' : {
            't' : "Epaisseur (mm)", 
            'd' : "Diamètre (mm)",
        }}
    
    def getClasse(self):
        # fy = [235, 275, 355, 420, 460]
        epxilon2 = 235/self.fy
        dt = self.d/self.t
        if dt <= (50*epxilon2):
            self.classe = 1
        elif dt <= (70*epxilon2):
            self.classe = 2
        elif dt <= (90*epxilon2):
            self.classe = 3
        else:
            self.classe = 4
        return self.classe

    def getNom(self):
        self.nom = str(self.d) +  "x" + str(self.t)
    
    def getSection(self):
        self.section = (self.d*self.d - (self.d-2*self.t)*(self.d-2*self.t))*3.14159265/400 
        return self.section

    def getInertie(self):
        self.Ix = 3.14159265*self.d*self.d*self.d*self.t/80000

    def predim(self, N):
        next
        # for tube in tubeProfils:
        #     print('[' + str(tube[0]) + ',' + str(tube[1]) + ',' + str() + '],')


