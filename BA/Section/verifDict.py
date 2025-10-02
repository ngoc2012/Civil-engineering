# -*- coding: utf-8 -*-

import sys

def verifDict(section, charge, err = False, dispoArma = None):
	from BA.bar import bar
	import numpy as np
	from numpy.linalg import inv
	from Core.unite import setUnite

	# print("\n============================================")
	# print("Vérification d'une section béton armé à l'" + getEtat(charge['etat']) + ": ").decode('utf-8')
	# print("Convention de signe: (+) == compression ; (-) == traction")
	
	# if (abs(setUnite(charge,'Mx','MNm')) < 0.001) & (abs(setUnite(charge,'My','MNm')) < 0.001) & (abs(setUnite(charge,'N','MN')) < 0.001):
	# 	return(output({
	# 		'Mx': setUnite(charge,'Mx','MNm'),
	# 		'My': setUnite(charge,'My','MNm'),
	# 		'N': setUnite(charge,'N','MN'),
	# 	})) 
	
	# section.charge = charge

	# if charge.N < 0.0:
	# 	print(charge.N)
	# Initials values
	e0 = 0.0    # °/oo
	ax = 0.0    # °/oo
	ay = 0.0    # °/oo

	dif = 100
	nb = 0

	arma = section['materiaux']['arma']
	beton = section['materiaux']['beton']

	# print(beton.Eb)

	Eb = beton['Eb'][charge['etat']]
	fyd = arma['fyd'][charge['etat']]
	fcd = beton['fcd'][charge['etat']]

	# print("BA/Section/verifDict, fcd=", fcd)
	
	Xa = np.array([s['x'] - section['cdg']['x'] for s in section['arma']])
	Ya = np.array([s['y'] - section['cdg']['y'] for s in section['arma']])
	Sa = np.array([s['section']*s['effectif'] for s in section['arma']])	# m2
	Xb = np.array([s['x'] - section['cdg']['x'] for s in section['beton']])
	Yb = np.array([s['y'] - section['cdg']['y'] for s in section['beton']])
	Sb = np.array([s['section'] for s in section['beton']])

	fa = np.ones(len(Sa))
	dfa = fa*arma['Ea']	# GPa
	fb = np.ones(len(Sb))
	dfb = fb*Eb	# GPa

	FF = np.array([charge['My']/1000.0, charge['Mx']/1000.0, charge['N']/1000.0])

	ea = np.zeros(len(Sa))
	eb = np.zeros(len(Sb))

	J = np.identity(3)

	# print section.dispo.sbi
	# while (dif>0.001) & (nb<section.boucle) & (max(eb)<10) & (abs(min(ea))<40.0) & (abs(np.linalg.det(J)) > 0.0):
	while (dif > 0.001) & (nb < section['boucle']) & (abs(np.linalg.det(J)) > 0.0):
		nb += 1
		# ====================================
		# Acier
		
		for i, eaVal in np.ndenumerate(ea):
			if charge['etat'] in ["QP", "CARA"]:	
				fa[i] = arma['Ea']*eaVal		# MN
			elif charge['etat'] in ["FOND", "ACC"]:
				eue = fyd/arma['Ea']	# %o	
				if arma['palier'] == 'horizontal':
					if abs(eaVal) < eue:
						dfa[i] = arma['Ea']
					else:
						dfa[i] = 0
					fa[i] = np.sign(eaVal)*min(arma['Ea']*abs(eaVal), fyd)  # MN
				elif arma['palier'] == 'incline':
					if abs(eaVal) < eue:
						fa[i] = np.sign(eaVal)*min(arma['Ea']*abs(eaVal), fyd)	#MPa
						dfa[i] = arma['Ea']
					elif abs(eaVal) >  0.9*arma['euk']: # eud = 0.9*euk
						fa[i] = 0
						dfa[i] = 0
					else:
						fa[i] = np.sign(eaVal)*(fyd+(arma['k']-1)*fyd*(abs(eaVal)-eue)/(arma['euk']-eue))
						dfa[i] = (arma['k']-1)*fyd/(arma['euk']-eue)
				else:
					print("Error: Palier " + charge['etat'] + " n'existe pas")
					raise SystemExit(0)
			else:
				print("Error: Etat limite " + charge['etat'] + " n'existe pas")
				raise SystemExit(0)
		
		Ja = np.array([[np.dot(Xa*Sa, dfa),	np.dot(Xa*Xa*Sa, dfa),	np.dot(Xa*Ya*Sa, dfa)],
					[	np.dot(Ya*Sa, dfa),	np.dot(Ya*Xa*Sa, dfa),	np.dot(Ya*Ya*Sa, dfa)],
					[	np.dot(Sa, dfa),	np.dot(Xa*Sa, dfa),		np.dot(Ya*Sa, dfa)]])
		
		FFa = np.array([-np.dot(Xa*Sa, fa),	# MNm
						-np.dot(Ya*Sa, fa),	# MNm
						-np.dot(Sa, fa)])	# MN
		# ====================================
		# Béton
		if charge['etat'] in ["QP", "CARA"]:
			for i, ebVal in np.ndenumerate(eb):
				dfb[i] = Eb	# MPa
				fb[i] = max(ebVal, 0)*Eb	# MPa
		elif beton['diagramme'] == 'parabole-rectangle':
			#print beton['diagramme']
			# Attention:pour ebVal=0, il faut donner une valeur de départ
			for i, ebVal in np.ndenumerate(eb):
				if (ebVal < 0) | (ebVal > beton['ecu2']):
					dfb[i] = 0.0	# MPa
					fb[i] = 0.0	# MPa
				elif ebVal > beton['ec2']:
					dfb[i] = 0.0	# MPa
					fb[i] = fcd	# MPa
				else:
					dfb[i] = pow(1-ebVal/beton['ec2'], (beton['n']-1))*beton['n']*fcd/beton['ec2']	# MPa
					fb[i] = (1-pow(1-ebVal/beton['ec2'],beton['n']))*fcd	# MPa
		elif beton['diagramme'] == 'analyse-structurale':
			#print beton['diagramme']
			for i, ebVal in np.ndenumerate(eb):
				if (ebVal < 0) | (ebVal > beton['ecu1']):
					dfb[i] = 0
					fb[i] = 0
				else:
					neta = ebVal/beton['ec1']
					dfb[i] = (-(beton['k']-2.0)*neta*neta - 2.0*neta + beton['k'])/pow(1+(beton['k']-2)*neta, 2)*beton['fcm']/beton['ec1'] # MPa
					fb[i] = (beton['k']*neta - neta*neta)/(1+(beton['k']-2.0)*neta)*beton['fcm']     # MPa

		Jb = np.array([[np.dot(Xb*Sb, dfb),	np.dot(Xb*Xb*Sb, dfb),	np.dot(Xb*Yb*Sb, dfb)],
					[	np.dot(Yb*Sb, dfb),	np.dot(Yb*Xb*Sb, dfb),	np.dot(Yb*Yb*Sb, dfb)],
					[	np.dot(Sb, dfb),	np.dot(Xb*Sb, dfb),		np.dot(Yb*Sb, dfb)]])
		
		FFb = np.array([-np.dot(Xb*Sb, fb),	# MNm
						-np.dot(Yb*Sb, fb),	# MNm
						-np.dot(Sb, fb)])	# MN

		J = Ja + Jb
		F = FFa + FFb + FF	# [MNm, MNm, MN]

		if (abs(np.linalg.det(J)) > 0.0):
			de = np.dot(inv(J), F)
		# try:
		# 	de = np.dot(inv(J), F)
		# except:
		# 	# print(Jb)
		# 	print(dfb)
		# 	# print(beton['fcm'])
		# 	print("error: {}, max(eb) = {}".format(sys.exc_info()[0], max(eb)))
		# 	# return False

		e0 += de[0]
		ax += de[1]
		ay += de[2]
		ea = e0 + ax*Xa + ay*Ya	# °/oo
		eb = e0 + ax*Xb + ay*Yb	# °/oo
		dif = max(abs(F[0]), abs(F[1]), abs(F[2]))

	# # print("Boucles de calculs: ", nb)
	# # Centre de gravité des soolicitations
	# if abs(ax) > 0.001:
	# 	section.CDGsolli.x = -e0/ax
	# if abs(ay) > 0.001:
	# 	section.CDGsolli.y = -e0/ay

	# print(sum(Xb*Sb)/sum(Sb), sum(Yb*Sb)/sum(Sb))

	out = dict()
	out['My'] = 1000*(np.dot(Xa*Sa, fa) + np.dot(Xb*Sb, fb))	# kNm
	out['Mx'] = 1000*(np.dot(Ya*Sa, fa) + np.dot(Yb*Sb, fb))	# kNm
	out['N'] = 1000*(np.dot(Sa, fa) + np.dot(Sb, fb))			# kN	
	out['eaMin'] = min(ea)	# %o
	out['ebMax'] = min(10.0, max(eb))	# %o
	out['faMin'] = min(fa)	# MPa
	out['faMax'] = max(fa)	# MPa
	out['fbMax'] = max(fb)	# MPa
	out['fbMoy'] = np.dot(Sb, fb)/sum(Sb)	# MPa

	out['Xa'] = Xa
	out['Ya'] = Ya
	out['Sa'] = Sa
	out['fa'] = fa

	out['Xb'] = Xb
	out['Yb'] = Yb
	out['Sb'] = Sb
	out['fb'] = fb

	# print("BA/Section/verif/verif:sum(Sb) = {:.5}".format(sum(Sb)))
	# print("BA/Section/verif/verif:out.Mx = {:.2f}".format(out['Mx']))
	# print("BA/Section/verif/verif:out.My = {:.2f}".format(out['My']))
	# print("BA/Section/verif/verif:out.N = {:.2f}".format(out['N']))
	# print("BA/Section/verif/verif:out.fbMax = {:.2f}".format(out['fbMax']))
	# print("BA/Section/verif/verif:out.fbMoy = {:.2f}".format(out['fbMoy']))
	# print("BA/Section/verif/verif:sum(Sb) = {:.4f}".format(sum(Sb)))
	# print("BA/Section/verif/verif:faMin = {:.2f}".format(out['faMin']))
	
	if (dif > 0.001) & err:
		print(dif)
		print("Error : Non convergence")
		if section.errExit:
			raise SystemExit(0)

	return out
