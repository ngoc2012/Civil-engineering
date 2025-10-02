# -*- coding: utf-8 -*-

def verifDict(param, section, bars, charge, beton, arma, err = False, dispoArma = None):
	import numpy as np
	from numpy.linalg import inv

	# Initials values
	e0 = 0.0    # °/oo
	ax = 0.0    # °/oo
	ay = 0.0    # °/oo

	dif = 100
	nb = 0

	# print(beton.Eb)

	Eb = beton['Eb'][charge['etat']]
	fyd = arma['fyd'][charge['etat']]
	fcd = beton['fcd'][charge['etat']]
	
	Xa = np.array([s['x'] - section['cdg'][0] for s in bars])
	Ya = np.array([s['y'] - section['cdg'][1] for s in bars])
	Sa = np.array([s['section']/10000.0 for s in bars])	# m2
	Xb = np.array([s[0] - section['cdg'][0] for s in section['centre']])
	Yb = np.array([s[1] - section['cdg'][1] for s in section['centre']])
	Sb = np.array(section['surface'])

	fa = np.ones(len(Sa))
	dfa = fa*arma['Ea']	# GPa
	fb = np.ones(len(Sb))
	dfb = fb*Eb	# GPa

	FF = np.array([charge['My']/1000.0*param['influence'], charge['Mx']/1000.0*param['influence'], charge['N']/1000.0*param['influence']])

	ea = np.zeros(len(Sa))
	eb = np.zeros(len(Sb))

	J = np.identity(3)

	while (dif > 0.001) & (nb < param['boucle']) & (abs(np.linalg.det(J)) > 0.0):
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

		e0 += de[0]
		ax += de[1]
		ay += de[2]
		ea = e0 + ax*Xa + ay*Ya	# °/oo
		eb = e0 + ax*Xb + ay*Yb	# °/oo
		dif = max(abs(F[0]), abs(F[1]), abs(F[2]))

	out = dict()
	out['CDGsolli'] = dict()
	# Centre de gravité des soolicitations
	if abs(ax) > 0.001:
		out['CDGsolli']['x'] = -e0/ax
	if abs(ay) > 0.001:
		out['CDGsolli']['y'] = -e0/ay

	# print(sum(Xb*Sb)/sum(Sb), sum(Yb*Sb)/sum(Sb))

	out['My'] = 1000*(np.dot(Xa*Sa, fa) + np.dot(Xb*Sb, fb))	# kNm
	out['Mx'] = 1000*(np.dot(Ya*Sa, fa) + np.dot(Yb*Sb, fb))	# kNm
	out['N'] = 1000*(np.dot(Sa, fa) + np.dot(Sb, fb))			# kN	
	# out['eaMin'] = min(ea)	# %o
	# out['ebMax'] = min(10.0, max(eb))	# %o
	# out['faMin'] = min(fa)	# MPa
	# out['faMax'] = max(fa)	# MPa
	# out['fbMax'] = max(fb)	# MPa
	out['Xa'] = Xa
	out['Ya'] = Ya
	out['Sa'] = Sa
	out['fa'] = fa
	out['ea'] = ea	# %o

	out['Xb'] = Xb
	out['Yb'] = Yb
	out['Sb'] = Sb
	out['fb'] = fb
	out['eb'] = eb	# %o

	if (dif > 0.001) & err:
		print(dif)
		print("Error : Non convergence")
		if section.errExit:
			raise SystemExit(0)

	return out
