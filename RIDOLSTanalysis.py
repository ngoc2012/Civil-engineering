# -*- coding: utf-8 -*-

    
import sys

# if len(sys.argv) < 4:
# 	print("Paramètres insuffisantes")
# 	raise SystemExit(0)

projetName = sys.argv[1]
version = sys.argv[2] + '/'
folder = "C:/Users/mnnguyen/Documents/Gcpm/users/ngoc2012/"
projetDir = folder + projetName
projetVerDir = projetDir + '/' + version
coupe = sys.argv[3]

from RIDOLSTtables import RIDOLSTtables
from RIDOLSTdonnees import RIDOLSTdonnees

donnees = RIDOLSTdonnees(projetVerDir + coupe + ".LST")
phases = RIDOLSTtables(projetVerDir + coupe + ".LST", donnees)

print(donnees['couches'])

def getCouche(niveau):
    for couche in donnees['couches']:
        if (niveau > couche['inf']) and (niveau <= couche['sup']):
            return couche
    return donnees['couches'][0]

# {'id': 1, 'nom': ' 1 - Remblais', 'sup': 0.0, 'inf': -1.3, 'PVh': 1.9, 'PVd': 0.9, 'Ka': 0.349216, 'K0': 0.5773817, 'Kp': 3.571848, 'C': 0.0, 'phi': 25.0, 'Da': 0.6666667, 'Dp': -0.6666667, 'Re': 405.8692, 'Em': 500.0, 'alpha': 0.667, 'typeSols': 1}, {'id': 2, 'nom': ' 2 - Alluvions Indifférenciées', 'sup': -1.3, 'inf': -6.1, 'PVh': 2.0, 'PVd': 1.0, 'Ka': 0.2822326, 'K0': 0.5, 'Kp': 4.94971, 'C': 0.4, 'phi': 30.0, 'Da': 0.6666667, 'Dp': -0.6666667, 'Re': 875.5469, 'Em': 890.0, 'alpha': 0.667, 'typeSols': 1}, {'id': 3, 'nom': ' 3 - Alluvions anciennes', 'sup': -6.1, 'inf': -12.0, 'PVh': 2.0, 'PVd': 1.0, 'Ka': 0.2822326, 'K0': 0.5, 'Kp': 4.94971, 'C': 0.0, 'phi': 30.0, 'Da': 0.6666667, 'Dp': -0.6666667, 'Re': 6125.521, 'Em': 2870.0, 'alpha': 0.5, 'typeSols': 1}, {'id': 4, 'nom': ' 4 - Sables Yprésien', 'sup': -12.0, 'inf': -100.0, 'PVh': 2.0, 'PVd': 1.0, 'Ka': 0.2822326, 'K0': 0.5, 'Kp': 4.94971, 'C': 0.0, 'phi': 30.0, 'Da': 0.6666667, 'Dp': -0.6666667, 'Re': 7859.628, 'Em': 3460.0, 'alpha': 0.5, 'typeSols': 2}

# {'niveau': -10.0, 'deplacement': -0.41, 'rotation': -0.38, 'M': 0.0, 'V': 0.0, 'N': 4.29, 'chargeRepartie': 0, 'sol1': {'etat': 2.0, 'pression': 11.98, 'surcharge': 0.75, 'kh': 6309.0}, 'sol2': {'etat': 2.0, 'pression': 3.35, 'surcharge': 0, 'kh': 6309.0}}

for p in phases:
    # print(p['charges'])
    for i, (niveau, value) in enumerate(p['table'].items()):
        couche = getCouche(niveau)
        print(i, niveau)
        if value['sol1']['etat'] > 0:
            next

# for niveau, value in phases[4]['table'].items():
#     # Inclinaison de la poussée sur la paroi
    
#     couche = getCouche(niveau)
#     deltaa = couche['Da']*couche['phi']
#     deltap = couche['Dp']*couche['phi']

#     qa = couche['Ka']
#     # print(niveau, couche['nom'])
#     # next
#     # da1 = 
#     # print({"niveau": niveau, "deplacement": value['deplacement'], "pression1": value['sol1']['pression'], "kh1": value['sol1']['kh'], "etat1": value['sol1']['etat']})
#     # print("")
#     print(value)
#     # +1 = POUSSEE AUGMENTEE
#     # 0 = EXCAVATION
#     # 1 = POUSSEE   
#     # 2 = ELASTIQUE 
#     # 3 = BUTEE 