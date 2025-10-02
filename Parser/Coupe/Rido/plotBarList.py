# -*- coding: utf-8 -*-

def plotBarList(ax, coupes, cote, linewidth, esp = 2.5, dist=0.5):
    for coupe in coupes:

        # Armatures disposées
        startZList = []
        endZList = []
        startZ = 0.0
        endZ = 0.0
        diametre = 0.0
        i = 0
        j = 0
        n = 0.0
        for bar in coupe.section.dispo.barList:
            if cote == 'f':
                x = 1.0
            elif cote == 't':
                x = -1.0
            if x*bar.start.y < 0:
                # print (n, bar.nBars, bar.diametre, bar.start.z, bar.end.z)
                condition = (bar.start.z == startZ) & (bar.end.z == endZ) & (bar.diametre == diametre)
                if (i>0) and not condition:
                    j += 1
                    ax.text(j*esp + dist, startZ/2.0 + endZ/2.0, str(round(n,2)) + " HA" + "{:.0f}".format(diametre), fontsize=6, rotation=90)
                    if startZ not in startZList:
                        ax.text(j*esp + dist, startZ, str(round(startZ,3)), alpha=1.0, fontsize=5)
                        startZList.append(startZ)
                    if endZ not in endZList:
                        ax.text(j*esp + dist, endZ, str(round(endZ,3)), alpha=1.0, fontsize=5)
                        endZList.append(endZ)
                    ax.plot([j*esp, j*esp], [startZ, endZ], color='k', alpha=0.4, linewidth=linewidth*4)
                    n = 0.0
                n += bar.ratio*bar.nBars
                i += 1
                startZ = bar.start.z
                endZ = bar.end.z
                diametre = bar.diametre
        
        j += 1
        
        ax.text(j*esp + dist, startZ/2.0 + endZ/2.0, str(round(n,2)) + " HA" + "{:.0f}".format(diametre), fontsize=6, rotation=90)
        if startZ not in startZList:
            ax.text(j*esp + dist, startZ, str(round(startZ,3)), alpha=1.0, fontsize=5)
            startZList.append(startZ)
        if endZ not in endZList:
            ax.text(j*esp + dist, endZ, str(round(endZ,3)), alpha=1.0, fontsize=5)
            endZList.append(endZ)
        ax.plot([j*esp, j*esp], [startZ, endZ], color='k', alpha=0.4, linewidth=linewidth*4)
        