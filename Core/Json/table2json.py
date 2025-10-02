# -*- coding: utf-8 -*-

from Core.Json.obj2json import obj2json

def table2json(table, intro, filename):
    	
	listingTxt = '{ \"intro\": \"' + intro + '\",\n'
	listingTxt += '\"table\": [\n'
	for i, row in enumerate(table):
		listingTxt += '['
		for j, ele in enumerate(row):
			if type(ele) is str:
				listingTxt += '"' + ele + '"'
			else:
				listingTxt += str(ele)
			if j < (len(row) - 1):
			    listingTxt += ','
		listingTxt += ']'
		if i < (len(table) - 1):
			listingTxt += ','
		listingTxt += '\n'
	listingTxt += ']}'

	with open(filename, 'w') as out:
		out.write(listingTxt)
	return True