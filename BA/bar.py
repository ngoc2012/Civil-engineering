# -*- coding: utf-8 -*-

def getPoids(bar0):
    return bar0['nBars']*poidsBar(bar0['diametre'])*(bar0['start']['z'] - bar0['end']['z'])
    # self.poids = poids
    # return poids

def sectionBar(diametre):
    import math
    return math.pi*diametre*diametre/4.0

def diametre(section):
    import math
    return pow(section*4/math.pi, 0.5)

def encombrBar(diametre):
    listDia = [[5.0, 6.0], [6.0, 7.1], [8.0, 9.45], [10.0, 11.8], [12.0, 14.2], [14.0, 16.6], [16.0, 18.85], [20.0, 23.6], [25.0, 29.6], [32.0, 38], [40.0, 47.50]]
    for bar in listDia:
        if diametre == bar[0]:
            return bar[1]
    return 1.19*bar[1]

def diametreBar(diaBrut):
    listDia = [5.0, 6.0, 8.0, 10.0, 12.0, 14.0, 16.0, 20.0, 25.0, 32.0, 40.0]
    for d in listDia:
        if diaBrut <= d:
            return d
    return d

# Poids d'un diamètre (kg)
def poidsBar(diaBar):
    return sectionBar(diaBar/1000)*7850

class bar(object):
    def __init__(self, values=None):
        from Core.getVal import getVal
        from Geometre.point import point

        self.diametre = 5.0     # mm
        self.encombrant = 5     # mm
        self.nBars = 1.0
        self.start = point()
        self.end = point()
        self.espacement = 10.0  # cm
        self.section = 0.0      # cm²
        self.ratio = 1.0        # Un coefficient appliqué sur la section (répartir des barres)
        self.effectif = 1.0     # Un coefficient appliqué sur la section en vérifiant la section (arrêt de barres)
        self.recouvrement= 50.0  # fois
        self.type = ""
        self.fa = 0.0
        self.poids = 0.0

        self.translate = point()
        self.limite = {'Max' : {   
            'diametre' : 40,  
        },
        'Min' : {
            'diametre': 0,
            'encombrant': 0,
            'nBars': 0,          
        },
        'MinWarning' : {
            'diametre' : 5,  
        },
        'Unite' : {
            'diametre' : "mm",
            'encombrant' : "mm", 
            'espacement' : "cm",     
        },
        'Legend' : {
            'nBars' : "Nombre de bars ou de brins",
            'diametre' : "Diamètre des bars (mm)",
            'espacement' : "Espacement des bars (transversaux) (cm)",
        }}
        # Get values
        getVal(self, values)
        self.translate.getEval1()
        self.start.getEval1()
        self.end.getEval1()

        # self.donnes = values
        self.encombrant = encombrBar(diametre)
        if values != None:
            if "section" not in values:
                self.getSection()
    
    def getRecouvrement(self, table):
        # recouvrement = [[12.0,	14.0,	16.0,	20.0,	25.0,	32.0,	40.0], 
		# 			[34.0,	34.0,	34.0,	34.0,	34.0,	39.0,	46.0]]
        from Core.Table.table import rowInter
        self.recouvrement = rowInter(self.diametre, table[0], table[1])

    def getTranslate(self):
        # print(self.translate.x, self.translate.y, self.translate.z)
        # print(self.translate.x, self.translate.y, self.translate.z)
        # print(self.start.x, self.start.y, self.start.z)
        self.start.translate(self.translate)
        self.end.translate(self.translate)
    
    def getEncombr(self):
        self.encombrant = encombrBar(self.diametre)

    def getBars(self, Amin, loi, espacement):
        # Amin: cm²
        # espacement: 'max' or 'min'
        import math
        if espacement == 'max':
            # Nombre de barres minimal
            self.nBars = 100/loi.espacementMax
            self.getDiametre(Amin)
            self.nBars = math.ceil(Amin/sectionBar(self.diametre/10)*10)/10
            self.nBars = math.ceil(max(self.nBars, 100/loi.espacementMax)*10)/10
        if espacement == 'min':
            # Nombre de barres maximal
            self.nBars = 100/loi.espacementMin
            self.getDiametre(Amin)
            self.nBars = math.ceil(Amin/sectionBar(self.diametre/10)*10)/10
            # self.nBars = math.ceil(max(self.nBars, 100/loi.espacementMax)*10)/10
    
    def getPoids(self):
        poids = self.nBars*poidsBar(self.diametre)*(self.start.z - self.end.z)
        self.poids = poids
        return poids
    
    def getDiametre(self, Amin):
        # Amin: cm²
        self.diametre = diametre(Amin*100/self.nBars)
        self.diametre = diametreBar(self.diametre)
        self.getSection()

    def getSection(self):
        self.section = self.nBars*sectionBar(self.diametre/10)

    def getAncrageBar(self, z):
        sup = max(self.start.z, self.end.z)
        inf = min(self.start.z, self.end.z)
        Lr = self.recouvrement*self.diametre/1000
        self.getSection()
        if (z < sup) & (z > inf):
            if (z <= (sup-Lr)) & (z >= (inf+Lr)):
                return self.section
            else:
                A1 = self.section
                A2 = self.section
                if z > (sup-Lr):
                    A1 = (sup-z)/Lr*self.section
                if z < (inf+Lr):
                    A2 = (z-inf)/Lr*self.section
                return min(A1, A2)
        else:
            return 0.0
    
    