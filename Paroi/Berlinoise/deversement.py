# -*- coding: utf-8 -*-

def deversement(MELU, profil, param):
    # Courbe de déversement:
    # Section en I laminées h/b <= 2 => a, h/b > 2 => b
    # Section en I soudés 	h/b <= 2 => c, h/b > 2 => d
    # Autres section: d
    import math
    E = 210000 # MPa
    G = 80770 # MPa 
    kz = 1.0
    kw = 1.0
    zg = profil['h']/2000.0	# (m)
    Iz = profil['Iz']/100000000.0 # cm4 => m4
    Iw = profil['Iw']*1000.0/1000000000000.0 # 10-3cm6 => m6
    It = profil['IT']/100000000.0 # cm4 => m4
    M1 = param['C1']*math.pi*math.pi*E*Iz/kz/kz/param['L']/param['L']
    M2 = pow(kz*kz/kw/kw*Iw/Iz + kz*kz*param['L']*param['L']*G*It/math.pi/math.pi/E/Iz + param['C2']*param['C2']*zg*zg, 0.5)
    Mcr = M1*(M2 - param['C2']*zg) # MNm

    courbe = {'a': 0.21, 'b': 0.34, 'c': 0.49, 'd': 0.76}
    alphaLT = courbe[param['courbe']]
    if param['classe'] < 3:
        Wy = profil['Wply']/1000000.0	# cm3 => m3
    else:
        Wy = profil['Wy']/1000000.0		# cm3 => m3

    # print({'Mcr': Mcr, 'Wy': Wy*1000000.0, 'fy': param['fy']})

    lambdaLT = pow(Wy*param['fy']/Mcr, 0.5)
    phiT = 0.5*(1.0 + alphaLT*(lambdaLT - 0.2) + lambdaLT*lambdaLT)
    chiLT = min(1/(phiT + pow(phiT*phiT - lambdaLT*lambdaLT, 0.5)), 1.0)
    gammaM1 = 1.0

    # print(profil['Profils'], param, {'Iz': profil['Iz'], 'Iw': profil['Iw'], 'IT': profil['IT'], 'Mcr': Mcr, 'phiT': phiT, 'chiLT': chiLT, 'Wy': Wy*1000000.0, 'MbRD': chiLT*Wy*param['fy']/gammaM1})

    return chiLT*Wy*param['fy']/gammaM1	# MNm
