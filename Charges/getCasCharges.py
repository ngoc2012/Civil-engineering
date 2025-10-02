# -*- coding: utf-8 -*-

# Trouver les cas de charges les plus défavorables à partir des combinaisons trouvées
# dans le ficher des combinaisons "combi.csv"
def getCasCharges(param):

    from readCsv import readCsvList
    loiCombi = readCsvList(param['folder'] + "/" + param['loiCombi'], startLine=1)
    
    combiG_Q = []
    combiG_Q_ACC = []
    with open(param['folder'] + "/" + param['combi'], encoding='utf-8') as f:
        for line in f:
            line0 = line[:(len(line)-1)].split(',') ##?
            if line0[0] == "combiG_Q":
                combiG_Q.append([s for s in line0[1:]])
            elif line0[0] == "combiG_Q_ACC":
                combiG_Q_ACC.append([s for s in line0[1:]])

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

    pieuListe = list(set([d['Appui'] for d in ddc]))
    print("Nombre de pieux total : {}".format(len(pieuListe))) 

    chargesListe = []
    for pieu in pieuListe:

        print("Combinaison pieu : {}".format(pieu))
        ddc0 =  [d for d in ddc if d['Appui'] == pieu]
        
        for comb in combiG_Q + combiG_Q_ACC:
            ACC = [c for c in loiCombi if c['Type'] == "ACC"]
            G = [c for c in loiCombi if c['Type'] == "G"]
            Q = [c for c in loiCombi if (c['Type'] == "Q") & (c['Name'] in comb)]

            gammaS = []
            gammaU = []
            for c in G + Q:
                if c['Type'] == "G":
                    if c['Name'] in comb:
                        gammaS.append(c['gammaSmin'])
                        gammaU.append(c['gammaUmin'])
                    else:
                        gammaS.append(c['gammaSmax'])
                        gammaU.append(c['gammaUmax'])
                
                if c['Type'] == "Q":
                    gammaS.append(c['gammaSmax'])
                    gammaU.append(c['gammaUmax'])

            facteurs = {}
            # FOND: gammaU*G + gammaU*Q<1> + gammaU*psi0*Q<i>
            psi0 = [1.0 for c in G]
            if len(Q) > 0:
                psi0 += [1.0] + [c['psi0'] for c in Q[1:]]
            facteurs['FOND'] = [p*gammaU[i] for i, p in enumerate(psi0)]

            # CARA: gammaS*G + gammaS*Q<1> + gammaS*psi0*Q<i>
            facteurs['CARA'] = [p*gammaS[i] for i, p in enumerate(psi0)]

            # FREQ: gammaS*G + gammaS*psi1<1>*Q<1> + gammaS*psi2*Q<i>
            facteurs['FREQ'] = [1.0 for c in G]
            if len(Q) > 0:
                facteurs['FREQ'] += [Q[0]['psi1']] + [c['psi2'] for c in Q[1:]]
            
            # QP : gammaS*G + gammaS*psi2*Q<i>
            facteurs['QP'] = [1.0 for c in G] + [c['psi2'] for c in Q]
            
            # ACC: G + ACC + psi1<1>*Q<1> + psi2*Q<i>
            # a faire

            if len(ACC) > 0:
                # ACC, SISM: G + ACC + psi2*Q<i>
                facteurs['ACC'] = [1.0 for c in G + ACC] + [c['psi2'] for c in Q]

            elements = ['Mx', 'My', 'Mz', 'Fx', 'Fy', 'N']
            solli = []
            for c in G+Q:
                solli.append({
                    **{
                        "Appui": pieu,
                        "Cas": c['Name'],
                        "z": ddc0[0]['z']
                        },
                    **{e:0.0 for e in elements}
                })

                for d0 in [d for d in ddc0 if d['Cas'] == c['Name']]:
                    for e in elements:
                        solli[-1][e] += d0[e]
            
            # etatListe = ['FOND', 'CARA', 'FREQ', 'QP']
            etatListe = ['FOND', 'CARA', 'QP']
            if len(ACC) > 0:
                etatListe.append('ACC')
            
            for etat in etatListe:
                chargesListe.append({**{
                    "Appui": pieu,
                    "Etat": etat,
                    "z": ddc0[0]['z'],
                    "Cas": '|'.join(comb),
                    },
                **{e:0.0 for e in elements}})
                for e in elements:
                    chargesListe[-1][e] = sum(map(lambda Xi, Yi: Xi * Yi[e], facteurs[etat], solli))
                if chargesListe[-1]['N'] < 0.0:
                    chargesListe[-1]['Approche'] = 'TRAC'
                else:
                    chargesListe[-1]['Approche'] = 'COMP'
    
    # Filtre
    print("Filtre des cas de charges identiques ou non dimensionnante")
    
    def idem(c1, c2, params):
        # Check if c1 idem c2
        for e in params:
            if c1[e] != c2[e]:
                return False
        return True
    
    # def nonDimensionnante(c1, c2):
    #     # Check if c1 not nonDimensionnante c2
    #     if idem(c1, c2, params):
    #         if c1[e]['Fx'] == c2[e]['Fx']:
    #             return False
    #     return True

    def inList(c1, cList):
        # Check if c1 in List
        for c2 in cList:
            if idem(c1, c2, ['Appui', 'Etat', 'Approche', 'Mx', 'My', 'Mz', 'Fx', 'Fy', 'N', 'z']):
                return True
        return False

    i0 = [i for i, c in enumerate(chargesListe) if not inList(c, chargesListe[:i])]
    chargesListe0 = [c for i, c in enumerate(chargesListe) if i in i0]
    return chargesListe0