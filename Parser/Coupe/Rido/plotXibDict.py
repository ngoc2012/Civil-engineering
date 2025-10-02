# -*- coding: utf-8 -*-

from __future__ import unicode_literals

def plotXib(solli, coupeName, filename, show=False):
    print("Préparation pour dessiner le diagramme de déformation du béton")
    import os
    import matplotlib.pyplot as plt
    f = plt.figure(1, figsize=(3.2, 9))        
    ax = f.add_subplot(111)
    # ============================================================
    # Plot les diagrammes de moments
    dashes = [5, 2]
    linewidth = 0.5
    for etatName, etat in solli.items():
        if etatName not in ["CARA", "QP"]:
            # print ebMax solli[etatName]['eb']['max']
            # if etatName == "ACC":
            #     ax.plot(etat['eb']['fouille'], etat['niveau'], color='r', linewidth=linewidth, label='ACC')  
            # elif etatName == "FOND":
            #     ax.plot(etat['eb']['fouille'], etat['niveau'], color='g', linewidth=linewidth, label='FOND')  
            
            if len(etat['eb']['terre']) > 0:
                if etatName == "ACC":
                    linePlotfbMaxT = ax.plot([-eb for eb in etat['eb']['terre']], etat['niveau'])
                    linePlotfbMaxF = ax.plot(etat['eb']['fouille'], etat['niveau'])
                    # plt.setp(linePlotfbMaxT, color='r', dashes=dashes, linewidth=linewidth, label='ACC fbMax T')
                    plt.setp(linePlotfbMaxT, color='r', dashes=dashes, linewidth=linewidth, label='ACC-Terre')
                    plt.setp(linePlotfbMaxF, color='r', linewidth=linewidth, label='ACC-Fouille')
                elif etatName == "FOND":
                    linePlotfbMaxT = ax.plot([-eb for eb in etat['eb']['terre']], etat['niveau'])
                    linePlotfbMaxF = ax.plot(etat['eb']['fouille'], etat['niveau'])
                    # plt.setp(linePlotfbMaxT, color='g', dashes=dashes, linewidth=linewidth, label='FOND fbMax T')  
                    plt.setp(linePlotfbMaxT, color='g', dashes=dashes, linewidth=linewidth, label='FOND-Terre')  
                    plt.setp(linePlotfbMaxF, color='g', linewidth=linewidth, label='FOND-Fouille')
                # elif etatName == "CARA":
                #     plt.setp(linePlotfbMaxT, color='b', dashes=dashes, linewidth=linewidth, label='CARA fbMax T')  
                #     plt.setp(linePlotfbMaxF, color='b', linewidth=linewidth, label='CARA fbMax F')  
    
    # plt.rc('text', usetex=True)
    # plt.rc('font', family='serif')
    plt.xlabel('eb(%o)', fontsize=8)
    plt.ylabel('Niveau', fontsize=8)
    plt.title('Diagramme de déformation du béton', fontsize=8)
    
    from matplotlib.ticker import MultipleLocator
    ax.xaxis.set_minor_locator(MultipleLocator(0.5))
    ax.yaxis.set_minor_locator(MultipleLocator(0.5))
    ax.grid(b=True, which='major', alpha=0.5, dashes = [4, 6])
    ax.grid(b=True, which='minor', alpha=0.3, dashes = [3, 7])
    ax.tick_params(axis='both', labelsize=6)

    plt.legend(loc=3, prop={'size': 6})
    
    f.savefig(filename, orientation='portrait', papertype='a4', format='pdf', bbox_inches='tight')
    print("Diagramme de déformation du béton a été sauvegardé dans le fichier: ")
    print(filename)
    if show:
        plt.show()
    plt.clf()