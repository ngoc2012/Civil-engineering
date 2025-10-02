# -*- coding: utf-8 -*-

import math

# ==============================================================
# K0
# RIDO
def Jaky1(param):
    return (1.0 - math.sin(math.radians(param['phi'])))

# RIDO - Formule 1994
def Jaky2(param):
    sinPhi = math.sin(math.radians(param['phi']))
    return (1.0 - sinPhi)*(1 + 2.0/3.0*sinPhi)/(1.0 + sinPhi)

# KREA
def Jaky3(param):
    # i: Inclinaison du talus
    sinI = math.sin(math.radians(param['i']))
    # phi: Angle de frottement du sols
    sinPhi = math.sin(math.radians(param['phi']))
    return (1.0 + sinI)*(1.0 - sinPhi)

# ==============================================================
# Ka, Kp
# Mécanique de sols - Théorie et pratique - 1997 - Québec, Canada
def Rankine1(param):
    return {
        "Ka": pow(math.tan(math.pi/4.0 - math.radians(param['phi'])/2.0), 2),
        "Kp": pow(math.tan(math.pi/4.0 + math.radians(param['phi'])/2.0), 2)
    }

# Mécanique de sols - CHEC
def Rankine2(param):
    # i: inclinaison du talus
    cosI = math.cos(math.radians(param['i']))
    cosPhi = math.cos(math.radians(param['phi']))
    Ka = (cosI - pow(cosI*cosI - cosPhi*cosPhi, 0.5))/(cosI + pow(cosI*cosI - cosPhi*cosPhi, 0.5))
    return {
        "Ka": Ka,
        "Kp": 1.0/Ka
    }

# KREA
def Rankine3(param):
    # i: inclinaison du talus
    cosI = math.cos(math.radians(param['i']))
    cosPhi = math.cos(math.radians(param['phi']))
    Ka = (cosI - pow(cosI*cosI - cosPhi*cosPhi, 0.5))/(cosI + pow(cosI*cosI - cosPhi*cosPhi, 0.5))*cosI
    Kp = (cosI + pow(cosI*cosI - cosPhi*cosPhi, 0.5))/(cosI - pow(cosI*cosI - cosPhi*cosPhi, 0.5))*cosI
    return {
        "Ka": Ka,
        "Kp": Kp
    }

# Mécanique de sols - Théorie et pratique - 1997 - Québec, Canada
def Coulomb1(param):
    # i: Inclinaison du talus
    i = math.radians(param['i'])
    # beta: Inclinaison de la paroi
    beta = math.radians(param['beta'])
    # phi: Angle de frottement du sols
    phi = math.radians(param['phi'])
    # delta: Inclinaison de la poussée
    deltaA = math.radians(param['deltaA'])
    deltaP = math.radians(param['deltaP'])

    Ka = pow(math.sin(beta - phi)/math.sin(beta)/(pow(math.sin(beta + deltaA) ,0.5) + pow(math.sin(deltaA + phi)*math.sin(phi - i)/math.sin(beta - i) ,0.5)) ,2)
    Kp = pow(math.sin(beta + phi)/math.sin(beta)/(pow(math.sin(beta - deltaP) ,0.5) + pow(math.sin(deltaP + phi)*math.sin(phi + i)/math.sin(beta - i) ,0.5)) ,2)

    return {
        "Ka": Ka,
        "Kp": Kp
    }

# Mécanique de sols - CHEC
def Coulomb2(param):
    # i: Inclinaison du talus
    i = math.radians(param['i'])
    # beta: Inclinaison de la paroi
    beta = math.radians(param['beta'])
    # phi: Angle de frottement du sols
    phi = math.radians(param['phi'])
    # delta: Inclinaison de la poussée
    deltaA = math.radians(param['deltaA'])
    deltaP = math.radians(param['deltaP'])
    Ka = pow(math.sin(beta - phi) ,2)/pow(math.sin(beta) ,2)/math.sin(beta - deltaA)/(1.0 + pow(math.sin(phi + deltaA)*math.sin(phi - i)/math.sin(beta - deltaA)/math.sin(beta + i) ,0.5))
    Kp = 1.0/( pow(math.sin(beta - phi) ,2)/pow(math.sin(beta) ,2)/math.sin(beta - deltaP)/(1.0 + pow(math.sin(phi + deltaP)*math.sin(phi - i)/math.sin(beta - deltaP)/math.sin(beta + i) ,0.5)))

    return {
        "Ka": Ka,
        "Kp": Kp
    }

# KREA
def Coulomb3(param):
    # i: Inclinaison du talus
    i = math.radians(param['i'])
    # beta: Inclinaison de la paroi
    beta = math.radians(param['beta'])
    lambd = beta - math.pi/2.0
    # phi: Angle de frottement du sols
    phi = math.radians(param['phi'])
    # delta: Inclinaison de la poussée
    deltaA = math.radians(param['deltaA'])
    deltaP = math.radians(param['deltaP'])

    Ka = pow(math.cos(lambd - phi) ,2)/math.cos(lambd + deltaA)/pow(1.0 + pow(math.sin(phi + deltaA)*math.sin(phi - i)/math.cos(lambd + deltaA)/math.cos(lambd - i) ,0.5), 2)
    Kp = pow(math.cos(lambd + phi) ,2)/math.cos(lambd + deltaP)/pow(1.0 - pow(math.sin(phi - deltaP)*math.sin(phi + i)/math.cos(lambd + deltaP)/math.cos(lambd - i) ,0.5), 2)

    return {
        "Ka": Ka,
        "Kp": Kp
    }


def Coulomb4theta(param):
    import math

    # phi: Angle de frottement du sols
    phi = math.radians(param['phi'])
    # delta: Inclinaison de la poussée
    deltaA = math.radians(param['deltaA'])
    deltaP = math.radians(param['deltaP'])
    # beta: Inclinaison de la paroi
    beta = math.radians(param['beta'])
    # theta: Plan de glissement
    theta = math.radians(param['theta'])
    # i: Inclinaison du talus
    i = math.radians(param['i'])
    gammaSol = param['gammaSol']
    H = param['H']

    h = H*(1.0/math.tan(theta) + math.tan(beta - math.pi/2.0))*math.tan(theta)*math.tan(i)/(math.tan(theta) - math.tan(i))
    AF = (h+H)/math.sin(theta)
    L = (h+H)/math.tan(theta)
    S = (H+h/2.0)*(L + H*math.tan(beta - math.pi/2.0)) - L*(H+h)/2.0 - H*H*math.tan(beta - math.pi/2.0)/2.0

    W = S*gammaSol
    C = AF*param['C']

    if abs(theta - phi) < 0.001:
        Fa = 0.0
        Ra = 0.0
    else:
        Fa = (W - C*(math.sin(theta) + math.cos(theta)/math.tan(theta - phi)))
        Fa /= math.cos(beta - math.pi/2.0 + deltaA)/math.tan(theta - phi) + math.sin(beta - math.pi/2.0 + deltaA)
        Ra = ( C*math.cos(theta) + Fa*math.cos(beta - math.pi/2.0 + deltaA) )/math.sin(theta - phi)

    Fp = (W - C*(math.sin(theta) + math.cos(theta)/math.tan(theta + phi)))
    Fp /= math.cos(beta - math.pi/2.0 + deltaP)/math.tan(theta + phi) + math.sin(beta - math.pi/2.0 + deltaP)
    Rp = ( C*math.cos(theta) + Fp*math.cos(beta - math.pi/2.0 + deltaP) )/math.sin(theta + phi)

    # print(h, H)
    Ka = 2*Fa/gammaSol/H/H

    Kp = 2*Fp/gammaSol/H/H

    def degree(r):
        return 180.0*r/math.pi

    return {"Fa": Fa, "Ra": Ra, "Fp": Fp, "Rp": Rp, "Ka": Ka, "Kp": Kp, "theta": degree(theta)}

def Coulomb4(param):
    phiMax = 90.0
    phiMin = param['i'] + 2*phiMax/param['maille']
    
    FaMax = 0.0
    FaTheta = phiMax
    FpMin = 10000000.0
    FpTheta = phiMax
    Ka = 0.0
    Kp = 0.0
    for i in range(param['maille']):
        param['theta'] = phiMax - i*(phiMax - phiMin)/param['maille']
        r = Coulomb4theta(param)

        if r['Fa'] > FaMax:
            Ka = r['Ka']
            FaMax = r['Fa']
            FaTheta = r['theta']

        if (r['Fp'] < FpMin) & (r['Kp'] > (1 - math.sin(param['phi']))):
            Kp = r['Kp']
            FpMin = r['Fp']
            FpTheta = r['theta']
    
    return {"Ka": Ka, "Kp": Kp, "Fa": FaMax, "FaTheta": FaTheta, "FpMin": FpMin, "FpTheta": FpTheta}

def test():
    import math

    beta = math.radians(111.854)
    theta = math.radians(55.644)
    i = math.radians(22.087)
    H = 10.0
    h = H*(1.0/math.tan(theta) + math.tan(beta - math.pi/2.0))*math.tan(theta)*math.tan(i)/(math.tan(theta) - math.tan(i))
    print(h)

    AF = (h+H)/math.sin(theta)

    print(AF)

    L = (h+H)/math.tan(theta)

    print(L)

    S = (H+h/2.0)*(L + H*math.tan(beta - math.pi/2.0)) - L*(H+h)/2.0 - H*H*math.tan(beta - math.pi/2.0)/2.0

    print(S)

    phi = math.radians(30.0)
    delta = math.radians(20.0)

    def degree(r):
        return 180.0*r/math.pi

    print(degree(theta-phi))

    print(degree(math.pi - beta - delta))

    print(degree(beta - math.pi/2.0 + delta))

    W = 29.899

    C = 10.76

    F = (W - C*(math.sin(theta) + math.cos(theta)/math.tan(theta - phi)))

    F /= math.cos(beta - math.pi/2.0 + delta)/math.tan(theta - phi) + math.sin(beta - math.pi/2.0 + delta)

    R = ( C*math.cos(theta) + F*math.cos(beta - math.pi/2.0 + delta) )/math.sin(theta - phi)

    print(F)

    print(R)

    C = 24.628

    Fp = (W - C*(math.sin(theta) + math.cos(theta)/math.tan(theta + phi)))

    Fp /= math.cos(beta - math.pi/2.0 + delta)/math.tan(theta + phi) + math.sin(beta - math.pi/2.0 + delta)

    print(Fp)

    Rp = ( C*math.cos(theta) + Fp*math.cos(beta - math.pi/2.0 + delta) )/math.sin(theta + phi)

    print(Rp)