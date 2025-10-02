# -*- coding: utf-8 -*-

def table2ODS(table, filename, sheetname):

	from Core.attr import getChildAttr
	
	from collections import OrderedDict
	data = OrderedDict()
	data.update({sheetname: table})
	
	from pyexcel_ods import save_data
	save_data(filename, data)