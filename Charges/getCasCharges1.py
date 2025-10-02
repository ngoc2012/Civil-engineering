# -*- coding: utf-8 -*-

# Trouver les cas de charges les plus défavorables à partir des combinaisons trouvées
# dans le ficher des combinaisons "combi.csv"
def getCasCharges(param):
    
    # import csv
    # with open(param['folder'] + "/" + param['output'], newline='') as csvfile:
    #     data = list(csv.reader(csvfile))

    # typeCharge = []
    # gamma_max = []
    # gamma_min = []
    # psi0 = []
    # psi1 = []
    # psi2 = []

    # import pandas as pd

    # loiCombi = pd.read_csv(param['folder'] + "/" + param['loiCombi'])

    # # # ID = loiCombi['ID'].tolist()
    # # # label = loiCombi['label'].tolist()
    # # typeCharge = loiCombi['typeCharge'].tolist()
    # # # sens = loiCombi['sens'].tolist()
    # # gamma_max = loiCombi['gamma_max'].tolist()
    # # gamma_min = loiCombi['gamma_min'].tolist()
    # # psi0 = loiCombi['psi0'].tolist()
    # # psi1 = loiCombi['psi1'].tolist()
    # # psi2 = loiCombi['psi2'].tolist()

    # # ID = loiCombi['Id'].tolist()
    # # label = [int(i) for i in loiCombi['Label'].tolist()]
    # typeCharge = loiCombi['Type'].tolist()
    # # sens = loiCombi['Sens'].tolist()
    # gamma_max = [float(i) for i in loiCombi['gammaMax'].tolist()]
    # gamma_min = [float(i) for i in loiCombi['gammaMin'].tolist()]
    # psi0 = [float(i) for i in loiCombi['psi0'].tolist()]
    # psi1 = [float(i) for i in loiCombi['psi1'].tolist()]
    # psi2 = [float(i) for i in loiCombi['psi2'].tolist()]

    from readCsv import readCsvList
    loiCombi = readCsvList(param['folder'] + "/" + param['loiCombi'], startLine=1)

    # from readCsv import readCsvList
    # loiCombi = readCsvList(param['folder'] + "/" + param['loiCombi'], startLine=2)
    # typeCharge = [c['Type'] for c in loiCombi]
    # gamma_max = [c['gammaMax'] for c in loiCombi]
    # gamma_min = [c['gammaMin'] for c in loiCombi]
    # psi0 = [c['psi0'] for c in loiCombi]
    # psi1 = [c['psi1'] for c in loiCombi]
    # psi2 = [c['psi2'] for c in loiCombi]

    # import csv

    # combiList_G_Q = []
    # combiList_G_ACC_Q = []

    # with open(param['folder'] + "/" + param['combi'], newline='') as csvfile:
    #     spamreader = csv.reader(csvfile, delimiter=',', quotechar='|')
    #     for row in spamreader:
    #         if row[0] == "combiList_G_Q":
    #             combiList_G_Q.append(list(map(int, row[1:])))
    #         elif row[0] == "combiList_G_ACC_Q":
    #             combiList_G_ACC_Q.append(list(map(int, row[1:])))
    #         # elif row[0] == "typeCharge":
    #         #     typeCharge = row[1:]
    #         # elif row[0] == "gamma_max":
    #         #     gamma_max = (list(map(float, row[1:])))
    #         # elif row[0] == "gamma_min":
    #         #     gamma_min = (list(map(float, row[1:])))
    #         # elif row[0] == "psi0":
    #         #     psi0 = (list(map(float, row[1:])))
    #         # elif row[0] == "psi1":
    #         #     psi1 = (list(map(float, row[1:])))
    #         # elif row[0] == "psi2":
    #         #     psi2 = (list(map(float, row[1:])))
    
    combiG_Q = []
    combiG_Q_ACC = []
    with open(param['folder'] + "/" + param['combi'], encoding='utf-8') as f:
        for line in f:
            line0 = line[:(len(line)-1)].split(',') ##?
            if line0[0] == "combiG_Q":
                combiG_Q.append([int(s) for s in line0[1:]])
            elif line0[0] == "combiG_Q_ACC":
                combiG_Q_ACC.append([int(s) for s in line0[1:]])

    # ==============================================================================
    # ++++++++++++++++++++++++++ CAS DE CHARGES +++++++++++++++++++++++++++
    # import pandas as pd
    ddc = readCsvList(param['folder'] + "/" + param['charges'], startLine=3)
    for c in ddc:
        pp = ['Mx', 'My', 'Mz', 'Fx', 'Fy', 'N']
        for p in pp:
            if not ((type(c[p]) is float) | (type(c[p]) is int)):
                print("Error dans la liste des charges, paramètre " + p + " de l'appui " + c['Appui'] + " n'est pas un chiffre")
                raise SystemExit(0)

    nom_liste = list(set([d['Appui'] for d in ddc]))
    print("Nombre de pieux total : {}".format(len(nom_liste))) 

    etat_liste = ['FOND', 'CARA', 'QP', 'ACC']

    chargesListe = []
    for nP in range(len(nom_liste)):

        print("Combinaison pieu : {}".format(nom_liste[nP]))
        ddc0 =  [d for d in ddc if d['Appui'] == nom_liste[nP]]
        
        # Fx_liste = dict()
        # Mx_liste = dict()
        # N_liste = dict()

        # if param['extreme']:
        #     cas_charges = dict()
        #     for cas in param['casListe']:
        #         cas_charges[cas] = dict()
        #         for etat in etat_liste:
        #             if cas in ["maxNmaxFx", "maxFxmaxN"]:
        #                 cas_charges[cas][etat] = { "Mx": 0.0,  "My": 0.0,  "Mz": 0.0,  "Fx": 0.0, "Fy": 0.0,  "N": 0.0,  
        #                 "etat": 'FOND' if (etat in ['FOND-MAX', 'FOND-MIN']) else etat, "approche": "COMP", "pos": {"z": ddc0[0]['z']}}
        #             else:
        #                 cas_charges[cas][etat] = { "Mx": 0.0,  "My": 0.0,  "Mz": 0.0,  "Fx": 0.0, "Fy": 0.0,  "N": 0.0,  
        #                 "etat": 'FOND' if (etat in ['FOND-MAX', 'FOND-MIN']) else etat, "approche": "TRAC", "pos": {"z": ddc0[0]['z']}}
                
        #         cas_charges[cas][etat]['combi'] = []
        
        for comb in combiList_G_Q:
            combTxt = ''.join([str(i+1)+"|" for i in comb])
            # Position de la surcharge dominante dans la liste
            liste_G = [i for i in comb if typeCharge[i] == 'G']
            liste_Q = [i for i in comb if typeCharge[i] == 'Q']

            # FOND: gamma*G + gamma*Q<1> + gamma*psi0*Q<i>
            gamma_max_liste = [gamma_max[i] for i in liste_G] + [gamma_max[i] for i in liste_Q]
            gamma_min_liste = [gamma_min[i] for i in liste_G] + [gamma_min[i] for i in liste_Q]

            # CARA: G + Q<1> + psi0*Q<i>
            psi0_liste_G = [psi0[i] for i in liste_G]
            psi0_liste_Q = [psi0[i] for i in liste_Q]
            if len(psi0_liste_Q) > 0:
                psi0_liste_Q[0] = 1.0
            psi0_liste = psi0_liste_G + psi0_liste_Q

            # FREQ: G + psi1<1>*Q<1> + psi2*Q<i>
            psi1_liste_G = [psi2[i] for i in liste_G]
            psi1_liste_Q = [psi2[i] for i in liste_Q]
            if len(psi1_liste_Q) > 0:
                psi1_liste_Q[0] = psi1[liste_Q[0]]
            psi1_liste = psi1_liste_G + psi1_liste_Q
            
            # QP : G + psi2*Q<i>
            psi2_liste_G = [1.0 for i in liste_G]
            psi2_liste_Q = [psi2[i] for i in liste_Q]
            psi2_liste = psi2_liste_G + psi2_liste_Q

            Fx = [ddc0[i]['Fx'] for i in (liste_G + liste_Q)]
            Fy = [ddc0[i]['Fy'] for i in (liste_G + liste_Q)]
            Mx = [ddc0[i]['Mx'] for i in (liste_G + liste_Q)]
            My = [ddc0[i]['My'] for i in (liste_G + liste_Q)]
            N = [ddc0[i]['N'] for i in (liste_G + liste_Q)]
            
            # FOND: gamma*G + gamma*Q<1> + gamma*psi0*Q<i>
            # CARA: G + Q<1> + psi0*Q<i>
            # FREQ: G + psi1<1>*Q<1> + psi2*Q<i>
            # QP : G + psi2*Q<i>

            Fx_liste['FOND-MAX'] = pow(pow(sum(map(lambda Xi, Yi, Zi: Xi * Yi * Zi, gamma_max_liste, psi0_liste, Fx)), 2) + pow(sum(map(lambda Xi, Yi, Zi: Xi * Yi * Zi, gamma_max_liste, psi0_liste, Fy)), 2), 0.5)
            Mx_liste['FOND-MAX'] = pow(pow(sum(map(lambda Xi, Yi, Zi: Xi * Yi * Zi, gamma_max_liste, psi0_liste, Mx)), 2) + pow(sum(map(lambda Xi, Yi, Zi: Xi * Yi * Zi, gamma_max_liste, psi0_liste, My)), 2), 0.5)
            N_liste['FOND-MAX'] = sum(map(lambda Xi, Yi, Zi: Xi * Yi * Zi, gamma_max_liste, psi0_liste, N))

            Fx_liste['FOND-MIN'] = pow(pow(sum(map(lambda Xi, Yi, Zi: Xi * Yi * Zi, gamma_min_liste, psi0_liste, Fx)), 2) + pow(sum(map(lambda Xi, Yi, Zi: Xi * Yi * Zi, gamma_min_liste, psi0_liste, Fy)), 2), 0.5)
            Mx_liste['FOND-MIN'] = pow(pow(sum(map(lambda Xi, Yi, Zi: Xi * Yi * Zi, gamma_min_liste, psi0_liste, Mx)), 2) + pow(sum(map(lambda Xi, Yi, Zi: Xi * Yi * Zi, gamma_min_liste, psi0_liste, My)), 2), 0.5)
            N_liste['FOND-MIN'] = sum(map(lambda Xi, Yi, Zi: Xi * Yi * Zi, gamma_min_liste, psi0_liste, N))

            Fx_liste['CARA'] = pow(pow(sum(map(lambda Xi, Yi: Xi * Yi, psi0_liste, Fx)), 2) + pow(sum(map(lambda Xi, Yi: Xi * Yi, psi0_liste, Fy)), 2), 0.5)
            Mx_liste['CARA'] = pow(pow(sum(map(lambda Xi, Yi: Xi * Yi, psi0_liste, Mx)), 2) + pow(sum(map(lambda Xi, Yi: Xi * Yi, psi0_liste, My)), 2), 0.5) 
            N_liste['CARA'] = sum(map(lambda Xi, Yi: Xi * Yi, psi0_liste, N))

            Fx_liste['QP'] = pow(pow(sum(map(lambda Xi, Yi: Xi * Yi, psi2_liste, Fx)), 2) + pow(sum(map(lambda Xi, Yi: Xi * Yi, psi2_liste, Fy)), 2), 0.5)
            Mx_liste['QP'] = pow(pow(sum(map(lambda Xi, Yi: Xi * Yi, psi0_liste, Mx)), 2) + pow(sum(map(lambda Xi, Yi: Xi * Yi, psi0_liste, My)), 2), 0.5) 
            N_liste['QP'] = sum(map(lambda Xi, Yi: Xi * Yi, psi2_liste, N))
            
            # if param['extreme']:
            #     for etat in ['FOND-MAX', 'FOND-MIN', 'CARA', 'QP']:
            #         if "maxNmaxFx" in cas_charges.keys():
            #             if N_liste[etat] > cas_charges['maxNmaxFx'][etat]['N']:
            #                 cas_charges['maxNmaxFx'][etat]['N'] = N_liste[etat]
            #                 cas_charges['maxNmaxFx'][etat]['Fx'] = Fx_liste[etat]
            #                 cas_charges['maxNmaxFx'][etat]['Mx'] = Mx_liste[etat]
            #                 cas_charges['maxNmaxFx'][etat]['combi'] = combTxt
            #             elif N_liste[etat] == cas_charges['maxNmaxFx'][etat]['N']:
            #                 if Fx_liste[etat] > cas_charges['maxNmaxFx'][etat]['Fx']:
            #                     cas_charges['maxNmaxFx'][etat]['N'] = N_liste[etat]
            #                     cas_charges['maxNmaxFx'][etat]['Fx'] = Fx_liste[etat]
            #                     cas_charges['maxNmaxFx'][etat]['Mx'] = Mx_liste[etat]
            #                     cas_charges['maxNmaxFx'][etat]['combi'] = combTxt
                    
            #         if "minNmaxFx" in cas_charges.keys():
            #             if N_liste[etat] < cas_charges['minNmaxFx'][etat]['N']:
            #                 cas_charges['minNmaxFx'][etat]['N'] = N_liste[etat]
            #                 cas_charges['minNmaxFx'][etat]['Fx'] = Fx_liste[etat]
            #                 cas_charges['minNmaxFx'][etat]['Mx'] = Mx_liste[etat]
            #                 cas_charges['minNmaxFx'][etat]['combi'] = combTxt
            #             elif N_liste[etat] == cas_charges['minNmaxFx'][etat]['N']:
            #                 if Fx_liste[etat] > cas_charges['minNmaxFx'][etat]['Fx']:
            #                     cas_charges['minNmaxFx'][etat]['N'] = N_liste[etat]
            #                     cas_charges['minNmaxFx'][etat]['Fx'] = Fx_liste[etat]
            #                     cas_charges['minNmaxFx'][etat]['Mx'] = Mx_liste[etat]
            #                     cas_charges['minNmaxFx'][etat]['combi'] = combTxt

            #         if "maxFxmaxN" in cas_charges.keys():
            #             if Fx_liste[etat] > cas_charges['maxFxmaxN'][etat]['Fx']:
            #                     cas_charges['maxFxmaxN'][etat]['N'] = N_liste[etat]
            #                     cas_charges['maxFxmaxN'][etat]['Fx'] = Fx_liste[etat]
            #                     cas_charges['maxFxmaxN'][etat]['Mx'] = Mx_liste[etat]
            #                     cas_charges['maxFxmaxN'][etat]['combi'] = combTxt
            #             elif Fx_liste[etat] == cas_charges['maxFxmaxN'][etat]['Fx']:
            #                 if N_liste[etat] > cas_charges['maxFxmaxN'][etat]['N']:
            #                     cas_charges['maxFxmaxN'][etat]['N'] = N_liste[etat]
            #                     cas_charges['maxFxmaxN'][etat]['Fx'] = Fx_liste[etat]
            #                     cas_charges['maxFxmaxN'][etat]['Mx'] = Mx_liste[etat]
            #                     cas_charges['maxFxmaxN'][etat]['combi'] = combTxt
                    
            #         if "maxFxminN" in cas_charges.keys():
            #             if Fx_liste[etat] > cas_charges['maxFxminN'][etat]['Fx']:
            #                 cas_charges['maxFxminN'][etat]['N'] = N_liste[etat]
            #                 cas_charges['maxFxminN'][etat]['Fx'] = Fx_liste[etat]
            #                 cas_charges['maxFxminN'][etat]['Mx'] = Mx_liste[etat]
            #                 cas_charges['maxFxminN'][etat]['combi'] = combTxt
            #             elif Fx_liste[etat] == cas_charges['maxFxmaxN'][etat]['Fx']:
            #                 if N_liste[etat] < cas_charges['maxFxminN'][etat]['N']:
            #                     cas_charges['maxFxminN'][etat]['N'] = N_liste[etat]
            #                     cas_charges['maxFxminN'][etat]['Fx'] = Fx_liste[etat]
            #                     cas_charges['maxFxminN'][etat]['Mx'] = Mx_liste[etat]
            #                     cas_charges['maxFxminN'][etat]['combi'] = combTxt
                    
            #         if len(set(["maxMxmaxN", "maxMxminN"]) & set(param['casListe'])) > 0:
            #             if "maxMxmaxN" in cas_charges.keys():
            #                 if Mx_liste[etat] > cas_charges['maxMxmaxN'][etat]['Mx']:
            #                         cas_charges['maxMxmaxN'][etat]['N'] = N_liste[etat]
            #                         cas_charges['maxMxmaxN'][etat]['Fx'] = Fx_liste[etat]
            #                         cas_charges['maxMxmaxN'][etat]['Mx'] = Mx_liste[etat]
            #                         cas_charges['maxMxmaxN'][etat]['combi'] = combTxt
            #                 elif Mx_liste[etat] == cas_charges['maxMxmaxN'][etat]['Mx']:
            #                     if N_liste[etat] > cas_charges['maxMxmaxN'][etat]['N']:
            #                         cas_charges['maxMxmaxN'][etat]['N'] = N_liste[etat]
            #                         cas_charges['maxMxmaxN'][etat]['Fx'] = Fx_liste[etat]
            #                         cas_charges['maxMxmaxN'][etat]['Mx'] = Mx_liste[etat]
            #                         cas_charges['maxMxmaxN'][etat]['combi'] = combTxt
                        
            #             if "maxMxminN" in cas_charges.keys():
            #                 if Mx_liste[etat] > cas_charges['maxMxminN'][etat]['Mx']:
            #                     cas_charges['maxMxminN'][etat]['N'] = N_liste[etat]
            #                     cas_charges['maxMxminN'][etat]['Fx'] = Fx_liste[etat]
            #                     cas_charges['maxMxminN'][etat]['Mx'] = Mx_liste[etat]
            #                     cas_charges['maxMxminN'][etat]['combi'] = combTxt
            #                 elif Mx_liste[etat] == cas_charges['maxMxmaxN'][etat]['Mx']:
            #                     if N_liste[etat] < cas_charges['maxMxminN'][etat]['N']:
            #                         cas_charges['maxMxminN'][etat]['N'] = N_liste[etat]
            #                         cas_charges['maxMxminN'][etat]['Fx'] = Fx_liste[etat]
            #                         cas_charges['maxMxminN'][etat]['Mx'] = Mx_liste[etat]
            #                         cas_charges['maxMxminN'][etat]['combi'] = combTxt
            # else:
            #     for etat in ['FOND-MAX', 'FOND-MIN', 'CARA', 'QP']:
            #         # chargesListeFinale0.append({"Appui": nom_liste[nP], "Mx": 0.0,  "My": 0.0,  "Mz": 0.0,  "Fx": Fx_liste[etat], "Fy": 0.0,  "N": N_liste[etat],  
            #         #     "etat": 'FOND' if (etat in ['FOND-MAX', 'FOND-MIN']) else etat, "approche": "COMP", "pos": {"z": 0.0}, 'combi': comb})
            #         chargesListeFinale0.append({"Appui": nom_liste[nP], "Mx": Mx_liste[etat],  "My": 0.0,  "Mz": 0.0,  "Fx": Fx_liste[etat], "Fy": 0.0,  "N": N_liste[etat],  
            #             "etat": etat, "approche": "COMP", "pos": {"z": ddc0[0]['z']}, 'combi': combTxt})

        # ======================================================================================================
        # Cas sismique positif gamma_max = 1.0
        for comb in combiList_G_ACC_Q:

            combTxt = ''.join([str(i+1)+"|" for i in comb])

            # Position de la surcharge dominante dans la liste
            # liste_Q = [i for i in comb if typeCharge[i] == 'Q']
            # nQ1 = liste_Q[0]

            # psi1_liste = [psi2[i] for i in comb]
            # # psi1_liste[nQ1] = psi1[nQ1]
            # psi1_liste[0] = psi1[nQ1]

            liste_G = [i for i in comb if typeCharge[i] in ['G', 'ACC']]
            liste_Q = [i for i in comb if typeCharge[i] == 'Q']

            psi2_liste = [1.0 for i in liste_G] + [psi2[i] for i in liste_Q]
            
            Fx = [ddc0[i]['Fx'] for i in (liste_G + liste_Q)]
            Fy = [ddc0[i]['Fy'] for i in (liste_G + liste_Q)]
            N = [ddc0[i]['N'] for i in (liste_G + liste_Q)]
            Mx = [ddc0[i]['Mx'] for i in (liste_G + liste_Q)]
            My = [ddc0[i]['My'] for i in (liste_G + liste_Q)]
            N = [ddc0[i]['N'] for i in (liste_G + liste_Q)]

            # ACC: G + ACC + psi1<1>*Q<1> + psi2*Q<i>
            # a faire

            # ACC, SISM: G + ACC + psi2*Q<i>
            Fx_liste['ACC'] = pow(pow(sum(map(lambda Xi, Yi: Xi * Yi, psi2_liste, Fx)), 2) + pow(sum(map(lambda Xi, Yi: Xi * Yi, psi2_liste, Fy)), 2), 0.5)
            Mx_liste['ACC'] = pow(pow(sum(map(lambda Xi, Yi: Xi * Yi, psi2_liste, Mx)), 2) + pow(sum(map(lambda Xi, Yi: Xi * Yi, psi2_liste, My)), 2), 0.5)
            N_liste['ACC'] = sum(map(lambda Xi, Yi: Xi * Yi, psi2_liste, N))

            # cas_liste = ["maxNmaxFx", "minNmaxFx", "maxFxmaxN", "maxFxminN"]

            if param['extreme']:
                for etat in ['ACC']:
                    if "maxNmaxFx" in cas_charges.keys():
                        if N_liste[etat] > cas_charges['maxNmaxFx'][etat]['N']:
                            cas_charges['maxNmaxFx'][etat]['N'] = N_liste[etat]
                            cas_charges['maxNmaxFx'][etat]['Fx'] = Fx_liste[etat]
                            cas_charges['maxNmaxFx'][etat]['Mx'] = Mx_liste[etat]
                            cas_charges['maxNmaxFx'][etat]['combi'] = combTxt
                        elif N_liste[etat] == cas_charges['maxNmaxFx'][etat]['N']:
                            if Fx_liste[etat] > cas_charges['maxNmaxFx'][etat]['Fx']:
                                cas_charges['maxNmaxFx'][etat]['N'] = N_liste[etat]
                                cas_charges['maxNmaxFx'][etat]['Fx'] = Fx_liste[etat]
                                cas_charges['maxNmaxFx'][etat]['Mx'] = Mx_liste[etat]
                                cas_charges['maxNmaxFx'][etat]['combi'] = combTxt
                    
                    if "minNmaxFx" in cas_charges.keys():
                        if N_liste[etat] < cas_charges['minNmaxFx'][etat]['N']:
                            cas_charges['minNmaxFx'][etat]['N'] = N_liste[etat]
                            cas_charges['minNmaxFx'][etat]['Fx'] = Fx_liste[etat]
                            cas_charges['minNmaxFx'][etat]['Mx'] = Mx_liste[etat]
                            cas_charges['minNmaxFx'][etat]['combi'] = combTxt
                        elif N_liste[etat] == cas_charges['minNmaxFx'][etat]['N']:
                            if Fx_liste[etat] > cas_charges['minNmaxFx'][etat]['Fx']:
                                cas_charges['minNmaxFx'][etat]['N'] = N_liste[etat]
                                cas_charges['minNmaxFx'][etat]['Fx'] = Fx_liste[etat]
                                cas_charges['minNmaxFx'][etat]['Mx'] = Mx_liste[etat]
                                cas_charges['minNmaxFx'][etat]['combi'] = combTxt

                    if "maxFxmaxN" in cas_charges.keys():
                        if Fx_liste[etat] > cas_charges['maxFxmaxN'][etat]['Fx']:
                                cas_charges['maxFxmaxN'][etat]['N'] = N_liste[etat]
                                cas_charges['maxFxmaxN'][etat]['Fx'] = Fx_liste[etat]
                                cas_charges['maxFxmaxN'][etat]['Mx'] = Mx_liste[etat]
                                cas_charges['maxFxmaxN'][etat]['combi'] = combTxt
                        elif Fx_liste[etat] == cas_charges['maxFxmaxN'][etat]['Fx']:
                            if N_liste[etat] > cas_charges['maxFxmaxN'][etat]['N']:
                                cas_charges['maxFxmaxN'][etat]['N'] = N_liste[etat]
                                cas_charges['maxFxmaxN'][etat]['Fx'] = Fx_liste[etat]
                                cas_charges['maxFxmaxN'][etat]['Mx'] = Mx_liste[etat]
                                cas_charges['maxFxmaxN'][etat]['combi'] = combTxt
                    
                    if "maxFxminN" in cas_charges.keys():
                        if Fx_liste[etat] > cas_charges['maxFxminN'][etat]['Fx']:
                            cas_charges['maxFxminN'][etat]['N'] = N_liste[etat]
                            cas_charges['maxFxminN'][etat]['Fx'] = Fx_liste[etat]
                            cas_charges['maxFxminN'][etat]['Mx'] = Mx_liste[etat]
                            cas_charges['maxFxminN'][etat]['combi'] = combTxt
                        elif Fx_liste[etat] == cas_charges['maxFxmaxN'][etat]['Fx']:
                            if N_liste[etat] < cas_charges['maxFxminN'][etat]['N']:
                                cas_charges['maxFxminN'][etat]['N'] = N_liste[etat]
                                cas_charges['maxFxminN'][etat]['Fx'] = Fx_liste[etat]
                                cas_charges['maxFxminN'][etat]['Mx'] = Mx_liste[etat]
                                cas_charges['maxFxminN'][etat]['combi'] = combTxt
                    
                    # print(param['casListe'])
                    # print(len(set(["maxMxmaxN", "maxMxminN"]) & set(param['casListe'])))
                    if len(set(["maxMxmaxN", "maxMxminN"]) & set(param['casListe'])) > 0:
                        if "maxMxmaxN" in cas_charges.keys():
                            if Mx_liste[etat] > cas_charges['maxMxmaxN'][etat]['Mx']:
                                    cas_charges['maxMxmaxN'][etat]['N'] = N_liste[etat]
                                    cas_charges['maxMxmaxN'][etat]['Fx'] = Fx_liste[etat]
                                    cas_charges['maxMxmaxN'][etat]['Mx'] = Mx_liste[etat]
                                    cas_charges['maxMxmaxN'][etat]['combi'] = combTxt
                            elif Mx_liste[etat] == cas_charges['maxMxmaxN'][etat]['Mx']:
                                if N_liste[etat] > cas_charges['maxMxmaxN'][etat]['N']:
                                    cas_charges['maxMxmaxN'][etat]['N'] = N_liste[etat]
                                    cas_charges['maxMxmaxN'][etat]['Fx'] = Fx_liste[etat]
                                    cas_charges['maxMxmaxN'][etat]['Mx'] = Mx_liste[etat]
                                    cas_charges['maxMxmaxN'][etat]['combi'] = combTxt
                        
                        if "maxMxminN" in cas_charges.keys():
                            if Mx_liste[etat] > cas_charges['maxMxminN'][etat]['Mx']:
                                cas_charges['maxMxminN'][etat]['N'] = N_liste[etat]
                                cas_charges['maxMxminN'][etat]['Fx'] = Fx_liste[etat]
                                cas_charges['maxMxminN'][etat]['Mx'] = Mx_liste[etat]
                                cas_charges['maxMxminN'][etat]['combi'] = combTxt
                            elif Mx_liste[etat] == cas_charges['maxMxmaxN'][etat]['Mx']:
                                if N_liste[etat] < cas_charges['maxMxminN'][etat]['N']:
                                    cas_charges['maxMxminN'][etat]['N'] = N_liste[etat]
                                    cas_charges['maxMxminN'][etat]['Fx'] = Fx_liste[etat]
                                    cas_charges['maxMxminN'][etat]['Mx'] = Mx_liste[etat]
                                    cas_charges['maxMxminN'][etat]['combi'] = combTxt
                    # if N_liste[etat] > cas_charges['maxNmaxFx'][etat]['N']:
                    #     cas_charges['maxNmaxFx'][etat]['N'] = N_liste[etat]
                    #     cas_charges['maxNmaxFx'][etat]['Fx'] = Fx_liste[etat]
                    #     cas_charges['maxNmaxFx'][etat]['Mx'] = Mx_liste[etat]
                    #     cas_charges['maxNmaxFx'][etat]['combi'] = combTxt
                    # elif N_liste[etat] == cas_charges['maxNmaxFx'][etat]['N']:
                    #     if Fx_liste[etat] > cas_charges['maxNmaxFx'][etat]['Fx']:
                    #         cas_charges['maxNmaxFx'][etat]['N'] = N_liste[etat]
                    #         cas_charges['maxNmaxFx'][etat]['Fx'] = Fx_liste[etat]
                    #         cas_charges['maxNmaxFx'][etat]['Mx'] = Mx_liste[etat]
                    #         cas_charges['maxNmaxFx'][etat]['combi'] = combTxt
                    
                    # if N_liste[etat] < cas_charges['minNmaxFx'][etat]['N']:
                    #     cas_charges['minNmaxFx'][etat]['N'] = N_liste[etat]
                    #     cas_charges['minNmaxFx'][etat]['Fx'] = Fx_liste[etat]
                    #     cas_charges['minNmaxFx'][etat]['Mx'] = Mx_liste[etat]
                    #     cas_charges['minNmaxFx'][etat]['combi'] = combTxt
                    # elif N_liste[etat] == cas_charges['minNmaxFx'][etat]['N']:
                    #     if Fx_liste[etat] > cas_charges['minNmaxFx'][etat]['Fx']:
                    #         cas_charges['minNmaxFx'][etat]['N'] = N_liste[etat]
                    #         cas_charges['minNmaxFx'][etat]['Fx'] = Fx_liste[etat]
                    #         cas_charges['minNmaxFx'][etat]['Mx'] = Mx_liste[etat]
                    #         cas_charges['minNmaxFx'][etat]['combi'] = combTxt

                    # if Fx_liste[etat] > cas_charges['maxFxmaxN'][etat]['Fx']:
                    #         cas_charges['maxFxmaxN'][etat]['N'] = N_liste[etat]
                    #         cas_charges['maxFxmaxN'][etat]['Fx'] = Fx_liste[etat]
                    #         cas_charges['maxFxmaxN'][etat]['Mx'] = Mx_liste[etat]
                    #         cas_charges['maxFxmaxN'][etat]['combi'] = combTxt
                    # elif Fx_liste[etat] == cas_charges['maxFxmaxN'][etat]['Fx']:
                    #     if N_liste[etat] > cas_charges['maxFxmaxN'][etat]['N']:
                    #         cas_charges['maxFxmaxN'][etat]['N'] = N_liste[etat]
                    #         cas_charges['maxFxmaxN'][etat]['Fx'] = Fx_liste[etat]
                    #         cas_charges['maxFxmaxN'][etat]['Mx'] = Mx_liste[etat]
                    #         cas_charges['maxFxmaxN'][etat]['combi'] = combTxt
                    
                    # if Fx_liste[etat] > cas_charges['maxFxminN'][etat]['Fx']:
                    #     cas_charges['maxFxminN'][etat]['N'] = N_liste[etat]
                    #     cas_charges['maxFxminN'][etat]['Fx'] = Fx_liste[etat]
                    #     cas_charges['maxFxminN'][etat]['Mx'] = Mx_liste[etat]
                    #     cas_charges['maxFxminN'][etat]['combi'] = combTxt
                    # elif Fx_liste[etat] == cas_charges['maxFxmaxN'][etat]['Fx']:
                    #     if N_liste[etat] < cas_charges['maxFxminN'][etat]['N']:
                    #         cas_charges['maxFxminN'][etat]['N'] = N_liste[etat]
                    #         cas_charges['maxFxminN'][etat]['Fx'] = Fx_liste[etat]
                    #         cas_charges['maxFxminN'][etat]['Mx'] = Mx_liste[etat]
                    #         cas_charges['maxFxminN'][etat]['combi'] = combTxt
                    
                    # if len(set(["maxMxmaxN", "maxMxminN"]) & set(param['casListe'])) > 0:
                    #     if Mx_liste[etat] > cas_charges['maxMxmaxN'][etat]['Mx']:
                    #             cas_charges['maxMxmaxN'][etat]['N'] = N_liste[etat]
                    #             cas_charges['maxMxmaxN'][etat]['Fx'] = Fx_liste[etat]
                    #             cas_charges['maxMxmaxN'][etat]['Mx'] = Mx_liste[etat]
                    #             cas_charges['maxMxmaxN'][etat]['combi'] = combTxt
                    #     elif Mx_liste[etat] == cas_charges['maxMxmaxN'][etat]['Mx']:
                    #         if N_liste[etat] > cas_charges['maxMxmaxN'][etat]['N']:
                    #             cas_charges['maxMxmaxN'][etat]['N'] = N_liste[etat]
                    #             cas_charges['maxMxmaxN'][etat]['Fx'] = Fx_liste[etat]
                    #             cas_charges['maxMxmaxN'][etat]['Mx'] = Mx_liste[etat]
                    #             cas_charges['maxMxmaxN'][etat]['combi'] = combTxt
                        
                    #     if Mx_liste[etat] > cas_charges['maxMxminN'][etat]['Mx']:
                    #         cas_charges['maxMxminN'][etat]['N'] = N_liste[etat]
                    #         cas_charges['maxMxminN'][etat]['Fx'] = Fx_liste[etat]
                    #         cas_charges['maxMxminN'][etat]['Mx'] = Mx_liste[etat]
                    #         cas_charges['maxMxminN'][etat]['combi'] = combTxt
                    #     elif Mx_liste[etat] == cas_charges['maxMxmaxN'][etat]['Mx']:
                    #         if N_liste[etat] < cas_charges['maxMxminN'][etat]['N']:
                    #             cas_charges['maxMxminN'][etat]['N'] = N_liste[etat]
                    #             cas_charges['maxMxminN'][etat]['Fx'] = Fx_liste[etat]
                    #             cas_charges['maxMxminN'][etat]['Mx'] = Mx_liste[etat]
                    #             cas_charges['maxMxminN'][etat]['combi'] = combTxt
            else:
                for etat in ['ACC']:
                    chargesListeFinale0.append({"Appui": nom_liste[nP], "Mx": Mx_liste[etat],  "My": 0.0,  "Mz": 0.0,  "Fx": Fx_liste[etat], "Fy": 0.0,  "N": N_liste[etat],  
                        "etat": etat, "approche": "COMP", "pos": {"z": ddc0[0]['z']}, 'combi': combTxt})

        if param['extreme']:
            chargesListeFinale[nom_liste[nP]] = cas_charges

    casDeCharges = []
    if param['extreme']:
        for key in chargesListeFinale.keys():
            cas_charges = chargesListeFinale[key]
            for cas in param['casListe']:
                for etat in etat_liste:
                    if (pow(cas_charges[cas][etat]['Mx'],2) + pow(cas_charges[cas][etat]['Fx'],2) + pow(cas_charges[cas][etat]['N'],2)) > 0.1:
                        # spamwriter.writerow([key, cas, etat, cas_charges[cas][etat]['Mx'], cas_charges[cas][etat]['My'], cas_charges[cas][etat]['Mz'], 
                        # cas_charges[cas][etat]['Fx'], cas_charges[cas][etat]['Fy'], cas_charges[cas][etat]['N'] ] + cas_charges[cas][etat]['combi'])
                        if cas_charges[cas][etat]['N'] < 0.0:
                            approche = "TRAC"
                        else:
                            approche = "COMP"
                        casDeCharges.append([key, cas, etat, approche, round(cas_charges[cas][etat]['Mx'],1), round(cas_charges[cas][etat]['My'],1), round(cas_charges[cas][etat]['Mz'],1), round(cas_charges[cas][etat]['Fx'],1), round(cas_charges[cas][etat]['Fy'],1), round(cas_charges[cas][etat]['N'],1), cas_charges[cas][etat]['combi'], cas_charges[cas][etat]['pos']['z']])
                        # spamwriter.writerow([key, cas, etat, approche, round(cas_charges[cas][etat]['Mx'],1), round(cas_charges[cas][etat]['My'],1), round(cas_charges[cas][etat]['Mz'],1), 
                        # round(cas_charges[cas][etat]['Fx'],1), round(cas_charges[cas][etat]['Fy'],1), round(cas_charges[cas][etat]['N'],1), cas_charges[cas][etat]['combi'], cas_charges[cas][etat]['pos']['z']])
    else:
        for charge0 in chargesListeFinale0:
            # spamwriter.writerow([charge0['Appui'], "max", charge0['etat'], charge0['Mx'], charge0['My'], charge0['Mz'], 
            # charge0['Fx'], charge0['Fy'], charge0['N'] ] + charge0['combi'])
            if charge0['N'] < 0.0:
                approche = "TRAC"
            else:
                approche = "COMP"

            casDeCharges.append([charge0['Appui'], "max", charge0['etat'], approche, round(charge0['Mx'],1), round(charge0['My'],1), round(charge0['Mz'],1), round(charge0['Fx'],1), round(charge0['Fy'],1), round(charge0['N'],1), charge0['combi'], charge0['pos']['z'] ])
            # spamwriter.writerow([charge0['Appui'], "max", charge0['etat'], approche, round(charge0['Mx'],1), round(charge0['My'],1), round(charge0['Mz'],1), 
            # round(charge0['Fx'],1), round(charge0['Fy'],1), round(charge0['N'],1), charge0['combi'], charge0['pos']['z'] ])

    return casDeCharges
    """
    val = ['Appui', 'Cas', 'Etat', 'Approche', 'Mx', 'My', 'Mz', 'Fx', 'Fy', 'N','Combi', 'z']
    unite = [' ',   ' ',    ' ',        ' ',   "kNm", "kNm","kNm","kN", "kN", "kN", ' ', '']

    import csv
    filename = param['folder'] + "/" + param['solli']
    with open(filename, 'w', newline='') as csvfile:
        spamwriter = csv.writer(csvfile, delimiter=',', quotechar='|', quoting=csv.QUOTE_MINIMAL)
        spamwriter.writerow(val)
        spamwriter.writerow(unite)

        if param['extreme']:
            for key in chargesListeFinale.keys():
                cas_charges = chargesListeFinale[key]
                for cas in param['casListe']:
                    for etat in etat_liste:
                        if (pow(cas_charges[cas][etat]['Mx'],2) + pow(cas_charges[cas][etat]['Fx'],2) + pow(cas_charges[cas][etat]['N'],2)) > 0.1:
                            # spamwriter.writerow([key, cas, etat, cas_charges[cas][etat]['Mx'], cas_charges[cas][etat]['My'], cas_charges[cas][etat]['Mz'], 
                            # cas_charges[cas][etat]['Fx'], cas_charges[cas][etat]['Fy'], cas_charges[cas][etat]['N'] ] + cas_charges[cas][etat]['combi'])
                            if cas_charges[cas][etat]['N'] < 0.0:
                                approche = "TRAC"
                            else:
                                approche = "COMP"
                            spamwriter.writerow([key, cas, etat, approche, round(cas_charges[cas][etat]['Mx'],1), round(cas_charges[cas][etat]['My'],1), round(cas_charges[cas][etat]['Mz'],1), 
                            round(cas_charges[cas][etat]['Fx'],1), round(cas_charges[cas][etat]['Fy'],1), round(cas_charges[cas][etat]['N'],1), cas_charges[cas][etat]['combi'], cas_charges[cas][etat]['pos']['z']])
        else:
            for charge0 in chargesListeFinale0:
                # spamwriter.writerow([charge0['Appui'], "max", charge0['etat'], charge0['Mx'], charge0['My'], charge0['Mz'], 
                # charge0['Fx'], charge0['Fy'], charge0['N'] ] + charge0['combi'])
                if charge0['N'] < 0.0:
                    approche = "TRAC"
                else:
                    approche = "COMP"

                spamwriter.writerow([charge0['Appui'], "max", charge0['etat'], approche, round(charge0['Mx'],1), round(charge0['My'],1), round(charge0['Mz'],1), 
                round(charge0['Fx'],1), round(charge0['Fy'],1), round(charge0['N'],1), charge0['combi'], charge0['pos']['z'] ])

    print("Ficher de la liste des cas de charges créé: %s" % filename)
    """