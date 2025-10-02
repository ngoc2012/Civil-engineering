# -*- coding: utf-8 -*-

def boulance(couches, param):
    # Vérification au Renard solide conformément à l'article 15.3 de NF P 94-282

    output = param

    # Tableau A.4.1 (A1)
    gammaGsup = 1.35    # Action permanente défavorable
    gammaGinf = 0.9    # Action permanente favorable
    gammaQsup = 1.50    # Action variable défavorable
    gammaQinf = 1.00    # Action variable favorable

    output['H'] = param['zw1'] - param['zw2']
    output['qdst'] = param['gammaE']*param['u']*output['H']*gammaQsup
    output['sv2k'] = 0.0
    output['couches'] = []
    for couche in couches:
        output['couches'].append({
            'couche': couche['nom'],
            'sup': couche['sup'],
            'PVd': couche['PVd'],
            'h': max(min(param['zh'], couche['sup']) - max(param['zf'], couche['inf']), 0.0),
            'sv2k': max(min(param['zh'], couche['sup']) - max(param['zf'], couche['inf']), 0.0)*couche['PVd']
        })
        output['sv2k'] += max(min(param['zh'], couche['sup']) - max(param['zf'], couche['inf']), 0.0)*couche['PVd']

    output['taux'] = output['qdst']/(output['sv2k']*gammaGinf)

    for i in range(len(output['couches'])):
        for key in output['couches'][0].keys():
            if key not in ['couche']:
                output['couches'][i][key] = round(output['couches'][i][key]*100.0)/100.0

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

    print()
    data['Renard'] = boulance(paramLST['param']['couches'], {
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