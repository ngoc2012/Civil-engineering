# -*- coding: utf-8 -*-

from Core.getVal import getVal
from BA.Materiaux.arma import arma
from BA.Materiaux.beton import beton
from BA.Materiaux.setEb import setEb

class BAmat(object):
    def __init__(self, values=None):
        self.arma = arma()
        self.beton = beton()
        self.norme = ""
        self.limMat = None

        # "limMat": {
        #     "CARA" :{
        #         "faMin": -300.0,
        #         "fbMax": 0.6
        #     },
        #     "FOND" :{
        #         "ebMax": 3.5
        #     }
        # }

        # Get values
        if values != None:
            getVal(self, values)

        self.arma.getFyd()              # A partir de fck
        self.beton.setFck()
        setEb(self.beton.Eb, self.beton.Ecm, 2.0, 0.5, 0.5)

        if values != None:
            getVal(self, values)
            if 'arma' in values.keys():
                if 'classe' in values['arma'].keys():
                    self.arma.setClasse()
            if 'beton' in values.keys():
                if 'Eb' in values['beton'].keys():
                    for key in values['beton']['Eb'].keys():
                        self.beton.Eb[key] = values['beton']['Eb'][key]
