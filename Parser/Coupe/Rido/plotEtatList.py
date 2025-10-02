# -*- coding: utf-8 -*-

from __future__ import unicode_literals

def plotEtatList(coupes, coupeName, show=False):
    print("Préparation pour dessiner le diagramme de moments")
    import os
    import matplotlib.pyplot as plt
    f = plt.figure(1, figsize=(3.2, 9))       
    ax = f.add_subplot(111)
    # ============================================================
    # Plot les diagrammes de moments
    Mmax = 0.0
    Mmin = 0.0
    niveauMax = -1000.0
    niveauMin = 1000.0
    linewidth = 0.5
    dashes = [5, 2]
    alpha = 0.7
    i = 1
    for coupe in coupes:
        for etat0 in coupe.etatList:
            linePlotMax = ax.plot(etat0.Mmax, etat0.niveau)
            linePlotMin = ax.plot(etat0.Mmin, etat0.niveau)
            linePlotMaxDecale = ax.plot(etat0.MmaxDecale, etat0.niveau)
            linePlotMinDecale = ax.plot(etat0.MminDecale, etat0.niveau)
            Mmax = max(Mmax, max(etat0.Mmax))
            Mmin = min(Mmin, min(etat0.Mmin))
            if etat0.name == "ACC":
                plt.setp(linePlotMax, color='r', alpha = alpha, dashes=dashes, linewidth=linewidth, label='ACC')  
                plt.setp(linePlotMin, color='r', alpha = alpha, dashes=dashes, linewidth=linewidth, label='ACC')
                plt.setp(linePlotMaxDecale, color='r', linewidth=linewidth, label='ACC décalé')  
                plt.setp(linePlotMinDecale, color='r', linewidth=linewidth, label='ACC décalé') 
            elif etat0.name == "FOND":
                plt.setp(linePlotMax, color='g', alpha = alpha, dashes=dashes, linewidth=linewidth, label='FOND')  
                plt.setp(linePlotMin, color='g', alpha = alpha, dashes=dashes, linewidth=linewidth, label='FOND')
                plt.setp(linePlotMaxDecale, color='g', linewidth=linewidth, label='FOND décalé')  
                plt.setp(linePlotMinDecale, color='g', linewidth=linewidth, label='FOND décalé')
            elif etat0.name == "CARA":
                plt.setp(linePlotMax, color='b', alpha = alpha, dashes=dashes, linewidth=linewidth, label='CARA')  
                plt.setp(linePlotMin, color='b', alpha = alpha, dashes=dashes, linewidth=linewidth, label='CARA')
                plt.setp(linePlotMaxDecale, color='b', linewidth=linewidth, label='CARA décalé')  
                plt.setp(linePlotMinDecale, color='b', linewidth=linewidth, label='CARA décalé')
        niveauMax = max(niveauMax, max(coupe.niveau))
        niveauMin = min(niveauMin, min(coupe.niveau))
        i += 0.5

    # dniv = niveauMax - niveauMin

    plt.xlabel('Moment (' + coupe.param.unite + ')', fontsize=8)
    plt.ylabel('Niveau', fontsize=8)
    plt.title('Diagramme de moments', fontsize=8)

    from matplotlib.ticker import MultipleLocator
    ax.xaxis.set_minor_locator(MultipleLocator(10.0))
    ax.yaxis.set_minor_locator(MultipleLocator(0.5))
    ax.grid(b=True, which='major', alpha=0.5, dashes = [4, 6])
    ax.grid(b=True, which='minor', alpha=0.3, dashes = [3, 7])
    ax.tick_params(axis='both', labelsize=6)

    # plt.axis([Mmin*1.05, Mmax*1.05, niveauMin - 0.05*dniv, niveauMax + 0.05*dniv])
    # plt.grid(True)
    plt.legend(loc=3, prop={'size': 6})

    filename = os.path.dirname(coupes[0].filename) + "//" + coupeName + "_M.pdf"
    f.savefig(filename, orientation='portrait', papertype='a4', format='pdf', bbox_inches='tight')
    print("Diagramme de moment a été sauvegardé dans le fichier: ")
    print(filename)
    if show:
        plt.show()
    plt.clf()