# -*- coding: utf-8 -*-

def plotContrainte(coupes, coupeName, scaleFb, show=False):
    plotContrainteA(coupes, coupeName, show)
    plotContrainteB(coupes, coupeName, show)

def plotContrainteA(coupes, coupeName, show=False):
    print("Préparation pour dessiner le diagramme de contrainte").decode('utf-8')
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
    dashes = [20, 10]
    i = 1
    for coupe in coupes:
        for etat0 in coupe.etatList:
            faMinT = []
            faMinF = []
            for j in xrange(len(etat0.niveau)):
                faMinT.append(etat0.outputT[j].faMin)
                faMinF.append(etat0.outputF[j].faMin) 
            linePlotfaMinT = ax.plot(faMinT, etat0.niveau)
            linePlotfaMinF = ax.plot(faMinF, etat0.niveau)
            # Smin = min(Smin, min(faMinT), min(faMinF))

            if etat0.name == "ACC":
                plt.setp(linePlotfaMinT, color='r', dashes=dashes, linewidth=linewidth, label='ACC faMin T')
                plt.setp(linePlotfaMinF, color='r', linewidth=linewidth, label='ACC faMin F') 
            elif etat0.name == "FOND":
                plt.setp(linePlotfaMinT, color='g', dashes=dashes, linewidth=linewidth, label='FOND faMin T')
                plt.setp(linePlotfaMinF, color='g', linewidth=linewidth, label='FOND faMin F')
            elif etat0.name == "CARA":
                plt.setp(linePlotfaMinT, color='b', dashes=dashes, linewidth=linewidth, label='CARA faMin T')
                plt.setp(linePlotfaMinF, color='b', linewidth=linewidth, label='CARA faMin F')
        i += 0.5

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

    filename = os.path.dirname(coupes[0].filename) + "//" + coupeName + "_Sa.pdf"
    f.savefig(filename, orientation='portrait', papertype='a4', format='pdf', bbox_inches='tight')
    print("Diagramme de contrainte d'acier a été sauvegardé dans le fichier: ").decode('utf-8')
    print filename 
    # if show:
    #     plt.show()
    plt.clf()

def plotContrainteB(coupes, coupeName, show=False):
    print("Préparation pour dessiner le diagramme de contrainte").decode('utf-8')
    import os
    import matplotlib.pyplot as plt
    f = plt.figure(1, figsize=(3.2, 9))      
    ax = f.add_subplot(111)
    # ============================================================
    # Plot les diagrammes de moments
    linewidth = 0.5
    dashes = [20, 10]
    i = 1
    for coupe in coupes:
        for etat0 in coupe.etatList:
            fbMaxT = []
            fbMaxF = []
            for j in xrange(len(etat0.niveau)):
                fbMaxT.append(etat0.outputT[j].fbMax)
                fbMaxF.append(etat0.outputF[j].fbMax)
            linePlotfbMaxT = ax.plot(fbMaxT, etat0.niveau)
            linePlotfbMaxF = ax.plot(fbMaxF, etat0.niveau)
            # Smax = max(Smax, max(fbMaxT), max(fbMaxF))
            if etat0.name == "ACC":
                plt.setp(linePlotfbMaxT, color='r', dashes=dashes, linewidth=linewidth, label='ACC fbMax T')  
                plt.setp(linePlotfbMaxF, color='r', linewidth=linewidth, label='ACC fbMax F')
            elif etat0.name == "FOND":
                plt.setp(linePlotfbMaxT, color='g', dashes=dashes, linewidth=linewidth, label='FOND fbMax T')  
                plt.setp(linePlotfbMaxF, color='g', linewidth=linewidth, label='FOND fbMax F')  
            elif etat0.name == "CARA":
                plt.setp(linePlotfbMaxT, color='b', dashes=dashes, linewidth=linewidth, label='CARA fbMax T')  
                plt.setp(linePlotfbMaxF, color='b', linewidth=linewidth, label='CARA fbMax F')  
        i += 0.5

    plt.xlabel('Contrainte')
    plt.ylabel('Niveau')
    plt.title("Contrainte du beton")

    from matplotlib.ticker import MultipleLocator
    ax.xaxis.set_minor_locator(MultipleLocator(1.0))
    ax.yaxis.set_minor_locator(MultipleLocator(0.5))
    ax.grid(b=True, which='major', alpha=0.5, dashes = [4, 6])
    ax.grid(b=True, which='minor', alpha=0.3, dashes = [3, 7])
    ax.tick_params(axis='both', labelsize=6)

    plt.legend(loc=4, prop={'size': 6})

    filename = os.path.dirname(coupes[0].filename) + "//" + coupeName + "_Sb.pdf"
    f.savefig(filename, orientation='portrait', papertype='a4', format='pdf', bbox_inches='tight')
    print("Diagramme de contrainte du béton a été sauvegardé dans le fichier: ").decode('utf-8')
    print filename 
    if show:
        plt.show()
    plt.clf()
    