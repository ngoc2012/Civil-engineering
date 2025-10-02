# -*- coding: utf-8 -*-

from BA.Section.Cercle.cercle import cercle

class sectionPieu(cercle):
    def __init__(self, values = None):
        super(sectionPieu, self).__init__(values)

        from Core.getVal import getVal
        from BA.bar import bar

        self.barLong = bar()
        self.barTrans = bar() 
        self.diametre = 0.4
        self.enrobage = 7.5
        self.barTrans.diametre = 6
        self.barLong.diametre = 12
        self.barLong.nBars = 6
        self.out = dict()

        self.limite = {
            'Min' : {
                'diametre': 0.01,
                'enrobage': 0.01,
                'barLong.nBars': 6,
            },
            'MaxWarning' : { 
                'fck': 90,      
            },
            'MinWarning' : {
                'diametre': 0.4,
                'enrobage': 7.5  
            },
            'Unite' : {
                'diametre': "m",
                'enrobage': "cm",
            },
        }
        # Get values
        getVal(self, values)
        # self.donnes = values

    def getBarsMini(self, param):
        # * ===============================================================
        # TODO: Disposition minimales des armatures
        # Bars longitudinals
        # print("Disposition minimales des armatures:")
        # print(self.diametre)
        self.barLong.nBars = nBarsMini(self.diametre, self.enrobage)
        self.barLong.diametre = diaBarsPieuMini(self.diametre, self.barLong.nBars)
        # print("- Armatures longitudinales minimales: %dHA%d" % (self.barLong.nBars, self.barLong.diametre))

        # Bars transversals
        self.barTrans.diametre = diaCadrePieu(self.barLong.diametre, param['barTrans']['diaTaux'])
        self.barTrans.espacement = espCadres(self.barLong.diametre, param['barTrans']['espTaux'])
        # print("- Armatures transversales minimales: HA%d e=%d cm" % (self.barTrans.diametre, self.barTrans.espacement))
    
# * ===========================================
# TODO: Espacement 10cm min et 20cm max
# * ===========================================
# @param diaPieu (m)
# @param enrobage (cm)
def nBarsMini(diaPieu, enrobage):
    import math
    # * ===========================================
    # TODO: Nombre de bars minimal (20 cm espacement)
    n = math.ceil( (diaPieu - 2*enrobage/100)*math.pi/0.2 )

    # * ===========================================
    # TODO: 
    # multiOf = lambda x,y: round(x/y) == (x/y)
    # while (not multiOf(n,6)) & (not multiOf(n,4)):
    while ((n % 6) != 0) & ((n % 4) != 0):
        n += 1
    
    return max(int(n),6)

# * ==========================================
# TODO: Armatures longitudinales minimales suivant la section béton (NF P 94-262 §Q.3.4.2.2)
# @param diaPieu (m)
def diaBarsPieuMini(dPieu, nBars):
    import math
    from BA.bar import diametreBar
    Abeton = dPieu*dPieu*3.1415926/4 #   m2

    # * Section d'armatures minimale
    Asmin = 0.0
    if Abeton <= 0.5:
        Asmin = 50*Abeton  #   cm2
    elif Abeton > 1:
        Asmin = 25*Abeton  #   cm2
    else:
        Asmin = 25  #   cm2
    
    diaBar = math.sqrt(Asmin*400/nBars/math.pi)

    return max(diametreBar(diaBar), 12)

    # A = n * phi² * pi /400
    # self.diaBarLong = max(self.diaBarLong, self.diametreBar(pow(Asmin/self.nBars/3.1415926*400, 0.5)))

    # while (((self.nBars*self.diaBarLong*self.diaBarLong*3.1415926/400) / (self.diametre*3.1415926)) < 5):    # 5cm²/m mini
        # self.diaBarLong = self.diametreBar(self.diaBarLong + 1)
    # print ((self.nBars*self.diaBarLong*self.diaBarLong*3.14159265358979/400) / (self.diametre*3.14159265358979))
    # self.diaBarLong = max(self.diaBarLong, 12)


# * ==========================================
# TODO: Diamètre minimal des cadres (NF P 94-262 §Q.3.4.2.3)

# Leur diamètre est au moins égal aux quatre dixièmes (coef=0.4) du plus grand diamètre des barres longitudinales, avec un
# minimum de 6 mm. Il est recommandé d'adopter les valeurs données dans le tableau Q.3.4.2.3.
# @param dLongPieu: diamètre des bars longitudinals (mm)
def diaCadrePieu(dLongPieu, coef):
    from BA.bar import diametreBar
    return diametreBar(coef*dLongPieu)

# * ==========================================
# TODO: Espacement des cadres dans un pieu (NF P 94-262 §Q.3.4.2.3)

# L'écartement des barres transversales est au plus égal à 15 fois (coef = 15) le plus petit diamètre des barres longitudinales,
# avec un maximum de 35 cm.

# @param dLongPieu: diamètre des bars longitudinals (mm)
# @param espCadres: (cm)
def espCadres(dLongPieu, coef):
    import math
    esp = 5*math.floor(coef*dLongPieu/10/5)
    return min(esp, 35)