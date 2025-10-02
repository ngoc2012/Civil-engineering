# -*- coding: utf-8 -*-

def termeRepl(matchobj, note):
	import os.path
	from importlib import import_module

	# Exemple: \python{tableEffortsButonsTotaux}
	# print "%s: %s %s" % (matchobj.start(), matchobj.group(0), matchobj.group(1))

	if matchobj.group(1) in note.termes.keys():
		txt = note.termes[matchobj.group(1)]
		return txt.encode('utf8')		# encode('utf8') Because JSON string format
	else:
		# # If the result is a file tex:
		# if re.match(r'\w+\.tex', txt):
		# If exists a file with this name in "files" folder
		fileTex = note.dir + '\\files\\' + matchobj.group(1) + ".tex"
		filePy = note.dir + '\\files\\' + matchobj.group(1) + ".py"
		if os.path.isfile(fileTex):
			f = open(fileTex, "r")
			return f.read()
		elif os.path.isfile(filePy):
			module = import_module( note.module + matchobj.group(1))
			func = getattr(module, matchobj.group(1))
			return func(note)
		else:
			print("File not found: %s or %s" % (fileTex, filePy))
			return ''
