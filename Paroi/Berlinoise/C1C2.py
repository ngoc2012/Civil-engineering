# -*- coding: utf-8 -*-

def C1C2(psi, mu):

    # psi: rapport des moments d'extrémité. Par définition, M est la valeur absolue du moment d’extrémité maximal :
    # – 1 ≤ ψ ≤ + 1 (ψ = + 1 pour un moment uniforme) ;
    # mu: rapport du moment «isostatique» (barre supposée sur appuis simples) dû à la charge q au moment
    # d’extrémité M: mu = qL^2/8M
    # Convention de signe pour µ :
    # µ > 0 Si le moment d’extrémité M et la charge q fléchissent chacun la poutre dans le même sens (cas de la
    # Figure 2),
    # µ < 0 dans le cas contraire.
    beta = psi + 4*mu -1
    gamma = beta*beta - 8*mu
    a = 0.5*(1+beta) + 0.1413364*gamma - 0.6960364*beta*mu + 0.9126223*mu*mu
    b = 0.5*(1+beta) + 0.1603341*gamma - 0.9240091*beta*mu + 1.4281556*mu
    c = -0.1801266*beta - 0.0900633*gamma + 0.5940757*beta*mu - 0.9352904*mu*mu
    A = a*b - c*c
    B = 2.0*a + b/2.0
    d1 = abs(mu + 0.52*(1.0+psi))
    e1 = 0.3
    if d1 > e1:
        r1 = 1.0
    else:
        f1 = 0.88 - 0.04*psi
        r1 = f1 + d1*(1.0 - f1)/e1
    xi = 0.5 - (1.0 - psi)/8/mu
    m = max(1.0, abs(1.0 - xi*(1 - psi) + 4*mu*xi*(1.0 - xi)))
    C10 = r1*pow( (B - pow(B*B -4.0*A ,0.5))/2.0/A ,0.5)
    C1 = m*C10

    if abs(mu) > 20:
        C2 = 0.454
    else:
        d2 = abs(0.425 + mu + 0.675*psi)
        e2 = 0.65 - 0.35*psi
        if d2 > e2:
            r2 = 1.0
        else:
            f2 = 0.81 + 0.05*psi
            r2 = f2 + d2*(1.0 -f2)/e2
        C2 = 0.398*r2*abs(mu)*C10

    return C1, C2
