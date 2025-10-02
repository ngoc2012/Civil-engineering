# -*- coding: utf-8 -*-

import sys

def verif(section, charge, err = False, dispoArma = None):
	from BA.bar import bar
	import numpy as np
	from numpy.linalg import inv
	from Core.unite import setUnite
	from BA.Section.output import output

	print("BA/Section/verif/verif:============================================")
	print("BA/Section/verif/verif:Vérification d'une section béton armé à l'" + charge.etat + ": ")
	print("BA/Section/verif/verif:Mx: {:.1f}kN, My: {:.1f}kN, N = {:.1f}kN".format(charge.Mx, charge.My, charge.N))
	# print("Convention de signe: (+) == compression ; (-) == traction")
	
	if (abs(setUnite(charge,'Mx','MNm')) < 0.001) & (abs(setUnite(charge,'My','MNm')) < 0.001) & (abs(setUnite(charge,'N','MN')) < 0.001):
		return(output({
			'Mx': setUnite(charge,'Mx','MNm'),
			'My': setUnite(charge,'My','MNm'),
			'N': setUnite(charge,'N','MN'),
		})) 
	
	
	# section.charge = charge

	# if charge.N < 0.0:
	# 	print(charge.N)
	# Initials values
	e0 = 0.0    # °/oo
	ax = 0.0    # °/oo
	ay = 0.0    # °/oo

	dif = 100
	nb = 0

	arma = section.materiaux.arma
	beton = section.materiaux.beton

	# print(beton.Eb)

	Eb = beton.Eb[charge.etat]
	fyd = arma.fyd[charge.etat]
	fcd = beton.fcd[charge.etat]
	if dispoArma == None:
		Xa0 = []
		Ya0 = []
		Sa0 = []	# m2
		for bar in section.dispo.barList:
			if (bar.effectif > 0.0) & (bar.ratio > 0.0):
				Xa0.append(bar.start.x)
				Ya0.append(bar.start.y)
				Sa0.append(bar.effectif*bar.ratio*bar.section/10000.0)	# m2
	else:
		Xa0 = dispoArma['Xa']	# m
		Ya0 = dispoArma['Ya']	# m
		Sa0 = dispoArma['Sa']	# m2
	
	if ((abs(setUnite(charge,'Mx','MNm')) < 0.001) & (abs(setUnite(charge,'My','MNm')) < 0.001) & (setUnite(charge,'N','MN') < -0.001)):
		out = output()
		out.My =0.0	# kNm
		out.Mx =0.0	# kNm
		out.N = 0.0# kN
		# print(Sa0, sum(Sa0))
		out.faMin = setUnite(charge,'N','MN')/sum(Sa0)	# MPa
		out.faMax = 0.0	# MPa
		out.fbMax = 0.0	# MPa
		out.Xa = []
		out.Ya = []
		out.Sa = []
		out.fa = []

		out.Xb = []
		out.Yb = []
		out.Sb = []
		out.fb = []
		
		print("BA/Section/verif/verif:faMin = {:.2f}".format(out.faMin))

		return out

	if len(Sa0) == 0:
		print ("BA/Section/verif/verif:Il n'y pas d'armatures pour cette section").decode('utf-8')
		raise SystemExit(0)
	
	Xa = np.array(Xa0)
	Ya = np.array(Ya0)
	Sa = np.array(Sa0)	# m2
	Xb = np.array(section.dispo.Xb)
	Yb = np.array(section.dispo.Yb)
	Sb = np.array(section.dispo.sbi)
	fa = np.ones(len(Sa0))
	dfa = fa*arma.Ea	# GPa
	fb = np.ones(len(section.dispo.sbi))
	dfb = fb*Eb	# GPa

	FF = np.array([setUnite(charge,'My','MNm')*section.influence, setUnite(charge,'Mx','MNm')*section.influence, setUnite(charge,'N','MN')*section.influence])

	ea = np.zeros(len(Sa0))
	eb = np.zeros(len(section.dispo.sbi))

	J = np.identity(3)

	# print section.dispo.sbi
	# while (dif>0.001) & (nb<section.boucle) & (max(eb)<10) & (abs(min(ea))<40.0) & (abs(np.linalg.det(J)) > 0.0):
	while (dif>0.001) & (nb<section.boucle) & (abs(np.linalg.det(J)) > 0.0):
		nb += 1
		# ====================================
		# Acier
		
		for i, eaVal in np.ndenumerate(ea):
			if charge.etat in ["QP", "CARA"]:	
				fa[i] = arma.Ea*eaVal		# MN
			elif charge.etat in ["FOND", "ACC"]:
				eue = fyd/arma.Ea	# %o	
				if arma.palier == 'horizontal':
					if abs(eaVal) < eue:
						dfa[i] = arma.Ea
					else:
						dfa[i] = 0
					fa[i] = np.sign(eaVal)*min(arma.Ea*abs(eaVal), fyd)  # MN
				elif arma.palier == 'incline':
					if abs(eaVal) < eue:
						fa[i] = np.sign(eaVal)*min(arma.Ea*abs(eaVal), fyd)	#MPa
						dfa[i] = arma.Ea
					elif abs(eaVal) > arma.eud:
						fa[i] = 0
						dfa[i] = 0
					else:
						fa[i] = np.sign(eaVal)*(fyd+(arma.k-1)*fyd*(abs(eaVal)-eue)/(arma.euk-eue))
						dfa[i] = (arma.k-1)*fyd/(arma.euk-eue)
				else:
					print("Error: Palier " + charge.etat + " n'existe pas")
					raise SystemExit(0)
			else:
				print("Error: Etat limite " + charge.etat + " n'existe pas")
				raise SystemExit(0)
		
		Ja = np.array([[np.dot(Xa*Sa, dfa),	np.dot(Xa*Xa*Sa, dfa),	np.dot(Xa*Ya*Sa, dfa)],
					[	np.dot(Ya*Sa, dfa),	np.dot(Ya*Xa*Sa, dfa),	np.dot(Ya*Ya*Sa, dfa)],
					[	np.dot(Sa, dfa),	np.dot(Xa*Sa, dfa),		np.dot(Ya*Sa, dfa)]])
		
		FFa = np.array([-np.dot(Xa*Sa, fa),	# MNm
						-np.dot(Ya*Sa, fa),	# MNm
						-np.dot(Sa, fa)])	# MN
		# ====================================
		# Béton
		if charge.etat in ["QP", "CARA"]:
			for i, ebVal in np.ndenumerate(eb):
				dfb[i] = Eb	# MPa
				fb[i] = max(ebVal, 0)*Eb	# MPa
		elif beton.diagramme == 'parabole-rectangle':
			#print beton.diagramme
			# Attention:pour ebVal=0, il faut donner une valeur de départ
			for i, ebVal in np.ndenumerate(eb):
				if (ebVal < 0) | (ebVal > beton.ecu2):
					dfb[i] = 0.0	# MPa
					fb[i] = 0.0	# MPa
				elif ebVal > beton.ec2:
					dfb[i] = 0.0	# MPa
					fb[i] = fcd	# MPa
				else:
					dfb[i] = pow(1-ebVal/beton.ec2, (beton.n-1))*beton.n*fcd/beton.ec2	# MPa
					fb[i] = (1-pow(1-ebVal/beton.ec2,beton.n))*fcd	# MPa
		elif beton.diagramme == 'analyse-structurale':
			#print beton.diagramme
			for i, ebVal in np.ndenumerate(eb):
				if (ebVal < 0) | (ebVal > beton.ecu1):
					dfb[i] = 0
					fb[i] = 0
				else:
					neta = ebVal/beton.ec1
					dfb[i] = (-(beton.k-2.0)*neta*neta - 2.0*neta + beton.k)/pow(1+(beton.k-2)*neta, 2)*beton.fcm/beton.ec1 # MPa
					fb[i] = (beton.k*neta - neta*neta)/(1+(beton.k-2.0)*neta)*beton.fcm     # MPa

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
		# 	# print(beton.fcm)
		# 	print("error: {}, max(eb) = {}".format(sys.exc_info()[0], max(eb)))
		# 	# return False

		e0 += de[0]
		ax += de[1]
		ay += de[2]
		ea = e0 + ax*Xa + ay*Ya	# °/oo
		eb = e0 + ax*Xb + ay*Yb	# °/oo
		dif = max(abs(F[0]), abs(F[1]), abs(F[2]))

	# print("Boucles de calculs: ", nb)
	# Centre de gravité des soolicitations
	if abs(ax) > 0.001:
		section.CDGsolli.x = -e0/ax
	if abs(ay) > 0.001:
		section.CDGsolli.y = -e0/ay

	out = output()
	out.My = 1000*(np.dot(Xa*Sa, fa) + np.dot(Xb*Sb, fb))	# kNm
	out.Mx = 1000*(np.dot(Ya*Sa, fa) + np.dot(Yb*Sb, fb))	# kNm
	out.N = 1000*(np.dot(Sa, fa) + np.dot(Sb, fb))			# kN	
	out.eaMin = min(ea)	# %o
	out.ebMax = min(10.0, max(eb))	# %o
	out.faMin = min(fa)	# MPa
	out.faMax = max(fa)	# MPa
	out.fbMax = max(fb)	# MPa
	# out.fbMoy = np.dot(Sb, fb)/sum(Sb)	# MPa
	out.fbMoy = setUnite(charge,'N','MN')*section.influence/sum(Sb)

	out.fbMax = float(out.fbMax)
	out.fbMoy = float(out.fbMoy)
	out.Xa = Xa
	out.Ya = Ya
	out.Sa = Sa
	out.fa = fa

	out.Xb = Xb
	out.Yb = Yb
	out.Sb = Sb
	out.fb = fb
	
	section.deformation.e0 = e0
	section.deformation.ax = ax
	section.deformation.ay = ay
	section.deformation.eaMin = out.eaMin	# %o
	section.deformation.ebMax = out.ebMax	# %o

	i = 0
	for bar in section.dispo.barList:
		if (bar.effectif > 0.0) & (bar.ratio > 0.0):
			section.dispo.barList[i].fa = fa[i]
			i += 1
	
	print("BA/Section/verif/verif:sum(Sb) = {:.5}".format(sum(Sb)))
	print("BA/Section/verif/verif:out.Mx = {:.2f}".format(out.Mx))
	print("BA/Section/verif/verif:out.My = {:.2f}".format(out.My))
	print("BA/Section/verif/verif:out.N = {:.2f}".format(out.N))
	print("BA/Section/verif/verif:out.fbMax = {:.2f}".format(out.fbMax))
	print("BA/Section/verif/verif:out.ebMax = {:.2f}".format(out.ebMax))
	print("BA/Section/verif/verif:out.fbMoy = {:.2f}".format(out.fbMoy))
	print("BA/Section/verif/verif:out.faMin = {:.2f}".format(out.faMin))
	#print("BA/Section/verif/verif:sum(Sb) = {:.4f}".format(sum(Sb)))
	
	# print("BA/Section/verif/verif:faMin = {:.2f}".format(out.faMin))
	# section.output = out
	
	if (dif > 0.001) & err:
		print(dif)
		print("Error : Non convergence")
		if section.errExit:
			raise SystemExit(0)

	return out
