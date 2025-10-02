# -*- coding: utf-8 -*-

def dict2csv(obj, filename):
	txt = ','.join(obj[0].keys())
	txt += '\n'
	for o in obj:
	    txt += ','.join([str(item) for key, item in o.items()])
	    txt += '\n'
		
	with open(filename, "w") as f:
		f.write(txt)

	print("File csv: %s created" % filename)