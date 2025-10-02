# -*- coding: utf-8 -*-

from BA.Section.section import section

class cercle(section):
    def __init__(self, values = None):
        from Core.getVal import getVal
        super(cercle, self).__init__(values)  

        self.diametre = 0   # (m)
        # Get values
        getVal(self, values)
    
    def mailler(self):
        import math
        self.dispo.Xb = []
        self.dispo.Yb = []
        self.dispo.sbi = []
        # * =====================================
        # TODO: Surface of an element
        Rext = self.diametre/2
        Rint = 0
        s = math.pi*(Rext*Rext - Rint*Rint)/self.maille
        
        # * =====================================
        # TODO: Dimension du maillage
        d = pow(s, 0.5)             # Epaisseur de l'anneau (m) (brut)
        nc = round((Rext-Rint)/d)   # Number of circles
        d = (Rext-Rint)/nc          # Epaisseur de l'anneau (m) (final)

        # * =====================================
        # TODO: Maillage
        for i in range(int(nc)):
            Rexti = Rext-i*d
            Rinti = Rext-(i+1)*d
            Rmoy = (Rexti+Rinti)/2
            ns = round(2*math.pi*Rmoy/d)    # Number of sildes

            # Section d’un élément:
            si = math.pi*(Rexti*Rexti-Rinti*Rinti)/ns # m2
            phi = math.pi/ns
            Rcdg = (Rexti+Rinti-Rexti*Rinti/(Rexti+Rinti))*(2*math.sin(phi)/3/phi/math.cos(phi/2))
            # Section of a slide
            for j in range(int(ns)):
                self.dispo.Xb.append(Rcdg*math.cos((j+0.5)/ns*2*math.pi))
                self.dispo.Yb.append(Rcdg*math.sin((j+0.5)/ns*2*math.pi))
                self.dispo.sbi.append(si)