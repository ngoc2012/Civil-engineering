# -*- coding: utf-8 -*-

from __future__ import unicode_literals

def plotXib(coupes, coupeName, cote, show=False):
    print("Préparation pour dessiner le diagramme de déformation du béton")
    import os
    import matplotlib.pyplot as plt
    f = plt.figure(1, figsize=(3.2, 9))        
    ax = f.add_subplot(111)
    # ============================================================
    # Plot les diagrammes de moments
    linewidth = 0.5
    for coupe in coupes:
        for etat0 in coupe.etatList:
            ebMax = []
            if cote == 'f':
                output = etat0.outputF
            if cote == 't':
                output = etat0.outputT
            for out in output:
                ebMax.append(out.ebMax)
            # print ebMax
            if etat0.name == "ACC":
                ax.plot(ebMax, etat0.niveau, color='r', linewidth=linewidth, label='ACC')  
            elif etat0.name == "FOND":
                ax.plot(ebMax, etat0.niveau, color='g', linewidth=linewidth, label='FOND')  
    
    # plt.rc('text', usetex=True)
    # plt.rc('font', family='serif')
    plt.xlabel('eb max (%o)', fontsize=8)
    plt.ylabel('Niveau', fontsize=8)
    if cote == 'f':
        plt.title('Diagramme de déformation du béton côté fouille', fontsize=8)
    elif cote == 't':
        plt.title('Diagramme de déformation du béton côté terre', fontsize=8)
    
    from matplotlib.ticker import MultipleLocator
    ax.xaxis.set_minor_locator(MultipleLocator(0.5))
    ax.yaxis.set_minor_locator(MultipleLocator(0.5))
    ax.grid(b=True, which='major', alpha=0.5, dashes = [4, 6])
    ax.grid(b=True, which='minor', alpha=0.3, dashes = [3, 7])
    ax.tick_params(axis='both', labelsize=6)

    plt.legend(loc=3, prop={'size': 6})
    
    filename = os.path.dirname(coupes[0].filename) + "//" + coupeName + "_eB" + cote + ".pdf"
    f.savefig(filename, orientation='portrait', papertype='a4', format='pdf', bbox_inches='tight')
    print("Diagramme de déformation du béton a été sauvegardé dans le fichier: ")
    print(filename)
    if show:
        plt.show()
    plt.clf()