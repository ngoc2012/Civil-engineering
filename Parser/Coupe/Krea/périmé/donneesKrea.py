# -*- coding: utf-8 -*-

def readResultats(folderName):
    
    import pandas as pd

    output = dict()

    output['ELS_Wall'] = pd.read_csv(folderName + "/01-KR_ELS_Wall.txt",
        names = ["iPhase", "k", "i", "j", "Z", "ry", "wx", "M", "V", "EtatG", "EtatD", 
            "phG", "phD", "pwG", "pwD", "sigG", "sigD", "paG", "paD", "pbG", "pbD", "Nvte", "poG", "poD", "pvG", "pvD", "N", "fiG", "fiD", "coG", "coD", "dcG", "dcD", "kaG", "kaD", "kpG", "kpD", "kacG", "kacD", "kpcG", "kpcD", "daG", "daD", "dpG", "dpD"],
        delim_whitespace=True,
        index_col = None)

    # nElements = int(ELS_Wall.iloc[0]['k'])
    # print(nElements)

    # ELS_Wall = ELS_Wall[1:]
    # print(ELS_Wall.head())

    # print(ELS_Wall['iPhase'].count()/nElements)

    # print(ELS_Wall['iPhase'].max())
    # import matplotlib.pyplot as plt
    # plt.plot(ELS_Wall['M'], ELS_Wall['Z'])
    # plt.show()

    output['ELU_MISS_Wall'] = pd.read_csv(folderName + "/03-KR_ELU_MISS_Wall.txt",
        names = ["iPhase", "k", "i", "j", "Z", "Md", "Vd", "ph_k", "u_k", "pa_k", "pb_k", "pd_eff", 
            "σpv", "Nvte", "pvG", "pvD", "Nd", "fiG", "fiD", "coG", "coD", "dcG", "dcD", 
            "kaG", "kaD", "kpG", "kpD", "kacG", "kacD", "kpcG", "kpcD", "daG", "daD", "dpG", "dpD"],
        delim_whitespace=True,
        index_col = None)

    # nElements = int(ELU_MISS_Wall.iloc[0]['k'])
    # print(nElements)

    # ELU_MISS_Wall = ELU_MISS_Wall[1:]
    # print(ELU_MISS_Wall.head())

    """
    k: indice du type d’ancrage
    - 1 : tirant
    - 2 : buton
    - 3 : lierne
    - 4 : liaison
    - 5 : raideur en rotation
    - 6 : appui surfacique
    - 7 : dalle
    """

    output['ELS_Reactions'] = pd.read_csv(folderName + "/02-KR_ELS_Reactions.txt",
        names=["iPhase", "k", "i", "Fanc", "Manc"],
        delim_whitespace=True,
        index_col = None)
    # print(ELS_Reactions.head())

    output['ELU_Reactions'] = pd.read_csv(folderName + "/04-KR_ELU_Reactions.txt",
        names=["iPhase", "k", "i", "Fanc", "Manc"],
        delim_whitespace=True,
        index_col = None)
    # print(ELU_Reactions.head())

import json
import xmltodict

folderName = "C:/Users/mnnguyen/Desktop/Etudes/GENTILLY/RIDO/S1_PM_62_TD_Lateral"

filename = folderName + ".K4P"


def objKeyList(obj, KeyList):
    import re
    
    oKeyList = KeyList.split('/')
    # print(oKeyList)
    output = obj
    for key in oKeyList:
        # print(key)
        if re.match(r'\d+', key):
            output = output[int(key)]
        else:
            output = output[key]
    return output


with open(filename, "r") as f:
    contents = f.read()
    # print(contents[:100])
    fileKrea = xmltodict.parse(contents)
    
# print(json.dumps(fileKrea['Project']['ProjectFilePath'], indent=4))
# print(json.dumps(fileKrea['Project']['ProgramVersion'], indent=4))
# print(json.dumps(fileKrea['Project']['ProjectOptions']['MethodeCalculKranz'], indent=4))
# print(json.dumps(fileKrea['Project']['DonneesProjet1']['ProprietesEcran']['CotePiedEcran'], indent=4))
# print(json.dumps(fileKrea['Project']['DonneesProjet1']['ProprietesEcran']['Sections']['SectionEcran']['ProduitInertieSection'], indent=4))
# print(json.dumps(fileKrea['Project']['DonneesProjet1']['CouchesSol']['Soil'][0]['NiveauToitCouche']['Value'], indent=4))


outputList = {
    # logiciel
    'version': 'Project/ProgramVersion',
    # coupe
    # date1
    # date2
    'TN': 'Project/DonneesProjet1/CouchesSol/Soil/0/NiveauToitCouche/Value',
    # h
    # FF
    'sup': 'Project/DonneesProjet1/ProprietesEcran/CoteTeteEcran/Value',
    'inf': 'Project/DonneesProjet1/ProprietesEcran/CotePiedEcran/Value',
    # EE
    # EH
    # EB
    # phasesTest
    # 'unite': '' 
    # ELUsELS
    # 'nPhases': 
    # nNiveaux
    # nButons
    # ficheMeca
    # fck
    # fcd
    # fcda
    # fyd
    # fyda
}

output = dict()
for key in outputList:
    # print(key)
    output[key] = objKeyList(fileKrea, outputList[key])

for key in output.keys():
    print(key, '=', output[key])
# print(output['version'])
# print(output['TN'])


# "B15:B40"

# Dim Doc As Object
# 	Dim Charts As Object
# 	Dim Chart as Object
# 	Dim Rect As New com.sun.star.awt.Rectangle
	
# 	Dim RangeAddress(0) As New com.sun.star.table.CellRangeAddress
	
	
    
# '	Doc = StarDesktop.CurrentComponent
# 	Doc = ThisComponent
	
# 	'Coupes = Doc.Sheets.getByName("Coupes")
#     Paroi = Doc.Sheets.getByName("Paroi")
    
# 	Charts = Doc.Sheets(0).Charts
	
# 	For i = 0 to 2
# 		Chart = Charts.GetByIndex(i).EmbeddedObject
# 		Chart.Diagram.YAxis.Min = round(Paroi.getCellRangeByName(Paroi.getCellRangeByName("C11").String).Value,0)
# 		Chart.Diagram.YAxis.Max = round(Paroi.getCellRangeByName(Paroi.getCellRangeByName("C10").String).Value,0)
# 	Next