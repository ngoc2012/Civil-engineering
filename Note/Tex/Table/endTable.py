# -*- coding: utf-8 -*-

def endTable(table, valTable, param):

    from Note.Tex.Table.totTable import totTable, totcsvTable
    txt = ""

    if "total" in param.keys():
    	if param['type'] == "table":
    		txt += totTable(valTable, param)
    	elif param['type'] == "csvtable":
    		txt += totcsvTable(table, valTable, param)
    	txt += "	\hline\n"

    if "max" in param.keys():
        from Core.Dict.getList import txt2List
        listing = txt2List(param['max'])

        for i in range(len(param['list'])):
            if i in listing:
                txt += " $" + str(max([row[i] for row in valTable])) + '$ '
            else:
                txt += " "
            
            if i == (len(param['list']) - 1):
                txt += r"\\" + "\n"
            else:
                txt += '&'

    return txt