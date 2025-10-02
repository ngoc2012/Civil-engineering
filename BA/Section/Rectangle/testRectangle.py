# -*- coding: utf-8 -*-

import sys
sys.path.insert(0,"C:/Users/mnnguyen/Documents/Luclak")

# from BA.verif import verif

from Charges.charge import charge
from BA.Section.Rectangle.rectangle import rectangle
from BA.bar import bar, diametre, sectionBar
from Core.Display.displayCLI import displayCLI


# """
# from BA.concept import armRectangle
# from BA.section import rectangle

# materiaux = {
#     'etat': 'FOND',
#     'arma' : {
#         'palier' : 'horizontal',    # Palier du diagramme d'acier: horizontal, incline
#         'Ea' : 200,  # module d'Young d'acier (GPa)
#     },
#     'beton' : {
#         'diagramme': 'parabole-rectangle',  # parabole-rectangle / bilineaire / rectangle / analyse-structurale
#         'fck' : 14.11*1.5,  # MPa
#         'enrobage': 7.5,
#     },
# }

# armRectangle(rectangle({
#     'largeur': 100, #cm
#     'hauteur': 72,  #cm
#     'materiaux': materiaux,
# }))
# """

materiaux = {
    'etat': 'FOND',
    'arma' : {
        'palier' : 'horizontal',    # Palier du diagramme d'acier: horizontal, incline
        'Ea' : 200,  # module d'Young d'acier (GPa)
    },
    'beton' : {
        'diagramme': 'parabole-rectangle',  # parabole-rectangle / bilineaire / rectangle / analyse-structurale
        'fck' : 14.11*1.5,  # MPa
        'enrobage': 7.5+15/2+15,
    },
}

from BA.Section.Rectangle.rectRepArma import rectRepArma
from BA.Materiaux.materiaux import BAmat
   
section = rectangle({
    'largeur' : 82,        # Largeur de la section rectangle (cm) 
    'hauteur' : 600,         # Hauteur de a section rectangle(cm)
    'materiaux' : BAmat(materiaux),
    'maille': (20, 40),
    'errExit': False,

})

section.dispo.barList = rectRepArma({
    'largeur' : 82,        # Largeur de la section rectangle (cm) 
    'hauteur' : 600,         # Hauteur de a section rectangle(cm)
    'enrobage' : materiaux['beton']['enrobage'],         # Enrobage (cm)
    'barLongInf' : [
        {
            'nBars': 2,         # Nombre des bars longitudinals (nappe inférieur)
            'diametre' : diametre(2*sectionBar(40)),    # Diametre des bars longitudinals (nappe inférieur) (mm)
            # 'diametre' : diametre(sectionBar(25)+sectionBar(25)),    # Diametre des bars longitudinals (nappe inférieur) (mm)
        },
    ],
    'barLongSup' : [
        {
            'nBars' : 2, # Nombre des bars longitudinals (nappe supérieur)
            # 'diametre' : diametre(sectionBar(25)+sectionBar(25)),    # Diametre des bars longitudinals (nappe supérieur) (mm)
            'diametre' : diametre(2*sectionBar(40)),    # Diametre des bars longitudinals (nappe supérieur) (mm)
        },
    ],
    'barLongRep' : [
        {   'bar': {
                'nBars' : 2, # Nombre des bars longitudinals (nappe supérieur)
                # 'diametre' : diametre(sectionBar(25)+sectionBar(25)),    # Diametre des bars longitudinals (nappe supérieur) (mm)
                'diametre' : diametre(2*sectionBar(40)),    # Diametre des bars longitudinals (nappe supérieur) (mm)
            },
            'repetition': 30,
        },
    ],
    'barTrans' : {
        'nBars' : 2,        # Nombre des bars longitudinals (nappe supérieur)
        'diametre' : 12.0,    # Diametre des bars longitudinals (nappe supérieur) (mm)
        'espacement' : 25,  # Espacement des bars transversaux (cm)
    },
})

dispList = [
    {
        'intro':    'Caractéristique de la section :',
        'type':     'line',
        'list': [
            {'attr': 'largeur', 'round': None, 'scale': 1, 'unite': True, 'legend': True},
            {'attr': 'hauteur', 'round': None, 'scale': 1, 'unite': True, 'legend': True},
            ],
    },
    {
        'intro':    'Caractéristique du béton :',
        'type':     'line',
        'list': [
            {'attr': 'materiaux.beton.Eb', 'round': 3, 'unite': True, 'scale': 1, 'legend': True},
            {'attr': 'materiaux.beton.fck', 'round': 3, 'unite': True, 'scale': 1, 'legend': True},
            ],
    }, 
    {
        'intro':    'Caractéristique des armatures :',
        'type':     'line',
        'list': [
            {'attr': 'materiaux.arma.Ea', 'round': None, 'scale': 1, 'unite': True, 'legend': True},
            ],
    },
    {
        'intro':    'Disposition des armatures :',
        'type':     'table',
         # 1: parentAttr.attr[i], 2: parentAttr[i].attr
        'list': [
            {'attr': 'dispo.barList.start.x', 'level': 3, 'round': 2, 'width': 10, 'scale': 100, 'unite': True, 'legend': True},
            {'attr': 'dispo.barList.start.y', 'level': 3, 'round': 2, 'width': 10, 'scale': 100, 'unite': True, 'legend': True},
            {'attr': 'dispo.barList.section', 'level': 2, 'round': 2, 'width': 10, 'scale': 1.0, 'unite': True, 'legend': True},
            {'attr': 'dispo.barList.fa', 'level': 2, 'round': 2, 'width': 10, 'scale': 1, 'unite': True, 'legend': True},
            ],
    }
    
]    #section, arma, results

from BA.Section.verif import verif

out = verif(section, charge({
    'etat': "FOND",     # Etats limites: "QP", "CARA", "FOND", "ACC"
    'approche': "COMP", # "COMP", "TRACTION"
    'Mx' : 1.4*80000.0, # "kNm"
	'My' : 0.0,         # "kNm"
	'N' : 0.0,        # "kN"
}))

# print(section.largeur)
displayCLI(section, dispList)
displayCLI(out, [
    {
        'intro':    'Résultats :',
        'type':     'line',
        'list': [
            {'attr': 'eaMin', 'round': 2, 'unite': True, 'scale': 1, 'legend': True},
            {'attr': 'ebMax', 'round': 2, 'unite': True, 'scale': 1, 'legend': True},
            {'attr': 'faMin', 'round': 2, 'unite': True, 'scale': 1, 'legend': True},
            {'attr': 'faMax', 'round': 2, 'unite': True, 'scale': 1, 'legend': True},
            {'attr': 'fbMax', 'round': 2, 'unite': True, 'scale': 1, 'legend': True},
            ],
    }, 
])


# out = verif(section, charge({
#     'etat': "CARA",     # Etats limites: "QP", "CARA", "FOND", "ACC"
#     'approche': "COMP", # "COMP", "TRACTION"
#     'Mx' : 6200.0,      # "kNm"
# 	'My' : 0.0,         # "kNm"
# 	'N' : 700.0,          # "kN"
# }),1000)

# display(section, dispList)
# display(out, [
#     {
#         'intro':    'Résultats :',
#         'type':     'line',
#         'list': [
#             {'attr': 'eaMin', 'round': 2, 'unite': True, 'scale': 1, 'legend': True},
#             {'attr': 'ebMax', 'round': 2, 'unite': True, 'scale': 1, 'legend': True},
#             {'attr': 'faMin', 'round': 2, 'unite': True, 'scale': 1, 'legend': True},
#             {'attr': 'faMax', 'round': 2, 'unite': True, 'scale': 1, 'legend': True},
#             {'attr': 'fbMax', 'round': 2, 'unite': True, 'scale': 1, 'legend': True},
#             ],
#     }, 
# ])


# from BA.arma import armRectangle

# materiaux = {
#     'arma' : {
#         'palier' : 'horizontal',    # Palier du diagramme d'acier: horizontal, incline
#         'Ea' :  200.0,              # module d'Young d'acier (GPa)
#         'sa':   500.0,              # (MPa)
#     },
#     'beton' : {
#         'diagramme': 'parabole-rectangle',  # parabole-rectangle / bilineaire / rectangle / analyse-structurale
#         'Eb' :  200.0/15.0,         # module d'Young d'acier (GPa)
#         'fck' : 14.11*1.5,          # MPa
#         'enrobage': 7.5,
#     },
# }

# armRectangle(rectangle({
#     'hauteur': 52,      # Hauteur de a section rectangle(cm)
#     'largeur': 100,     # Largeur de la section rectangle (cm) 
#     'materiaux': materiaux,
# }), charge({
#     'etat': "FOND",     # Etats limites: "QP", "CARA", "FOND", "ACC"
#     'Mx' : 700.0,       # "kNm"
# 	'My' : 0.0,         # "kNm"
# 	'N' : 0.0,          # "kN"
# }), 2.0)

# armRectangle(rectangle({
#     'hauteur': 52,      # Hauteur de a section rectangle(cm)
#     'largeur': 100,     # Largeur de la section rectangle (cm) 
#     'materiaux': materiaux,
# }), charge({
#     'etat': "CARA",     # Etats limites: "QP", "CARA", "FOND", "ACC"
#     'Mx' : 20000.0,      # "kNm"
# 	'My' : 0.0,         # "kNm"
# 	'N' : 0.0,          # "kN"
# }), 2.0)

# from Core.display import display
# from Input.IsleAdamFolder.sectionTaval_1 import sectionTaval_1
# from Input.IsleAdamFolder.sectionAmont import sectionAmont
# from BA.Section.verif import verif
# from Charges.charge import charge

# out = verif(sectionAmont, charge({
# 	'etat': "FOND",                 # Etats limites: "QP", "CARA", "FOND", "ACC"
# 	'approche': "COMP",             # "COMP", "TRACTION"
# 	'Mx' : -1764.14*1.35,	        # "kNm"
# 	'My' : 0.0,                     # "kNm"
# 	'N' : 0.0,                      # "kN"
# }))

# out = verif(sectionAmont, charge({
# 	'etat': "CARA",                 # Etats limites: "QP", "CARA", "FOND", "ACC"
# 	'approche': "COMP",             # "COMP", "TRACTION"
# 	'Mx' : -1764.14,    	        # "kNm"
# 	'My' : 0.0,                     # "kNm"
# 	'N' : 0.0,                      # "kN"
# }))

# out = verif(sectionTaval_1, charge({
# 	'etat': "FOND",                 # Etats limites: "QP", "CARA", "FOND", "ACC"
# 	'approche': "COMP",             # "COMP", "TRACTION"
# 	'Mx' : -1926.62*1.35,	        # "kNm"
# 	'My' : 0.0,                     # "kNm"
# 	'N' : 0.0,                      # "kN"
# }))

# out = verif(sectionTaval_1, charge({
# 	'etat': "CARA",                 # Etats limites: "QP", "CARA", "FOND", "ACC"
# 	'approche': "COMP",             # "COMP", "TRACTION"
# 	'Mx' : -1926.62,    	        # "kNm"
# 	'My' : 0.0,                     # "kNm"
# 	'N' : 0.0,                      # "kN"
# }))

# display(sectionTaval_1, [
#     {
#         'intro':    'Caractéristique de la section :',
#         'type':     'line',
#         'list': [
#             {'attr': 'largeur', 'round': None, 'scale': 1, 'unite': True, 'legend': True},
#             {'attr': 'hauteur', 'round': None, 'scale': 1, 'unite': True, 'legend': True},
#             {'attr': 'influence', 'round': None, 'scale': 1, 'unite': True, 'legend': True},
#             ],
#     },
#     {
#         'intro':    'Caractéristique du béton :',
#         'type':     'line',
#         'list': [
#             {'attr': 'materiaux.beton.Eb', 'round': 3, 'unite': True, 'scale': 1, 'legend': True},
#             {'attr': 'materiaux.beton.fck', 'round': 3, 'unite': True, 'scale': 1, 'legend': True},
#             ],
#     }, 
#     {
#         'intro':    'Caractéristique des armatures :',
#         'type':     'line',
#         'list': [
#             {'attr': 'materiaux.arma.Ea', 'round': None, 'scale': 1, 'unite': True, 'legend': True},
#             ],
#     },
    
#     {
#         'intro':    'Charges :',
#         'type':     'line',
#         'list': [
#             {'attr': 'charge.etat', 'round': None, 'scale': 1, 'unite': True, 'legend': True},
#             {'attr': 'charge.Mx', 'round': None, 'scale': 1, 'unite': True, 'legend': True},
#             {'attr': 'charge.My', 'round': None, 'scale': 1, 'unite': True, 'legend': True},
#             {'attr': 'charge.N', 'round': None, 'scale': 1, 'unite': True, 'legend': True},
#             ],
#     },
# ])

# display(out, [
#     {
#         'intro':    'Disposition des armatures :',
#         'type':     'table',
#          # 1: parentAttr.attr[i], 2: parentAttr[i].attr
#         'list': [
#             {'attr': 'Xa', 'level': 1, 'round': 2, 'width': 10, 'scale': 100, 'unite': True, 'legend': True},
#             {'attr': 'Ya', 'level': 1, 'round': 2, 'width': 10, 'scale': 100, 'unite': True, 'legend': True},
#             {'attr': 'Sa', 'level': 1, 'round': 2, 'width': 10, 'scale': 10000, 'unite': True, 'legend': True},
#             {'attr': 'fa', 'level': 1, 'round': 2, 'width': 10, 'scale': 1, 'unite': True, 'legend': True},
#             ],
#     },
#     {
#         'intro':    'Résultats :',
#         'type':     'line',
#         'list': [
#             {'attr': 'eaMin', 'round': 2, 'unite': True, 'scale': 1, 'legend': True},
#             {'attr': 'ebMax', 'round': 2, 'unite': True, 'scale': 1, 'legend': True},
#             {'attr': 'faMin', 'round': 2, 'unite': True, 'scale': 1, 'legend': True},
#             {'attr': 'faMax', 'round': 2, 'unite': True, 'scale': 1, 'legend': True},
#             {'attr': 'fbMax', 'round': 2, 'unite': True, 'scale': 1, 'legend': True},
#             ],
#     }, 
# ])