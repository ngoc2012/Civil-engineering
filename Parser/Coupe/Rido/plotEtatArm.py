# -*- coding: utf-8 -*-

from __future__ import unicode_literals

from enveloppeArma import enveloppeArma

def plotEtatArm(coupes, coupeName, cote, plotEnv = True, show=False):
    print("Préparation pour dessiner le diagramme des armatures")
    import os
    import matplotlib.pyplot as plt
    f = plt.figure(1, figsize=(3.2, 9))        
    ax = f.add_subplot(111)
    # ============================================================
    # Plot les diagrammes de moments
    linewidth = 0.5
    from plotBarList import plotBarList
    plotBarList(ax, coupes, cote, linewidth, esp = 2.5, dist=0.0)

    for coupe in coupes:
        if cote == 'f':
            ax.plot(coupe.AfDispo, coupe.etatList[0].niveau, color='k', linewidth=linewidth*2, label='Dispo')
        elif cote == 't':
            ax.plot(coupe.AtDispo, coupe.etatList[0].niveau, color='k', linewidth=linewidth*2, label='Dispo')
        for etat0 in coupe.etatList:
            if cote == 'f':
                linePlotMax = ax.plot(etat0.Af, etat0.niveau)
            elif cote == 't':
                linePlotMax = ax.plot(etat0.At, etat0.niveau)
            if etat0.name == "ACC":
                plt.setp(linePlotMax, color='r', linewidth=linewidth, label='ACC')  
            elif etat0.name == "FOND":
                plt.setp(linePlotMax, color='g', linewidth=linewidth, label='FOND')  
            elif etat0.name == "CARA":
                plt.setp(linePlotMax, color='b', linewidth=linewidth, label='CARA')  
        

    # Plot l'enveloppe
    if plotEnv:
        niveau, Afouille, Aterre = enveloppeArma(coupes)
        if cote == 'f':
            ax.plot(Afouille, niveau, color='b', linewidth=linewidth*2, label='ENV')
        elif cote == 't':
            ax.plot(Aterre, niveau, color='b', linewidth=linewidth*2, label='ENV')

    plt.xlabel('Armatures (cm²)', fontsize=8)
    plt.ylabel('Niveau', fontsize=8)
    if cote == 'f':
        plt.title('Diagramme des armatures côté fouille', fontsize=8)
    elif cote == 't':
        plt.title('Diagramme des armatures côté terre', fontsize=8)

    from matplotlib.ticker import MultipleLocator
    ax.xaxis.set_minor_locator(MultipleLocator(2.5))
    ax.yaxis.set_minor_locator(MultipleLocator(0.5))
    ax.grid(b=True, which='major', alpha=0.5, dashes = [4, 6])
    ax.grid(b=True, which='minor', alpha=0.3, dashes = [3, 7])
    ax.tick_params(axis='both', labelsize=6)

    plt.legend(loc=3, prop={'size': 6})
    
    filename = os.path.dirname(coupes[0].filename) + "//" + coupeName + "_A" + cote + ".pdf"
    f.savefig(filename, orientation='portrait', papertype='a4', format='pdf', bbox_inches='tight')
    print("Diagramme des armatures a été sauvegardé dans le fichier: ")
    print filename 
    if show:
        plt.show()
    plt.clf()


