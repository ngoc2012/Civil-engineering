# -*- coding: utf-8 -*-

def setEb(Eb, Ecm, fluage, tauxQ, tauxG):
    # 12.2.1 (8) NF P 94-262
    Eb['ACC'] = Ecm
    Eb['QP'] = Ecm/fluage
    Eb['FREQ'] = Eb['QP']
    Eb['CARA'] = Ecm*(tauxQ + tauxG/fluage)
    Eb['FOND'] = Eb['CARA'] 