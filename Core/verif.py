# -*- coding: utf-8 -*-

def verifLim(obj, limite):
    from Core.attr import getChildAttr

    condition = True
    for key in limite.keys():
        val = getChildAttr(obj, key)
        if limite[key]['val']['attr'] is not None:
            attr = getChildAttr(obj, limite[key]['val']['attr'])
        else:
            attr = 1.0
            
        if limite[key]['compa'] == "sup":
            if val < (limite[key]['val']['coef'] * attr):
                print("Erreur: la limite  %s n'est pas satisfaite, la valeur %.2f < la limite %.2f * %.2f =  %.2f" \
                    % (key, val, limite[key]['val']['coef'], attr, limite[key]['val']['coef'] * attr))
                condition = False
                
        elif limite[key]['compa'] == "inf":
            if val > (limite[key]['val']['coef'] * attr):
                condition = False
                print("Erreur: la limite  %s n'est pas satisfaite, la valeur %.2f > la limite %.2f * %.2f =  %.2f" \
                    % (key, val, limite[key]['val']['coef'], attr, limite[key]['val']['coef'] * attr))
    
    return condition