# -*- coding: utf-8 -*-

def table2ods(table, filename, sheet):
	
    from collections import OrderedDict
    data = OrderedDict()

    data.update({sheet: table})

    from pyexcel_ods import save_data
    try:
        save_data(filename, data)
    except:
        print("******* Error: le fichier " + filename + ' est ouvert ************')