# -*- coding: utf-8 -*-

def enveloppeArma(coupes):
    niveau = []
    Afouille = []
    Aterre = []
    # Prendre liste de tous les niveaux
    currentPos = 0
    for coupe in coupes:
        for etat0 in coupe.etatList:
            for i, niv in enumerate(etat0.niveau):
                if niv not in niveau:
                    # Ajout élément dans la liste
                    if (len(niveau) > 0):
                        j = 0
                        while niveau[j] < niv:
                            j += 1
                        niveau = niveau[:j] + [niv] + niveau[j:]
                    else:
                        niveau.append(niv)
    
    for i in xrange(len(niveau)):
        Afouille.append(0.0)
        Aterre.append(0.0)
    
    for coupe in coupes:
        for etat0 in coupe.etatList:
            currentPos = -1
            for i, niv in enumerate(niveau):
                if niv in etat0.niveau:
                    # Prendre l'enveloppe
                    currentPos = etat0.niveau.index(niv)
                    Afouille[i] = max(Afouille[i], etat0.Af[currentPos])
                    Aterre[i] = max(Aterre[i], etat0.At[currentPos])
                else:
                    j = 0
                    while etat0.niveau[j] > niv:
                        j += 1
                    if (j < (len(etat0.niveau)-1)) & (j > 0):
                        n2 = etat0.niveau[j]
                        n1 = etat0.niveau[j-1]

                        A2 = etat0.Af[j]
                        A1 = etat0.Af[j-1]
                        AfInter = A2 + (A1 - A2)*(n2 - niv)/(n2 - n1)

                        A2 = etat0.At[j]
                        A1 = etat0.At[j-1]
                        AtInter = A2 + (A1 - A2)*(n2 - niv)/(n2 - n1)
                        
                        Afouille[i] = max(Afouille[i], AfInter)
                        Aterre[i] = max(Aterre[i], AtInter)

    return niveau, Afouille, Aterre