# -*- coding: utf-8 -*-


from BA.Section.section import section

class rectangle(section):
    def __init__(self, values = None):
        from Core.getVal import getVal
        from Core.Dict.merge_two_dicts import merge_two_dicts  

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

    def translate(self, x, y):
        from Geometre.rotate import translate
        if isinstance(x, str):
            x = eval(x)
        if isinstance(y, str):
            y = eval(y)
        translate(self.edges[0], self.edges[1], x, y)
        for bar in self.dispo.barList:
            bar.start.x, bar.start.y = translate(bar.start.x, bar.start.y, x, y)
        translate(self.dispo.Xb, self.dispo.Yb, x, y)
    
    def rotate(self, phi):
        from Geometre.rotate import rotate
        rotate(self.edges[0], self.edges[1], phi)
        # print "++++"
        # from pprint import pprint
        # pprint(self.dispo, indent=2)
        # print self.dispo.barList
        for bar in self.dispo.barList:
            bar.start.x, bar.start.y = rotate(bar.start.x, bar.start.y, phi)
        rotate(self.dispo.Xb, self.dispo.Yb, phi)

    def getAmin(self, norme = "EC"):
        # NF EN 1992-1-1 §9.2.1.1 (1)
        if norme == "EC":
            self.dispo.Amin = max(0.26*self.materiaux.beton.fctm/self.materiaux.arma.fyk, 0.0013)*self.largeur*0.9*self.hauteur
        
    def mailleSection(self, maille):
        from Core.unite import setUnite
        from Core.limite import checkVal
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

def getAmin(largeur, hauteur, fctm, fyk, norme = ["EC"]):
    # NF EN 1992-1-1 §9.2.1.1 (1)
    if "EC" in norme:
        return max(0.26*fctm/fyk, 0.0013)*largeur*0.9*hauteur
    else:
        return 0.0