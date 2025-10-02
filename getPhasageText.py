# -*- coding: utf-8 -*-

def getPhasageText(phasage):
	def phaseText(phases):
		txt = "\\begin{itemize}\n"
		for key, value in phases.items():
			txt += "\item " + key + ": " + value + "\n"
		txt +="\end{itemize}"
		return txt
	
	phasageText = "\paragraph{Phase travaux: }\mbox{}\n"
	phasageText += phaseText(phasage['provisoire'])
	# print(phasage['service'].keys())
	if len(phasage['service'].keys()) > 0:
		phasageText += "\paragraph{Phase service: }\mbox{}\n"
		phasageText += phaseText(phasage['service'])
	
	if len(phasage['service ultime'].keys()) > 0:
		phasageText += "\paragraph{Phase service ultime: }\mbox{}\n"
		phasageText += phaseText(phasage['service ultime'])
	
	if len(phasage['accidentel'].keys()) > 0:
		phasageText += "\paragraph{Phase accidentel: }\mbox{}\n"
		phasageText += phaseText(phasage['accidentel'])
	
	return phasageText
