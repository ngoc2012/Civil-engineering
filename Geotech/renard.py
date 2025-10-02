# -*- coding: utf-8 -*-

def getu(d, t):
    import math
    u = 0.4
    fx = 1000.0
    nboucle = 100
    i = 0
    while (abs(fx) > 0.1) & (i < nboucle):
        i += 1
        fx = math.tan(math.pi*u) - math.pi*u - math.pi*t/d
        dfx = math.pi*(1.0 + pow(math.tan(math.pi*u),2)) - math.pi
        u -= fx/dfx
    return u

def perteCharge(param):

    print("Calcul du gradient hydraulique:")

    output = dict()
    d = param['d']
    t = param['t']
    D = param['D']

    import math
    # ================== D infinie ==================
    # Solution approchée
    u = 1/(1+math.sqrt(1+d/t))
    fx = math.tan(math.pi*u) - math.pi*u - math.pi*t/d
    output['approche1'] = u + 0.0
    output['approche1fx'] = fx + 0.0
    # print("Calcul renard: D infinie, solution approchée 1:", u, d/t, fx)
    u = 1/(1+math.sqrt(1+2*d/3/t))
    fx = math.tan(math.pi*u) - math.pi*u - math.pi*t/d
    output['approche2'] = u + 0.0
    output['approche2fx'] = fx + 0.0
    # print("Calcul renard: D infinie, solution approchée 2:", u, d/t, fx)
    # Solution exacte:
    u = getu(d, t)
    fx = math.tan(math.pi*u) - math.pi*u - math.pi*t/d
    # output['exacte'] = math.tan(math.pi*u) - math.pi*u - math.pi*t/d
    output['exacte'] = u + 0.0
    output['exactefx'] = fx + 0.0
    # print("Calcul renard: D infinie, solution exacte:", u, d/t, fx)
    # ================== D finie ==================
    D1 = D/(D-t)
    d1 = (D+d)/(D-t)
    u1 = math.log(D1 + math.sqrt(D1*D1-1.0)) / ( math.log(d1 + math.sqrt(d1*d1-1)) + math.log(D1 + math.sqrt(D1*D1 - 1.0)) )
    
    pi2 = math.pi*math.pi
    # u = 8.0/pi2*u1 + (pi2-8.0)/2/pi2
    output['finie'] = 8.0/pi2*u1 + (pi2-8.0)/2/pi2
    # print("Calcul renard: D finie, solution exacte:", u, D)

    return output

def renard(couches, param):
    # Vérification au Renard solide conformément à l'article 15.3 de NF P 94-282

    output = param

    # Tableau A.2.1 (A1)
    gammaGsup = 1.35    # Action permanente défavorable
    gammaGinf = 1.00    # Action permanente favorable
    gammaQsup = 1.50    # Action variable défavorable
    gammaQinf = 1.00    # Action variable favorable

    output['qdst'] = {}
    output['qdst']['surcharge'] = param['surcharge']

    output['qdst']['eau'] = max(param['zw1'] - couches[0]['sup'], 0.0)*param['gammaE']  # Eau surpasse palteforme
    output['sv2k'] = max(param['zw2'] - param['zh'], 0.0)*param['gammaE']               # Eau surpasse fouille

    output['H'] = param['zw1'] - param['zw2']
    output['qdst']['eau'] += param['gammaE']*(1-param['u'])*output['H']
    output['sv2k'] -= param['gammaE']*param['u']*output['H']

    # coucheBas = couches[0]
    # for couche in couches:
    #     output['qdst'] += max(couche['sup'] - max(param['zf'], couche['inf']), 0.0)*couche['PVh']*gammaGsup
    #     output['qdst'] -= max(min(param['zw1'], couche['sup']) - max(param['zf'], couche['inf']), 0.0)*(1-param['i1'])*param['gammaE']*gammaGsup

    #     output['sv2k'] += max(min(param['zh'], couche['sup']) - max(param['zf'], couche['inf']), 0.0)*couche['PVh']*gammaGinf
    #     output['sv2k'] -= max(min(param['zw2'], couche['sup']) - max(param['zf'], couche['inf']), 0.0)*(1+param['i2'])*param['gammaE']*gammaGinf

    #     if (param['zf'] <= couche['sup']) & (param['zf'] >= couche['inf']):
    #         coucheBas = couche

    # print(param)
    # print(couches)
    # print("Vérification au Renard solide conformément à l'article 15.3 de NF P 94-282")
    output['couches'] = []
    coucheBas = couches[0]
    output['qdst']['sol'] = 0.0
    for couche in couches:
        output['couches'].append({
            'couche': couche['nom'],
            'sup': couche['sup'],
            'phi': couche['phi'],
            'C': couche['C'],
            'PVd': couche['PVd'],
            'h1': max(couche['sup'] - max(param['zw1'], couche['inf']), 0.0),
            'qdst_PVh': max(couche['sup'] - max(param['zw1'], couche['inf']), 0.0)*couche['PVh'],
            'h2': max(min(couche['sup'], param['zw1']) - max(param['zf'], couche['inf']), 0.0),
            'qdst_PVd': max(min(couche['sup'], param['zw1']) - max(param['zf'], couche['inf']), 0.0)*couche['PVd'],
            'h3': max(min(param['zh'], couche['sup']) - max(param['zw2'], couche['inf']), 0.0),
            'sv2k_PVh': max(min(param['zh'], couche['sup']) - max(param['zw2'], couche['inf']), 0.0)*couche['PVh'],
            'h4': max(min(param['zw2'], couche['sup']) - max(param['zf'], couche['inf']), 0.0),
            'sv2k_PVd': max(min(param['zw2'], couche['sup']) - max(param['zf'], couche['inf']), 0.0)*couche['PVd'],
        })

        # print(output['couches'][-1])

        output['qdst']['sol'] += max(couche['sup'] - max(param['zw1'], couche['inf']), 0.0)*couche['PVh']
        output['qdst']['sol'] += max(min(couche['sup'], param['zw1']) - max(param['zf'], couche['inf']), 0.0)*couche['PVd']

        # output['qdst']['sol'] += max(couche['sup'] - max(param['zw1'], couche['inf']), 0.0)*couche['PVd']
        # output['qdst']['sol'] += max(couche['sup'] - max(param['zf'], couche['inf']), 0.0)*couche['PVd']

        output['sv2k'] += max(min(param['zh'], couche['sup']) - max(param['zw2'], couche['inf']), 0.0)*couche['PVh']
        output['sv2k'] += max(min(param['zw2'], couche['sup']) - max(param['zf'], couche['inf']), 0.0)*couche['PVd']
        # output['sv2k'] += max(min(param['zh'], couche['sup']) - max(param['zf'], couche['inf']), 0.0)*couche['PVd']
        
        if (param['zf'] <= couche['sup']) & (param['zf'] >= couche['inf']):
            coucheBas = couche

    # output['couches'].append({
    #     'couche': couche['nom'],
    #     'qdst_PVh': max(couche['sup'] - max(param['zw1'], couche['inf']), 0.0)*couche['PVh']*gammaGsup,
    #     'qdst_PVd': max(couche['sup'] - max(param['zf'], couche['inf']), 0.0)*couche['PVd']*gammaGsup
    # })
    # print(output['qdst'])
    for i in range(len(output['couches'])):
        for key in output['couches'][0].keys():
            if key not in ['couche']:
                output['couches'][i][key] = round(output['couches'][i][key]*100.0)/100.0

    import math
    # Tableau A.2.6 (R1)
    gammaRe = 1.10  # Résistance globale au cisaillement sur une surface de rupture
    # §C.3.2 Facteurs partiels pour les paramètres des sols et les résistances
    gammaPhip = 1.25
    gammaCp = 1.25
    tanPhid = math.tan(math.radians(coucheBas['phi']))/gammaPhip
    Phid = math.atan(tanPhid)
    # output['Nq'] = pow(math.tan(math.pi/4.0 + math.radians(coucheBas['phi'])/2.0), 2)*math.exp(math.pi*math.tan(math.radians(coucheBas['phi'])))

    output['Nq'] = pow(math.tan(math.pi/4.0 + Phid/2.0), 2)*math.exp(math.pi*tanPhid)

    output['NqC'] = (output['Nq'] - 1.0)/tanPhid

    output['qstb1'] = output['Nq']*output['sv2k'] + output['NqC']*coucheBas['C']/gammaCp
    output['qstb1'] /= gammaRe

    # Cas de sol fin (en conditions non drainées):
    output['stb2'] = (math.pi + 2.0)*coucheBas['C']
    gammaCu = 1.4
    output['stb2'] /= (gammaRe*gammaCu)
    output['coucheBas'] = coucheBas

    output['qdst']['total'] = gammaQsup*output['qdst']['surcharge'] + gammaQsup*output['qdst']['eau'] + gammaGsup*output['qdst']['sol']
    output['taux1'] = output['qdst']['total']/output['qstb1']
    output['taux2'] = 1.0
    if output['stb2'] > 0.01:
        output['taux2'] = output['qdst']['total']/output['stb2']

    return output

def main():
        
    # projet.py
    # * ========================== PROJET ===========================
    import os
    # currentdir = os.path.dirname(os.path.abspath(inspect.getfile(inspect.currentframe())))

    # projetList = importJson(currentdir + '\\projet.json')
    import sys
    if len(sys.argv) > 2:
        lst = sys.argv[1]
        rapport = sys.argv[2]
        for f in [lst, rapport]:
            if not os.path.isfile(f):
                print ("Error : file %s n'existe pas" % f )
                return False
    else:
        return False

    from RIDOLSTdonnees import RIDOLSTdonnees
    paramLST = RIDOLSTdonnees(lst)


    # # * ========================== DATA ===========================
    # # TODO: Import data
    # param = importJson(projetVerDir + 'param.json')
    # return param, paroiName
    u = perteCharge({
        'd': paramLST['param']['ASpm'] - paramLST['param']['FF'],
        't': paramLST['param']['FF'] - paramLST['param']['AIpm'],
        'D': paramLST['param']['FF'] - paramLST['param']['AIpm'] + paroiParam['Dprenard']
    })

    data['Renard'] = renard(paramLST['param']['couches'], {
        'zh': paramLST['param']['FF'],
        'zf': paramLST['param']['AIpm'],
        'zw1': paramLST['param']['EC'],
        'zw2': paramLST['param']['FF'] - 1.0,
        'i1': 1.0 - u['exacte'],
        'i2': u['exacte'],
        'gammaE': 10.0,
    })
    return False

if __name__ == "__main__":
	main()