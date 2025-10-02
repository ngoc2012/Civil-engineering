# -*- coding: utf-8 -*-

class note():
	def __init__(self, values=None):
		from Core.getVal import getVal

		self.nom = ""
		self.dir = ""
		self.txt = ""
		self.chapitres = []
		self.preTermes = None
		self.termes = None
		self.delimiters = None

		self.projet = dict()
		# self.paroi = None
		self.param = dict()
		
		getVal(self, values)
	
	def getTexFigure(self):
		import os.path
		f = open(self.dir + '\\' + self.nom + "_.tex", "r", encoding='utf-8')
		txt = f.read()
		txt = self.getFigure(txt)

		texFile = self.dir + '\\' + self.nom + ".tex"
		# fTex = open(texFile, "w", encoding='cp1252')
		fTex = open(texFile, "w", encoding='utf-8')
		fTex.write(txt)

		# latin1, utf-8
		print("Tex file created: %s " % texFile)

	def getTex(self):
		import os.path
		for chapitre in self.chapitres:
			# if self.preTermes != None:
			# 	chapitre = self.getPreTermes(chapitre)

			# Check preload file
			filename = chapitre.split('.')
			# print(filename)
			if len(filename) > 1:
				if filename[1] == "fmt":
					self.txt += "%&chapitres/" + filename[0] + "\n"
			else:
				filename = self.dir + '/chapitres/' + chapitre + '.tex'
				if os.path.isfile(filename):
					f = open(filename, "r", encoding='utf-8')
					txt = f.read()
					# print(txt)
					if self.preTermes != None:
						txt = self.getPreTermes(txt)
						txt = self.getSection(txt)
					txt = self.getSeries(txt)
					txt = self.getVariable(txt)
					# Write to txt
					# self.txt += "% ================================================\n"
					# # self.txt += "% Chapitre: " + chapitre.encode('utf8')	# encode('utf8') Because JSON string format
					# self.txt += "% Chapitre: " + chapitre
					# self.txt += "\n\n"
					self.txt += txt
					self.txt += "\n\n"
				else:
					print("File not found: %s " % filename)
			
		
		# ! End of tex file
		self.txt += "\n\n"
		# self.txt += r"\end{document}"

		texFile = self.dir + '\\' + self.nom + "_.tex"
		# fTex = open(texFile, "w", encoding='cp1252')
		fTex = open(texFile, "w", encoding='utf-8')
		fTex.write(self.txt)

		# latin1, utf-8
		print("Tex file created: %s " % texFile)

	def getPdf(self):
		from Note.Tex.img import pdf2img
		# if self.param['img']['execute']:
		# 	from threading import Thread
		# 	thread = Thread(target=pdf2img(self.param['img']['list']))
		# 	thread.start()

		# print(self.projet)
		
		from threading import Thread

		if self.param['tex']:
			# thread = Thread(target=self.getTex)
			# thread.start()
			if 'texFigure' not in self.param.keys():
				self.getTex()
		if self.param['pdf']['execute']:
			from Note.Tex.latex import createPdf
			thread = Thread(target=createPdf(self.dir, self.nom, self.param['pdf']['mode']))
			thread.start()
			if "compile" in self.param['pdf']:
				for i in range(self.param['pdf']['compile'] - 1):
					thread = Thread(target=createPdf(self.dir, self.nom, self.param['pdf']['mode']))
					thread.start()
			# thread = Thread(target=createPdf(self.dir, self.nom, self.param['pdf']['mode']))
			# thread.start()

			# createPdf(self.dir, self.nom, self.param['pdf']['mode'])
			# createPdf(self.dir, self.nom, self.param['pdf']['mode'])

		# if self.param['tex'] & self.param['pdf']['execute']:
		# 	# ! Wait until the tex file is created completely
		# 	from threading import Thread
		# 	# print("note->getPdf_>getTex", self.nom)
		# 	thread = Thread(target=self.getTex)
		# 	thread.start()

		# 	# Create the pdf
		# 	# print("note->getPdf", self.nom)
		# 	from Note.Tex.latex import createPdf
		# 	if self.param['merge']['execute']:
		# 		thread = Thread(target=createPdf(self.dir, self.nom, self.param['pdf']['mode']))
		# 		thread.start()
		# 	else:
		# 		createPdf(self.dir, self.nom, self.param['pdf']['mode'])
			
		# elif self.param['tex']:
		# 	# print("note->getPdf->Tex", self.nom)
		# 	self.getTex()
		# elif self.param['pdf']['execute']:
		# 	from Note.Tex.latex import createPdf
		# 	if self.param['merge']['execute']:
		# 		thread = Thread(target=createPdf(self.dir, self.nom, self.param['pdf']['mode']))
		# 		thread.start()
		# 	else:
		# 		createPdf(self.dir, self.nom, self.param['pdf']['mode'])

		if self.param['merge']['execute']:
			# print("self.param['merge']['execute']")
			from PyPDF2 import PdfFileMerger

			pdfs = self.param['merge']['list']

			merger = PdfFileMerger(strict=False)

			for pdf in pdfs:
				merger.append(pdf)

			merger.write(self.param['merge']['output'])

			merger.close()
			print("Pdf file merged (merged): %s " % self.param['merge']['output'])

	# def getNumber(self, txt):
	# 	from Note.Tex.texTermes import texNumber
	# 	import re

	# 	return re.sub(r"-?\d+(\.\d*)?((e|E)(\+|-)\d+)?", lambda func: texNumber(func, self), txt)
	# def getSection(self, txt):
	# 	lines = []
	# 	inSection = False
	# 	getLine = False

	# 	for line in txt.split("\n"):
	# 		if not inSection:
	# 			if (line[:7] != r"% start") & (line[:10] != r"% notstart"):
	# 				lines.append(line)
	# 		else:
	# 			if getLine:
	# 				lines.append(line)

	# 		if line[:7] == r"% start":
	# 			# print(line)
	# 			t = line[9:].split(",")
	# 			# print(termes[1].split(","))
	# 			# print(self.preTermes[termes[0]])
	# 			if self.preTermes[t[0]] in t:
	# 				getLine = True
	# 			else:
	# 				getLine = False
	# 			inSection = True

	# 		if line[:10] == r"% notstart":
	# 			# print(line)
	# 			# print(line[18:])
	# 			t = line[11:].split(",")
	# 			# print("notstart", t)
	# 			# print(self.preTermes[t[0]])
	# 			if self.preTermes[t[0]] in t:
	# 				getLine = False
	# 			else:
	# 				getLine = True
	# 			# print(getLine)
	# 			inSection = True
				
	# 		if line[:5] == r"% end":
	# 			# print(line)
	# 			inSection = False
		
	# 	# Check error
	# 	if inSection:
	# 		print("Error: No end section")
	# 		raise SystemExit(0)

	# 	return "\n".join(lines)

	def getSection(self, txt):
		lines = []
		getLine = []

		for line in txt.split("\n"):
			if len(getLine) == 0:
				if (line[:7] != r"% start") & (line[:10] != r"% notstart"):
					lines.append(line)
			else:
				# if getLine[-1]:
				valid = True
				for g in getLine:
					valid = valid & g
				# if getLine[0]:
				if valid:
					lines.append(line)

			if line[:7] == r"% start":
				# print(line)
				t = line[8:].split(",")
				# print(t)
				# print(self.preTermes[termes[0]])
				if self.preTermes[t[0]] in t:
					getLine.append(True)
				else:
					getLine.append(False)

			if line[:10] == r"% notstart":
				# print(line)
				# print(line[18:])
				t = line[11:].split(",")
				# print("notstart", t)
				# print(self.preTermes[t[0]])
				if self.preTermes[t[0]] in t:
					getLine.append(False)
				else:
					getLine.append(True)
				
			if line[:5] == r"% end":
				if len(getLine) > 0:
					del getLine[-1]
		
		# Check error
		if len(getLine) > 0:
			print("Error: No end section")
			raise SystemExit(0)

		return "\n".join(lines)


	def getPreTermes(self, txt):
		from Note.Tex.texTermes import texPreTermes
		import re

		pattern= r'<<<([a-zA-Z0-9_]+)>>>'
		# pattern= r'<<<(\S+)>>>'
		return re.sub(pattern, lambda func: texPreTermes(func, self), txt)
		# return txt
		
	def getSeries(self, txt):
		
		from Note.Tex.texTermes import texTermes
		import re

		# =====================================
		# table
		# pattern = self.delimiters['series'][0] + r'(\w+)' + self.delimiters['series'][1]
		pattern= r'{{(\S+)}}(\[\S+\])?'
		return re.sub(pattern, lambda func: texTermes(func, self), txt)
	
	def getVariable(self, txt):
		
		from Note.Tex.texTermes import texVariable
		import re

		# =====================================
		# table
		# pattern = self.delimiters['variable'][0] + r"[(\w+)(\['(\w+)'\])(\[(\w+)\])(\.\w+)]" + self.delimiters['variable'][1]
		# print(self.delimiters['variable'][0], self.delimiters['variable'][1])
		# pattern = specialCharacter(self.delimiters['variable'][0]) + r'(\w+)' + specialCharacter(self.delimiters['variable'][1])
		# pattern= r'\[\[(\w+)\]\]'
		# pattern= r'\[{(\w+)}\]'
		pattern= r'\[{(\S+)}\]'
		# print(pattern)
		return re.sub(pattern, lambda func: texVariable(func, self), txt)

	def getFigure(self, txt):
		
		from Note.Tex.texTermes import texTermes
		import re

		# =====================================
		# table
		# pattern = self.delimiters['variable'][0] + r"[(\w+)(\['(\w+)'\])(\[(\w+)\])(\.\w+)]" + self.delimiters['variable'][1]
		# print(self.delimiters['variable'][0], self.delimiters['variable'][1])
		# pattern = specialCharacter(self.delimiters['variable'][0]) + r'(\w+)' + specialCharacter(self.delimiters['variable'][1])
		# pattern= r'\[\[(\w+)\]\]'
		# pattern= r'\[{(\w+)}\]'
		pattern= r'\<{(\S+)}\>(\[\S+\])?'
		# print(pattern)
		return re.sub(pattern, lambda func: texTermes(func, self), txt)

def specialCharacter(txt):
	txt0 = ""
	for i in txt:
		if i in ['[', ']']:
			txt0 += "\\"
		txt0 += i
	return txt0
