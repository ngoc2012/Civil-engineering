# -*- coding: utf-8 -*-

# Exemple d'exploitation des charges du projet Dream Cosmetics Extension
# C:\Users\mnnguyen\Desktop\Etudes\Dream Cosmetics Extension\IndD Base_Reactions
param = {
    "filename": "C:/Users/mnnguyen/Desktop/Etudes//Dream Cosmetics Extension/IndD/G1-1525 Base Reactions REV 01.ods",
    "sheet": "Base_Reactions",
    "range": "A4:EJ79"
}

val = ['Appui', 'Cas', 'Mx', 'My', 'Mz', 'Fx', 'Fy', 'N']
unite = [' ',   ' ',  "kNm", "kNm","kNm","kN", "kN", "kN"]
valCol = [1,     2,     0,    0,    0,     3,   4,     5]
valRow = [1,     0,     0,    0,    0,     0,   0,     0]

import sys
sys.path.insert(1, "C:\\Users\\mnnguyen\\Documents\\Luclak")

from Parser.ODS.connectODS import *

oDoc = oDesktop.loadComponentFromURL("file:///" + param['filename'], '_blank', 0, (PropVal,))

DataSheets = oDoc.getSheets()
DDCSheet = DataSheets.getByName(param['sheet'])
charges = DDCSheet.getCellRangeByName(param['range']).DataArray

oDoc.close(True)


nrow0 = 19
ncol0 = 5

nrow = int(len(charges)/nrow0)
ncol = int(len(charges[0])/ncol0)
nPieux = nrow*ncol

import csv
with open('C:/Users/mnnguyen/Desktop/Etudes/Dream Cosmetics Extension/charges.csv', 'w', newline='') as csvfile:
    spamwriter = csv.writer(csvfile, delimiter=',', quotechar='|', quoting=csv.QUOTE_MINIMAL)
    
    spamwriter.writerow(val)
    spamwriter.writerow(unite)
    for nP in range(nPieux):
        irow = nP - int(nP/nrow)*nrow
        icol = int(nP/nrow)
        # nom_liste.append()
        # print("Combinaison pieu : {}".format(charges[irow*19][icol*5]))
        for i in range(nrow0):
            #                               'Appui',                                'Cas',              'Mx','My','Mz',                     'Fx',                             'Fy',                                   'N'
            for j, key in enumerate(val):
                rowTxt = []
                if valCol[j] > 0:
                    if valRow == 0:
                        rowTxt.append(charges[i+irow*nrow0][valCol[j]-1 + icol*ncol0])
                    else:
                        rowTxt.append(charges[irow*nrow0][valCol[j]-1 + icol*ncol0])
                else:
                    rowTxt.append(0.0)
            spamwriter.writerow([charges[irow*nrow0][icol*ncol0], charges[i+irow*nrow0][1 + icol*ncol0], 0.0, 0.0, 0.0, charges[i+irow*nrow0][2 + icol*ncol0], charges[i+irow*nrow0][3 + icol*ncol0], charges[i+irow*nrow0][4 + icol*ncol0]])
