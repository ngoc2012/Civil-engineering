# -*- coding: utf-8 -*-

from pieu import pieu
class barrette(pieu):
    def __init__(self, values = None):
        pieu.__init__(self, values)     
        self.largeur = 0.0

        from Core.getVal import getVal
        getVal(self, values)    

    def setDimension(self, B, La):
        self.B = B
        self.section = B*La
        self.perimetre = 2*B + 2*La