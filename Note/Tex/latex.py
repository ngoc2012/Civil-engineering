# -*- coding: utf-8 -*-

import os

def writeContent(dirName, fileName, content, deleteTex = False):

	# print content
	print("======================================================================")
	# 'C://Users//mnnguyen//Desktop//cover.tex'

	texFile = dirName + '//' + fileName + '.tex'
	logFile = dirName + '//' + fileName + '.log'

	with open(texFile,'w') as f:
		f.write(content)

	if deleteTex:
		os.unlink(texFile)
		os.unlink(logFile)
	else:
		print(texFile + " is created.")

def createPdf(dirName, texFile, mode = []):
	import subprocess
	pdfFile = dirName + '//' + texFile + '.pdf'

	# from Core.filename import python2win, win2python
	# # r'C:\Users\mnnguyen\Desktop'

	# cmd = ['pdflatex', '-interaction', 'batchmode', '-output-directory', dirName, texFile]
	# print(mode)
	cmd = ['pdflatex'] + mode + ['-output-directory', dirName, texFile]
	# cmd = ['pdflatex', pdfFile]
	proc = subprocess.Popen(cmd)
	proc.communicate()

	retcode = proc.returncode
	if not retcode == 0:
		if os.path.isfile(pdfFile):
			os.unlink(pdfFile)
		
		raise ValueError('Error {} executing command: {}'.format(retcode, ' '.join(cmd)))
	else:
		print(pdfFile + " is created.")

	