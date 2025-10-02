# -*- coding: utf-8 -*-

# Lf: Longueur de recouvrement en mètre

def getSectionEffectif(niveau, nivSup, nivInf, Lf):
    effectif = 1.0
    if nivSup <= nivInf:
        effectif = 0.0
    else:
        if (niveau <= (nivSup - Lf)) & (niveau >= (nivInf + Lf)):
            effectif = 1.0
        elif (niveau > nivSup) | (niveau < nivInf):
            effectif = 0.0
        else:
            if (niveau > (nivSup - Lf)):
                effectif = (nivSup - niveau)/Lf
            if (niveau < (nivInf + Lf)):
                # Cas (nivSup - nivInf) < 2*Lf
                effectif = (niveau - nivInf)/Lf
    
    return effectif