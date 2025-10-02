# -*- coding: utf-8 -*-

def armELS(Mser, b, h, d, sbc, sa, EaEb):
    # MEd : MNm
    # sa = fyd si diagramme horizontal ou à calculer selon valeur de es (déformation d'acier)
    # print("Calcul d'armatures à l'ELS:")
    # print(Mser, b, d, sbc, sa, EaEb)
    Ap = 0.0
    A = 0.0
    # ==================================================
    # Vérification besoin d'armatures comprimées
    alpha1_lim = sbc/(sbc + sa/EaEb)
    Mrb = alpha1_lim/2*(1-alpha1_lim/3)*b*d*d*sbc   # MNm
    # print("alpha1_lim = " + str(alpha1_lim))
    # print("Mrb = " + str(Mrb))
    if Mser > Mrb:
        # print("Besoin d'armatures comprimés :")
        dp = (h - d)
        delta = dp/d
        # print(d, dp)
        # print delta
        if alpha1_lim < delta:
            # Acier comprimé dans la zone tendue => réduire sa, au moins delta = proportion*alpha1_lim
            Ap = 0.0
            A = 0.0
            sac = 0.0
            proportion = 0.9
            while (Ap >= A):
                proportion -= 0.01
                sa = EaEb*sbc*(d-dp/proportion)*proportion/dp
                alpha1_lim = sbc/(sbc+sa/EaEb)
                sac = EaEb*sbc*(alpha1_lim-delta)/alpha1_lim
                Ap = (Mser-Mrb)/sac/(d-dp)*10000    # cm²
                A = Mrb/d/(1-alpha1_lim/3)/sa*10000 + Ap*sac/sa
            # print("sac = " + str(sac) + "MPa")
            # print("sa = " + str(sa) + "MPa")
        sac = EaEb*sbc*(alpha1_lim-delta)/alpha1_lim
        Ap = (Mser-Mrb)/sac/(d-dp)*10000    # cm²
        A = Mrb/d/(1-alpha1_lim/3)/sa*10000 + Ap*sac/sa
        return (A, Ap)
    else:
        # ==================================================
        # Pivot A: sb <= sbc
        # Méthode Newton - Raphson
        muyser = Mser/b/d/d/sa
        alpha1 = 1.5 * (1 - pow(1 - 2 * muyser, 0.5))
        alpha2 = 1
        n = 0
        while (abs(alpha1 - alpha2) > 0.0001) and (n < 100):
            n = n + 1
            alpha2 = alpha1
            alpha1 = alpha2 - (alpha1*alpha1*(1-alpha1/3)/30/(1-alpha1)-muyser)/(alpha1*(alpha1*alpha1-3*alpha1+3)/45/(1-alpha1)/(1-alpha1))
        sb = alpha1/(1-alpha1)*sa/EaEb
        if sb <= sbc:
            # print("Armatures ELS pivot A :")
            alpha1 = alpha1_lim
        # ==================================================
        # Pivot B: sb > sbc
        else:
            # print("Armatures ELS pivot B :")
            alpha1 = 1.5 - 3*pow(0.25 - 4*muyser/6, 0.5)
        z = d*(1-alpha1/3)
        return (round(Mser/z/sa*10000, 2), 0.0)