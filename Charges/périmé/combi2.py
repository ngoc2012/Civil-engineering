# -*- coding: utf-8 -*-

import uno

localContext = uno.getComponentContext()
resolver = localContext.ServiceManager.createInstanceWithContext(
				"com.sun.star.bridge.UnoUrlResolver", localContext )
ctx = resolver.resolve( "uno:socket,host=localhost,port=2002;urp;StarOffice.ComponentContext" )

smgr = ctx.ServiceManager  
oDesktop = smgr.createInstanceWithContext( 'com.sun.star.frame.Desktop',ctx)

from com.sun.star.beans import PropertyValue
PropVal = PropertyValue()
PropVal.Name = 'Hidden'
PropVal.Value = True
# C:\Users\NGUYEN\Documents\Luclak
# D:\Desktop\Projets\MORLAND
# C:\Users\mnnguyen\Documents\Luclak\Excel
oDoc = oDesktop.loadComponentFromURL("file:///C:/Users/mnnguyen/Documents/Luclak/Excel/pieu_86_MORLAND.ods", '_blank', 0, (PropVal,))

DataSheets = oDoc.getSheets()
DDCSheet = DataSheets.getByName("DDC")


PieuxSheet = DataSheets.getByName("Pieux")

nom = PieuxSheet.getCellRangeByName(PieuxSheet.getCellRangeByName("U15").String).DataArray
craie = PieuxSheet.getCellRangeByName(PieuxSheet.getCellRangeByName("T15").String).DataArray
sup = PieuxSheet.getCellRangeByName(PieuxSheet.getCellRangeByName("O15").String).DataArray
pl = PieuxSheet.getCellRangeByName(PieuxSheet.getCellRangeByName("P15").String).DataArray
pf = PieuxSheet.getCellRangeByName(PieuxSheet.getCellRangeByName("V15").String).DataArray
Em = PieuxSheet.getCellRangeByName(PieuxSheet.getCellRangeByName("W15").String).DataArray
typeSols = PieuxSheet.getCellRangeByName(PieuxSheet.getCellRangeByName("R15").String).DataArray

oDoc.close(True)


lesTypes = ["argile-limons",   "sable-grave", "craie", "marnes-et-calcaire-marneux", "roche-alteree-et-fragmentee"]
SP1 = []
for i in range(len(nom)):
    SP1.append({"nom" : nom[i][0],  "sup":  sup[i][0],  "pl" : pl[i][0],    "pf" : pf[i][0],   "Em" : Em[i][0],    "qsCoef": 1.0,   "alpha": 1.0000, "craie" : craie[i][0] == 1, "coherent" : False, "typeSol": lesTypes[int(typeSols[i][0])-1],   "ancrage": False})
    # print("{{\"nom\" : \"{}\",  \"sup\":  {},  \"pl\" : {:.2},    \"pf\" : {:.2},   \"Em\" : {:.2},    \"qsCoef\": 1.0,   \"alpha\": 1.0000, \"craie\" : False, \"coherent\" : False, \"typeSol\": \"{}\",   \"ancrage\": False}},".format(
    #     nom[i][0], sup[i][0], pl[i][0], pf[i][0], Em[i][0], lesTypes[int(typeSols[i][0])-1]))

import sys
# C:\Users\mnnguyen\Documents\Luclak\Excel
sys.path.insert(1, "C:\\Users\\mnnguyen\\Documents\\Luclak")

from Pieu.projet import projetPieu

donnees = {
    "coucheList": {
        "SP1": SP1,
    }
}

table = projetPieu(donnees)
