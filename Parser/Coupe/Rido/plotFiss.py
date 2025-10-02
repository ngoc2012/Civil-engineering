# -*- coding: utf-8 -*-

def plotFiss(coupes, coupeName, show=False):
    print("Préparation pour dessiner le diagramme d'ouverture des fissures").decode('utf-8')
    import os
    import matplotlib.pyplot as plt
    # f = plt.figure(1, figsize=(5, 9))        
    # # ============================================================
    # # Plot les diagrammes de moments
    # Amax = 0.0
    # linewidth = 0.5
    # for etat0 in self.etatList:
    #     linePlotMin = plt.plot(etat0.At, etat0.niveau)
    #     Amax = max(Amax, max(etat0.Af), max(etat0.At))
    #     if etat0.name == "ACC":
    #         plt.setp(linePlotMin, color='r', linewidth=linewidth, label='ACC') 
    #     elif etat0.name == "FOND":
    #         plt.setp(linePlotMin, color='g', linewidth=linewidth, label='FOND')
    #     elif etat0.name == "CARA":
    #         plt.setp(linePlotMin, color='b', linewidth=linewidth, label='CARA')
    # plt.xlabel('Armatures')
    # plt.ylabel('Niveau (NGF)')
    # plt.title('Diagramme des armatures cote terre')
    # plt.axis([0.0, Amax*1.05, min(self.niveau)*0.9, max(self.niveau)*1.1])
    # plt.grid(True)
    # filename = os.path.dirname(self.filename) + "//" + self.name + "_At.pdf"
    # f.savefig(filename, orientation='portrait', papertype='a4', format='pdf', bbox_inches='tight')
    # print("Diagramme des armatures a été sauvegardé dans le fichier: ").decode('utf-8')
    # print filename 
    # if show:
    #     plt.show()
    # plt.clf()