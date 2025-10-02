# -*- coding: utf-8 -*-

def df2list(df):
    output = []
    for index, row in df.iterrows():
        newItem = dict()
        for c in df.columns:
            # print(c)
            newItem[c] = row[c]
        output.append(newItem)
    return output

def kreaResultats(folderName):
    
    import pandas as pd

    # pd.set_option('display.max_row', 10)

    output = dict()

    # =============================== ELS ================================

    output['ELS_Wall'] = pd.read_csv(folderName + "/01-KR_ELS_Wall.txt",
        names = ["iPhase", "k", "i", "j", "Z", "ry", "wx", "M", "V", "EtatG", "EtatD", 
            "phG", "phD", "pwG", "pwD", "sigG", "sigD", "paG", "paD", "pbG", "pbD", "Nvte", "poG", "poD", "pvG", "pvD", 
            "N", "fiG", "fiD", "coG", "coD", "dcG", "dcD", 
            "kaG", "kaD", "kpG", "kpD", "kacG", "kacD", "kpcG", "kpcD", "daG", "daD", "dpG", "dpD"],
        delim_whitespace=True,
        index_col = None)
    """
    1) iPhase : indice de la phase
    2) k : indice de l’écran
    3) i : numéro de l’élément
    4) j : =1 nœud supérieur / =2 nœud inférieur
    5) Z : niveau du nœud (cote)
    6) ry : rotation
    7) wx : déplacement
    8) M : moment fléchissant
    9) V : effort tranchant
    10) EtatG : état à gauche (-2=excav / -1=décoll. / 0=poussée / 1=élast. / 2=butée)
    11) EtatD : état à droite (-2=excav / -1=décoll. / 0=poussée / 1=élast. / 2=butée)
    12) phG : pression horizontale mobilisée à gauche
    13) phD : pression horizontale mobilisée à droite
    14) pwG : pression d’eau hydrostatique à gauche
    15) pwD : pression d’eau hydrostatique à droite
    16) sigG : contrainte verticale effective à gauche
    17) sigD : contrainte verticale effective à droite
    18) paG : pression de poussée à gauche
    19) paD : pression de poussée à droite
    20) pbG : pression de butée à gauche
    21) pbD : pression de butée à droite
    22) Nvte : effort de voûte
    23) poG : pression initiale à gauche
    24) poD : pression initiale à droite
    25) pvG : composante verticale de la réaction du sol à gauche
    26) pvD : composante verticale de la réaction du sol à droite
    27) N : effort axial
    28) fiG : angle de frottement à gauche
    29) fiD : angle de frottement à droite
    30) coG : cohésion à gauche
    31) coD : cohésion à droite
    32) dcG : incrément de cohésion à gauche
    33) dcD : incrément de cohésion à droite
    34) kaG : coefficient de poussée horizontal à gauche
    35) kaD : coefficient de poussée horizontal à droite
    36) kpG : coefficient de butée horizontal à gauche
    37) kpD : coefficient de butée horizontal à droite
    38) kacG : coefficient de poussée sur la cohésion à gauche
    39) kacD : coefficient de poussée sur la cohésion à droite
    40) kpcG : coefficient de butée sur la cohésion à gauche
    41) kpcD : coefficient de butée sur la cohésion à droite
    42) daG : obliquité de contrainte de poussée à gauche
    43) daD : obliquité de contrainte de poussée à droite
    44) dpG : obliquité de contrainte de butée à gauche
    45) dpD obliquité de contrainte de butée à droite
    """
    # Remove first line
    output['ELS_Wall'].drop([0], axis=0, inplace=True)
    
    # print(output['ELS_Wall'])

    # nElements = int(ELS_Wall.iloc[0]['k'])
    # print(nElements)

    # ELS_Wall = ELS_Wall[1:]
    # print(ELS_Wall.head())

    # print(ELS_Wall['iPhase'].count()/nElements)

    # print(ELS_Wall['iPhase'].max())
    # import matplotlib.pyplot as plt
    # plt.plot(ELS_Wall['M'], ELS_Wall['Z'])
    # plt.show()

    # ================================ ELU ==================================
    # - MISS : pondération (en post-traitement) des effets des actions et des résistances ;
    # - MEL : pondération (à la source) des actions et des résistances ;

    output['ELU_MISS_Wall'] = pd.read_csv(folderName + "/03-KR_ELU_MISS_Wall.txt",
        names = ["iPhase", "k", "i", "j", "Z", "Md", "Vd", "ph_k", "u_k", "pa_k", "pb_k", "pd_eff", 
            "σpv", "Nvte", "pvG", "pvD", "Nd", "fiG", "fiD", "coG", "coD", "dcG", "dcD", 
            "kaG", "kaD", "kpG", "kpD", "kacG", "kacD", "kpcG", "kpcD", "daG", "daD", "dpG", "dpD"],
        delim_whitespace=True,
        index_col = None)

    # Remove first line
    output['ELU_MISS_Wall'].drop([0], axis=0, inplace=True)

    """
    1) iPhase : indice de la phase
    2) k : indice de l’écran
    3) i : numéro de l’élément
    4) j : =1 nœud supérieur / =2 nœud inférieur
    5) Z : niveau du nœud (cote)
    6) Md : valeur de calc. du moment fléchissant
    7) Vd : valeur de calc. de l’effort tranchant
    8) ph,k(G/D) : valeur carac. de la pression horizontale mobilisée (2 colonnes)
    9) u,k(G/D) : valeur carac. de la pression d’eau (2 colonnes)
    10)pa,k(G/D) : valeur carac. de la pression effective en poussée (2 colonnes)
    11)pb,k(G/D) : valeur carac. de la pression effective en butée (2 colonnes)
    12)pd_eff : valeur de calc. de la pression différentielle effective
    13)σ’v(G/D) : valeur carac. de la contrainte verticale effective (2 colonnes)
    14)Nvte : valeur de calc. de l’effort de voûte
    15)pvG : pression verticale côté gauche
    16)pvD : pression verticale côté droit
    17)Nd : valeur de calc. de l’effort axial
    18)fiG : angle de frottement à gauche
    19)fiD : angle de frottement à droite
    20)coG : cohésion à gauche
    21)coD : cohésion à droite
    22)dcG : incrément de cohésion à gauche
    23)dcD : incrément de cohésion à droite
    24)kaG : coefficient de poussée horizontal à gauche
    25)kaD : coefficient de poussée horizontal à droite
    26)kpG : coefficient de butée horizontal à gauche
    27)kpD : coefficient de butée horizontal à droite
    28)kacG : coefficient de poussée sur la cohésion à gauche
    29)kacD : coefficient de poussée sur la cohésion à droite
    30)kpcG : coefficient de butée sur la cohésion à gauche
    31)kpcD : coefficient de butée sur la cohésion à droite
    32)daG : obliquité de contrainte de poussée à gauche
    33)daD : obliquité de contrainte de poussée à droite
    34)dpG : obliquité de contrainte de butée à gauche
    35)dpD : obliquité de contrainte de butée à droite
    """
    # nElements = int(ELU_MISS_Wall.iloc[0]['k'])
    # print(nElements)

    # ELU_MISS_Wall = ELU_MISS_Wall[1:]
    # print(ELU_MISS_Wall.head())

    

    output['ELU_MEL_D_Wall'] = pd.read_csv(folderName + "/06-KR_ELU_MEL_D_Wall.txt",
        names = ["iPhase", "k", "i", "j", "Z", "Md", "Vd", "ph_k", "u_k", "pa_k", "pb_k", "pd_eff", 
            "σpv", "Nvte", "pvG", "pvD", "Nd", "fiG", "fiD", "coG", "coD", "dcG", "dcD", 
            "kaG", "kaD", "kpG", "kpD", "kacG", "kacD", "kpcG", "kpcD", "daG", "daD", "dpG", "dpD"],
        delim_whitespace=True,
        index_col = None)

    # Remove first line
    output['ELU_MEL_D_Wall'].drop([0], axis=0, inplace=True)
    # output['ELU_MEL_D_Wall'] = df2list(output['ELU_MEL_D_Wall'])

    """
    Vérification de la contre-butée avec « l’approche D »
    L’approche D, appliquée par défaut dans K-Réa, permet de s’affranchir des hypothèses
    simplificatrices implicitement introduites dans les errements usuels, en recherchant
    rigoureusement le point de transition zn pour assurer l’équilibre global à la fois des efforts et
    des moments sur toute la hauteur de l’écran (figure ci-dessous).
    """

    output['ELU_MEL_F_Wall'] = pd.read_csv(folderName + "/05-KR_ELU_MEL_F_Wall.txt",
        names = ["iPhase", "k", "i", "j", "Z", "Md", "Vd", "ph_k", "u_k", "pa_k", "pb_k", "pd_eff", 
            "σpv", "Nvte", "pvG", "pvD", "Nd", "fiG", "fiD", "coG", "coD", "dcG", "dcD", 
            "kaG", "kaD", "kpG", "kpD", "kacG", "kacD", "kpcG", "kpcD", "daG", "daD", "dpG", "dpD"],
        delim_whitespace=True,
        index_col = None)

    # Remove first line
    output['ELU_MEL_F_Wall'].drop([0], axis=0, inplace=True)
    # output['ELU_MEL_F_Wall'] = df2list(output['ELU_MEL_F_Wall'])
    """
    Vérification de la contre-butée avec « l’approche F »
    L’approche F est une méthode simplifiée qui consiste à assimiler la contre-butée mobilisée à
    une pression uniforme appliquée sur une longueur égale à 0,2f0 de part et d’autre du point C,
    comme le montre la figure ci-dessous.
    """

    """
    Ce fichier contient les réactions dans les ancrages issus d’un calcul à l’ELS.
    Pour k=1, 7 : parcourt les types d’appuis ou ancrages
    Pour i=1, nAnc balaye le nombre d’ancrages par type
    iPhase k i Fanc
    1) iPhase : indice de la phase
    2) k : indice du type d’ancrage
    - 1 : tirant
    - 2 : buton
    - 3 : lierne
    - 4 : liaison
    - 5 : raideur en rotation
    - 6 : appui surfacique
    - 7 : dalle
    3) i : numéro de l’ancrage (s’initialise pour chaque type)
    4) Fanc : effort axial
    5) Manc : moment d’encastrement
    """
    
    # df = pd.read_csv(folderName + "/02-KR_ELS_Reactions.txt",
    #     names=["iPhase", "k", "i", "Fanc", "Manc"],
    #     delim_whitespace=True,
    #     index_col = None)
    
    # output['ELS_Reactions'] = df2list(pd.read_csv(folderName + "/02-KR_ELS_Reactions.txt",
    #     names=["iPhase", "k", "i", "Fanc", "Manc"],
    #     delim_whitespace=True,
    #     index_col = None))
    
    output['ELS_Reactions'] = pd.read_csv(folderName + "/02-KR_ELS_Reactions.txt",
        names=["iPhase", "k", "i", "Fanc", "Manc"],
        delim_whitespace=True,
        index_col = None)

    # print(output['ELS_Reactions'][0])

    # output['ELU_Reactions'] = df2list(pd.read_csv(folderName + "/04-KR_ELU_Reactions.txt",
    #     names=["iPhase", "k", "i", "Fanc", "Manc"],
    #     delim_whitespace=True,
    #     index_col = None))
    
    output['ELU_Reactions'] = pd.read_csv(folderName + "/04-KR_ELU_Reactions.txt",
        names=["iPhase", "k", "i", "Fanc", "Manc"],
        delim_whitespace=True,
        index_col = None)
    
    # print(ELU_Reactions.head())

    return output