# -*- coding: utf-8 -*-

def muys(Mser, bo, d, fyd):
    # 'Calcul section armatures à ELS
    # 'muys
    # 'Mser (tm), bo (m), d (m), fyd (MPa)
    if (bo * d * d * fyd) == 0:
    	return 0
    else:
    	return Mser / (bo * d * d * fyd * 100)

def zbl(d, M):
    # 'Calcul section armatures à ELS (formule simplifiée)
    # 'muys
    # 'Mser (tm), bo (m), d (m), fcd (MPa)
    return 15 * d * (40 * M + 1) / (54 * M + 1) / 16


def muybu(MEd, bo, d, fcd):
    # 'Calcul section armatures à ELU
    # 'muy
    # 'Mu (tm), bo (m), d (m), fcd (MPa)
    if (bo * d * d * fcd) == 0:
    	return 0
    else:
    	return MEd / (bo * d * d * fcd * 100)
    
def zelu(MEd, bo, d, fcd):
    # 'Calcul section armatures à ELU
    # 'zelu (m)
    # 'muy, d (m)
    M = muybu(MEd, bo, d, fcd)
    return d * (1 - 0.4 * 1.25 * (1 - pow(1 - 2 * M, 0.5)))