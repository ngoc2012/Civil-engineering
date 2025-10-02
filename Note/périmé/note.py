# -*- coding: utf-8 -*-

def getTermes(param, data, txt):
	
	from Note.Tex.texTermesDict import texTermesDict
	import re

	# =====================================
	# table
	pattern = param['delimiters'][0] + r'(\w+)' + param['delimiters'][1]
	
	from Core.importJson import importJson
	termes = importJson(param['folder'] + '/' + param['termes'])

	from Core.groupeJson import groupeJson
	termes = groupeJson(termes)

	# print(termes['contrainteBetonR49bisPMC1'])

	return re.sub(pattern, lambda func: texTermesDict(func, termes, data), txt)
	# except:
	# 	# print()
	# 	# print("Unexpected error with %s : %s" % (txt, sys.exc_info()[0]))
	# 	print("Unexpected error with: ", txt)

	# pattern = r'\\python{(\w+(\.\w+)*)}'
	
	# # ? Test to see the match object
	# # regex = re.compile(pattern, re.IGNORECASE)
	# # for match in regex.finditer(txt):
	# # 	print "%s: %s %s" % (match.start(), match.group(0), match.group(1))
	
	# # ? As has been mentioned, when re.sub calls your function, it only passes one argument to it.
	# # ? If you want to pass additional arguments, you should wrap your function up in a lambda expression.
	# from Note.Tex.termeRepl import termeRepl
	# return re.sub(pattern, lambda func: termeRepl(func, param), txt)

def getTex(param, data):
	import os.path
	noteTxt = ""
	for chapitre in param['chapitres']:
		# Check preload file
		filename = chapitre.split('.')
		# print(filename)
		if len(filename) > 1:
			if filename[1] == "fmt":
				noteTxt += "%&chapitres/" + filename[0] + "\n"
		else:
			filename = param['folder'] + '/chapitres/' + chapitre + '.tex'
			if os.path.isfile(filename):
				f = open(filename, "r")
				txt = f.read()
				# print(txt)
				txt = getTermes(param, data, txt)
				noteTxt += txt
				noteTxt += "\n\n"
			else:
				print("File not found: %s " % filename)
		
	
	# ! End of tex file
	noteTxt += "\n\n"
	# noteTxt += r"\end{document}"

	texFile = param['folder'] + '/' + param['nom'] + ".tex"
	fTex = open(texFile, "w")
	fTex.write(noteTxt)

	print("Tex file created: %s " % texFile)

def getImg(param):
	from Note.Tex.img import pdf2img
	if param['img']['execute']:
		from threading import Thread
		thread = Thread(target=pdf2img(param['img']['list']))
		thread.start()

def note(param, data):

	# if param['tex'] & param['pdf']:
	# 	# ! Wait until the tex file is created completely
	# 	from threading import Thread
	# 	thread = Thread(target=getTex(param, data))
	# 	thread.start()

	# 	# Create the pdf
	# 	from Note.Tex.latex import createPdf
	# 	if param['merge']:
	# 		thread = Thread(target=createPdf(param['folder'], param['nom'], param['pdfMode']))
	# 		thread.start()
	# 	else:
	# 		createPdf(param['folder'], param['nom'], param['pdfMode'])
		
	# elif param['tex']:
	# 	getTex(param, data)
	
	# if param['merge']:
	# 	# print("param['merge']['execute']")
	# 	from PyPDF2 import PdfFileMerger

	# 	pdfs = param['merge']['list']

	# 	merger = PdfFileMerger(strict=False)

	# 	for pdf in pdfs:
	# 		merger.append(pdf)

	# 	merger.write(param['merge']['output'])

	# 	merger.close()
	# 	print("Pdf file merged (merged): %s " % param['merge']['output'])


	# if param['img']['execute']:
	# 	from threading import Thread
	# 	thread = Thread(target=pdf2img(param['img']['list']))
	# 	thread.start()
	
	if param['pdf']['execute']:
		# ! Wait until the tex file is created completely
		from threading import Thread
		thread = Thread(target=getTex)
		thread.start()

		# Create the pdf
		from Note.Tex.latex import createPdf
		if param['merge']['execute']:
			thread = Thread(target=createPdf(param['folder'], param['nom'], param['pdf']['mode']))
			thread.start()
		else:
			createPdf(param['folder'], param['nom'], param['pdf']['mode'])
		
	elif param['tex']:
		getTex()
	
	if param['merge']['execute']:
		# print("param['merge']['execute']")
		from PyPDF2 import PdfFileMerger

		pdfs = param['merge']['list']

		merger = PdfFileMerger(strict=False)

		for pdf in pdfs:
			merger.append(pdf)

		merger.write(param['merge']['output'])

		merger.close()
		print("Pdf file merged (merged): %s " % param['merge']['output'])

