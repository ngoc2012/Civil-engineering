# -*- coding: utf-8 -*-

def phase(charge0, eleList):
	from numpy import array, dot, add, eye
	from numpy.linalg import inv, multi_dot

	# print(charge0.N, charge0.Mx, "phase")

	MTT1 = eye(4)
	# print MTT1
	constant = array([[0.0],[0.0],[0.0],[0.0]])
	# * ===============================================================
	# TODO: Calculer les déplacements en tête (voir équation de base)
	# print("Pieu/Sollicitation/phase/charge0: etat: {}, Fx={:.1f}, Mx={:.1f}, N={:.1f}, z={:.1f}".format(charge0.etat, charge0.Fx, charge0.Mx, charge0.N, charge0.pos.z))

	# ? Calculer de bas en haut
	for i in range(len(eleList)):
		ele = eleList[len(eleList) - i - 1]
		# * ===============================================================
		# TODO: Calculer la raideur frontale initiale
		ele.getKh(charge0.etat)

		# * ===============================================================
		# TODO: MTT1, Matrix de transfert des sollicitations internes inférieures
		# ? product(MTT1_n, MTT1_(n-1), ..., MTT1_(i+1))
		MTT1p = MTT1
		
		# ? product(MTT1_n, MTT1_(n-1), ..., MTT1_(i+1), MTT1_i)
		MTT1 = multi_dot([MTT1, ele.invMT2 , ele.MT1])
		
		# ? Matrix de transfert des sollicitations extérieures supérieures
		# ? MTTOi = MTT2i * MTOi	
		MTT0i = dot(ele.invMT2, ele.MT0)

		if ele.etatSup.niveau == charge0.pos.z:
			ele.Fext.V = charge0.Fx
			ele.Fext.M = charge0.Mx
			ele.Fext.N = charge0.N
		
		# ? Somme des éléments
		ele.getPext(charge0.etat)
		constant = add(constant, multi_dot([MTT1p, MTT0i, ele.Fext.getEtatFlexion() ]) )
		constant = add(constant, multi_dot([MTT1p, ele.invMT2, ele.Pext ]) )

		# print(MTT1)

	# print("Pieu/Sollicitation/phase/eleList[0]: niveau Fext.V={:.1f}, Fext.M={:.1f}, Fext.N={:.1f}, etatSup.niveau={:.1f}".format(eleList[0].Fext.V, eleList[0].Fext.M, eleList[0].Fext.N, eleList[0].etatSup.niveau))	

	# TODO: Etat en tête
	r = dot( inv([ [ MTT1[2][0], MTT1[2][1] ], [MTT1[3][0], MTT1[3][1]] ]), array([-constant[2], -constant[3] ]) )

	eleList[0].etatSup.z = r[0][0]
	eleList[0].etatSup.w = r[1][0]
	
	# * ===============================================================
	# TODO: Calculer les déplacements des autres éléments (à parir de la formule générale)
	# ? Calculer de haut en bas
	for i, ele in enumerate(eleList):
		
		if i == 0:
			ele.etatSup.M = ele.Fext.M
			ele.etatSup.V = ele.Fext.V

		# ? Matrix de transfert des sollicitations internes inférieures
		MTT1 = dot(ele.invMT2 , ele.MT1)

		# ? Matrix de transfert des sollicitations extérieures supérieures	
		# MTT0 = dot(ele.invMT2, ele.MT0)

		# ? Somme des éléments
		r = dot(MTT1, ele.etatSup.getEtatFlexion())
		# r = add( r, dot(MTT0, ele.Fext.getEtatFlexion())  )
		r = add( r, dot(ele.invMT2, ele.Pext)  )
		
		ele.etatInf.z = r[0][0]
		ele.etatInf.w = r[1][0]
		ele.etatInf.M = r[2][0]
		ele.etatInf.V = r[3][0]
		# ele.etatInf.N = ele.L
		
		tolerence = 0.001
		if i < (len(eleList)-1):
			# cette condition pour véviter les erreurs cumulées en bas du pieu
			if not((abs(ele.etatInf.z) < tolerence) & (abs(ele.etatInf.w) < tolerence) & (abs(ele.etatInf.M) < tolerence) & (abs(ele.etatInf.V) < tolerence)):
				eleList[i+1].etatSup.z = ele.etatInf.z
				eleList[i+1].etatSup.w = ele.etatInf.w
				eleList[i+1].etatSup.M = ele.etatInf.M + eleList[i+1].Fext.M
				eleList[i+1].etatSup.V = ele.etatInf.V + eleList[i+1].Fext.V

		ele.etatSup.butee = ele.etatSup.z * ele.kh
		ele.etatInf.butee = ele.etatInf.z * ele.kh