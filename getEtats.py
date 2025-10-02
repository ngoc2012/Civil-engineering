# -*- coding: utf-8 -*-

def getEtats(paroiParam, phases):

	phasage = {'provisoire' : {}, 'service': {}, 'service ultime': {}, 'accidentel': {}}

	from Core.Dict.getList import list2txt

	etats = {
		etat: {
			'nom': etat,
			'phasesTxt': list2txt(paroiParam[etat]),
			'phases': paroiParam[etat],
			'niveau': [],
	} for etat in ['CARA', 'EB', 'EC', 'EH', 'EE', 'FOND', 'ACC'] if etat in paroiParam.keys()}

	service = []

	# print(etats.keys())
	# print(etats)
	for e, etat in etats.items():
		if e in ['CARA', 'EB', 'EC', 'EH', 'EE']:
			for phase in phases:
				if phase['id'] in etat['phases']:
					service.append(phase['id'])
					

		# if e in ['CARA', 'EB', 'EC', 'EH', 'EE']:
		# 	for phase in phases:
		# 		if phase['id'] in etat['phases']:
		# 			service.append(phase['id'])
		# 			phasage['service']['Phase ' + str(phase['id'])] = phase['description']
		# elif e == 'FOND':
		# 	if len(service) == 0:
		# 		for phase in phases:
		# 			if (phase['id'] in etat['phases']):
		# 				phasage['provisoire']['Phase ' + str(phase['id'])] = phase['description']
		# 	else:
		# 		for phase in phases:
		# 			if (phase['id'] in etat['phases']) & (phase['id'] < min(service)):
		# 				phasage['provisoire']['Phase ' + str(phase['id'])] = phase['description']
		# 		for phase in phases:
		# 			if (phase['id'] in etat['phases']) & (phase['id'] > max(service)):
		# 				phasage['service ultime']['Phase ' + str(phase['id'])] = phase['description']

		# if e == "ACC":
		# 	for phase in phases:
		# 		if phase['id'] in etat['phases']:
		# 			phasage['accidentel']['Phase ' + str(phase['id'])] = phase['description']

		for p in ['Mmax', 'Mmin', 'Vmax', 'Vmin', 'buteeSol1', 'buteeSol2', 'dMax', 'dTeteMax', 'p1Vmax', 'kranz']:
			# if etat['phases'] == [0]:
			# if len(etat['phases']) == 0:
			if len(paroiParam[e]) == 0:
				etat[p] = 0
			else:
				phases0 = [phase[p] for phase in phases if (phase['id'] in etat['phases']) & (p in phase.keys())]
				if len(phases0) > 0:
					if p in ['Mmin', 'Vmin', 'kranz']:
						etat[p] = min(phases0)
					else:
						etat[p] = max(phases0)
		# print(etat)
	for phase in phases:
		if phase['id'] in service:
			phasage['service']['Phase ' + str(phase['id'])] = phase['description']

		if len(service) == 0:
			if (phase['id'] in etats['FOND']['phases']):
				phasage['provisoire']['Phase ' + str(phase['id'])] = phase['description']
		else:
			if (phase['id'] in etats['FOND']['phases']) & (phase['id'] < min(service)):
				phasage['provisoire']['Phase ' + str(phase['id'])] = phase['description']
			if (phase['id'] in etats['FOND']['phases']) & (phase['id'] > max(service)):
				phasage['service ultime']['Phase ' + str(phase['id'])] = phase['description']
		
		if "ACC" in etats.keys():
			if phase['id'] in etats['ACC']['phases']:
				phasage['accidentel']['Phase ' + str(phase['id'])] = phase['description']


	# service = 
	# for phase in phases:
	# 	if e in ['CARA', 'EB', 'EC', 'EH', 'EE']:

	return etats, phasage
