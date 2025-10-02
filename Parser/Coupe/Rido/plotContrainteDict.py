# -*- coding: utf-8 -*-

def plotContrainte(coupes, coupeName, scaleFb, show=False):
    plotContrainteA(coupes, coupeName, show)
    plotContrainteB(coupes, coupeName, show)

def plotContrainteA(solli, coupeName, filename, show=False):
    import os
    import matplotlib.pyplot as plt
    f = plt.figure(1, figsize=(3.2, 9))      
    ax = f.add_subplot(111)
    # ============================================================
    # Plot les diagrammes de moments
    # Smax = 0.0
    # Smin = 0.0
    # niveauMax = -1000.0
    # niveauMin = 1000.0
    linewidth = 0.5
    dashes = [5, 2]
    # i = 1
    # for coupe in coupes:
    for etatName, etat in solli.items():
        # faMinT = []
        # faMinF = []
        # for j in xrange(len(etat0.niveau)):
        #     faMinT.append(etat0.outputT[j].faMin)
        #     faMinF.append(etat0.outputF[j].faMin) 
        if len(etat['fa']['terre']) > 0:
            
            # Smin = min(Smin, min(faMinT), min(faMinF))
            if etatName == "ACC":
                linePlotfaMinT = ax.plot(etat['fa']['terre'], etat['niveau'])
                linePlotfaMinF = ax.plot([-fa for fa in etat['fa']['fouille']], etat['niveau'])
                plt.setp(linePlotfaMinT, color='r', dashes=dashes, linewidth=linewidth, label='ACC-Terre')
                plt.setp(linePlotfaMinF, color='r', linewidth=linewidth, label='ACC-Fouille') 
            # elif etatName == "FOND":
            #     plt.setp(linePlotfaMinT, color='g', dashes=dashes, linewidth=linewidth, label='FOND-Terre')
            #     plt.setp(linePlotfaMinF, color='g', linewidth=linewidth, label='FOND-Fouille')
            if etatName == "CARA":
                linePlotfaMinT = ax.plot(etat['fa']['terre'], etat['niveau'])
                linePlotfaMinF = ax.plot([-fa for fa in etat['fa']['fouille']], etat['niveau'])
                plt.setp(linePlotfaMinT, color='b', dashes=dashes, linewidth=linewidth, label='CARA-Terre')
                plt.setp(linePlotfaMinF, color='b', linewidth=linewidth, label='CARA-Fouille')
    # i += 0.5

    plt.xlabel('Contrainte (MPa)')
    plt.ylabel('Niveau')
    plt.title("Contrainte d'acier")

    from matplotlib.ticker import MultipleLocator
    ax.xaxis.set_minor_locator(MultipleLocator(10.0))
    ax.yaxis.set_minor_locator(MultipleLocator(0.5))
    ax.grid(b=True, which='major', alpha=0.5, dashes = [4, 6])
    ax.grid(b=True, which='minor', alpha=0.3, dashes = [3, 7])
    ax.tick_params(axis='both', labelsize=6)

    plt.legend(loc=3, prop={'size': 6})

    f.savefig(filename, orientation='portrait', papertype='a4', format='pdf', bbox_inches='tight')
    print("Diagramme de contrainte d'acier a été sauvegardé dans le fichier: {}".format(filename))
    if show:
        plt.show()
    plt.clf()

def plotContrainteB(solli, coupeName, filename, show=False):
    import os
    import matplotlib.pyplot as plt
    f = plt.figure(1, figsize=(3.2, 9))      
    ax = f.add_subplot(111)
    # ============================================================
    # Plot les diagrammes de moments
    linewidth = 0.5
    dashes = [5, 2]
    # i = 1
    for etatName, etat in solli.items():
        # fbMaxT = []
        # fbMaxF = []
        # for j in xrange(len(etat0.niveau)):
        #     fbMaxT.append(etat0.outputT[j].fbMax)
        #     fbMaxF.append(etat0.outputF[j].fbMax)
        if len(etat['fb']['terre']) > 0:
            
            # Smax = max(Smax, max(fbMaxT), max(fbMaxF))
            if etatName == "ACC":
                linePlotfbMaxT = ax.plot([-fb for fb in etat['fb']['terre']], etat['niveau'])
                linePlotfbMaxF = ax.plot(etat['fb']['fouille'], etat['niveau'])
                plt.setp(linePlotfbMaxT, color='r', dashes=dashes, linewidth=linewidth, label='ACC-Terre')  
                plt.setp(linePlotfbMaxF, color='r', linewidth=linewidth, label='ACC-Fouille')
            # elif etatName == "FOND":
            #     plt.setp(linePlotfbMaxT, color='g', dashes=dashes, linewidth=linewidth, label='FOND-Terre')  
            #     plt.setp(linePlotfbMaxF, color='g', linewidth=linewidth, label='FOND-Fouille')  
            elif etatName == "CARA":
                linePlotfbMaxT = ax.plot([-fb for fb in etat['fb']['terre']], etat['niveau'])
                linePlotfbMaxF = ax.plot(etat['fb']['fouille'], etat['niveau'])
                plt.setp(linePlotfbMaxT, color='b', dashes=dashes, linewidth=linewidth, label='CARA-Terre')  
                plt.setp(linePlotfbMaxF, color='b', linewidth=linewidth, label='CARA-Fouille')  
    # i += 0.5

    plt.xlabel('Contrainte (MPa)')
    plt.ylabel('Niveau')
    plt.title("Contrainte du beton")

    from matplotlib.ticker import MultipleLocator
    ax.xaxis.set_minor_locator(MultipleLocator(1.0))
    ax.yaxis.set_minor_locator(MultipleLocator(0.5))
    ax.grid(b=True, which='major', alpha=0.5, dashes = [4, 6])
    ax.grid(b=True, which='minor', alpha=0.3, dashes = [3, 7])
    ax.tick_params(axis='both', labelsize=6)

    plt.legend(loc=3, prop={'size': 6})

    # filename = os.path.dirname(coupes[0].filename) + "//" + coupeName + "_Sb.pdf"
    f.savefig(filename, orientation='portrait', papertype='a4', format='pdf', bbox_inches='tight')
    print("Diagramme de contrainte du béton a été sauvegardé dans le fichier: {}".format(filename))
    if show:
        plt.show()
    plt.clf()
    