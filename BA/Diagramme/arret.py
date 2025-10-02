# -*- coding: utf-8 -*-

def decalerMaxMmin(etat, d):
    etat.MmaxDecale = decalerMoment(etat.niveau, etat.Mmax, d)
    etat.MminDecale = decalerMoment(etat.niveau, etat.Mmin, d)

def decalerMoment(niveau, M, d):
    # Principe de calculs:
    # 1 - Décaler chaque tronçon du diagramme de moments initial
    # 2 - Retouver les niveaux initials impactés par ce décalage
    # 3 - Calculer les moments décaler sur ces niveaux
    # 4 - Prendre l'enveloppe de tous les moments interpolés trouvés
    if len(M) < 3:
        return M
    # Moutput = M[0:len(M)]
    # print(M)
    Moutput = M[:len(M)]
    dM1 = 0.0
    for i2, m2 in enumerate(M):
        n2 = niveau[i2]
        if i2 == 0:
            i1 = 0
        else:
            i1 = i2-1
        m1 = M[i1]
        n1 = niveau[i1]
        # if abs(n2-n1) > 0.001:  # tolérence : 1mm
        # ====================================================================
        # Si on est dans le pic du diagramme
        if (dM1*(m2-m1) <= 0.0) & (i2 != 0) & (not ((dM1==0.0) & ((m2-m1) == 0))):
            n11 = n1 + d
            n22 = n1 - d
            iStart = i1
            while (iStart > 0) & (niveau[iStart] <= n11):
                iStart -= 1
            while (iStart < (len(niveau)-1)) & (niveau[iStart] >= n22):
                iStart += 1
                if (niveau[iStart] <= n11) & (niveau[iStart] >= n22):
                    Minter = m2 + (m1 - m2)*(n22 - niveau[iStart])/(n22 - n11)
                    if (Minter > 0.0):
                        Moutput[iStart] = max(Moutput[iStart], Minter)
                    elif (Minter < 0.0):
                        Moutput[iStart] = min(Moutput[iStart], Minter)
        
        # ====================================================================
        # Décaler ver le haut:
        if (m2*(m2-m1) > 0.0) | (m1*(m2-m1) > 0.0):
            n1 += d
            n2 += d
            iStart = i2
            while (iStart > 0) & (niveau[iStart] <= n1):
                iStart -= 1
                if (niveau[iStart] <= n1) & (niveau[iStart] >= n2):
                    Minter = m2 + (m1 - m2)*(n2 - niveau[iStart])/(n2 - n1)
                    if (Minter > 0.0):
                        Moutput[iStart] = max(Moutput[iStart], Minter)
                    elif (Minter < 0.0):
                        Moutput[iStart] = min(Moutput[iStart], Minter)
        # ====================================================================
        # Décaler ver le bas:
        elif(m2*(m2-m1) < 0.0) | (m1*(m2-m1) < 0.0):
            n1 -= d
            n2 -= d
            iStart = i1
            while (iStart < (len(niveau)-1)) & (niveau[iStart] >= n2):
                iStart += 1
                if (niveau[iStart] <= n1) & (niveau[iStart] >= n2):
                    Minter = m2 + (m1 - m2)*(n2 - niveau[iStart])/(n2 - n1)
                    if (Minter > 0.0):
                        Moutput[iStart] = max(Moutput[iStart], Minter)
                    elif (Minter < 0.0):
                        Moutput[iStart] = min(Moutput[iStart], Minter)
        dM1 = m2-m1
    
    return Moutput