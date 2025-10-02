# -*- coding: utf-8 -*-
import math

def dimButon(butonList):
	import math 
	butonTableNote = []
	# for key in ['label', 'L', 'panneauG', 'panneauD', 'alphaG', 'alphaD', 'eG', 'eD', 'pG'
	# , 'pD', 'Kg', 'Kd', 'Ng', 'Nd', 'Fg', 'Fd', 'Fmax', 'Tg', 'Td']:
	#     butonTableNote[key] = []
	# C:\Users\mnnguyen\Documents\Gcpm\users\ngoc2012\Rouen\Ind0
	for but in butonList:
		butonDict = dict()
		
	
		Ng = but.startBout.influence*but.startBout.Prido
		Nd = but.endBout.influence*but.endBout.Prido
		Fg = Ng/math.sin(math.radians(but.startBout.angle))
		Fd = Nd/math.sin(math.radians(but.endBout.angle))
		Fmax = max(Fg, Fd)
		Tg = abs(Fmax*math.cos(math.radians(but.startBout.angle)))
		Td = abs(Fmax*math.cos(math.radians(but.endBout.angle)))
	
		butonDict['Ng'] = Ng
		butonDict['Nd'] = Nd
		butonDict['Fg'] = Fg
		butonDict['Fd'] = Fd
		butonDict['Fmax'] = Fmax
		butonDict['Tg'] = Tg
		butonDict['Td'] = Td
	
		butonTableNote.append(butonDict)
	    
	return butonTableNote

def contraintePlatine(Lp, Hp, a, b, pu, tp):
	# print(Lp, Hp, a, b, pu, tp)
	step = 0.01
	output = {
		'sa': 0.0
	}
	pu /= 100.0		# t/m² => MPa
	tp /= 1000.0	# mm => m
	for i in range(1,int(a/step)+1,1):
		x0 = min(i*step, a)
		y0 = b*pow( 1 - x0*x0/a/a , 0.5)
		# Fonction tangentielle: Ax + By = C
		A = b*b*x0
		B = a*a*y0
		C = b*b*x0*x0 + a*a*y0*y0
		pointList = []
		# P1
		x1 = Lp/2.0
		# P4
		x4 = -Lp/2.0
		if B == 0:
			y1 = b
			y4 = b
		else:
			y1 = (C - A*x1)/B
			y4 = (C - A*x4)/B
		# P2
		y2 = Hp/2.0
		# P3
		y3 = -Hp/2.0
		if A == 0:
			x2 = a
			x3 = a
		else:
			x2 = (C - B*y2)/A
			x3 = (C - B*y3)/A
		
		if ((-Hp/2.0) <= y1) & (y1 <= (Hp/2.0)):
			pointList.append(1)
		if ((-Lp/2.0) <= x3) & (x3 <= (Lp/2.0)):
			pointList.append(3)
		if ((-Lp/2.0) <= x2) & (x2 <= (Lp/2.0)):
			pointList.append(2)
		if ((-Hp/2.0) <= y4) & (y4 <= (Hp/2.0)):
			pointList.append(4)
		# print(x0, y0, a, b, x0*x0/a/a + y0*y0/b/b, pointList)
		if x0 == a:
			print("smt1", x3, y3)
		if pointList == [3, 2]:
			# pointList0 = [
			# 	{'x': x3, 'y': y3},
			# 	{'x': Lp/2.0, 'y': -Hp/2.0},
			# 	{'x': Lp/2.0, 'y': Hp/2.0},
			# 	{'x': x2, 'y': y2}
			# ]
			Ls = pow(Hp*Hp + pow(x3 - x2 ,2) , 0.5)
			L1 = Lp/2 - x3
			L2 = Lp/2 - x2
			h0 = L1/3 + L2*L2/3/(L1 + L2)
			d0 = h0*Hp/Ls
			section = Hp*(L1/2 + L2/2)
			sa = section*pu*d0/(Ls*tp*tp/4) # Wpl = bh^2/4
			if sa > output['sa']:
				output['sa'] = sa
				output['Ls'] = Ls
				output['pointList'] = pointList
				output['angle'] = round(math.atan((x3-x2)/Lp)*180/math.pi*10.0)/10.0
				output['section'] = section
				output['d0'] = d0
				output['coor'] = [
					{'x': x2, 'y': y2},
					{'x': x3, 'y': y3}
				]
			if x0 == a:
				print("smt", {
					'sa': sa,
					'Ls': Ls,
					'pointList': pointList,
					'angle': 90.0 - round(math.atan((x3-x2)/Lp)*180/math.pi*10.0)/10.0,
					'section': section,
					'd0': d0,
					'coor': [
						{'x': x2, 'y': y2},
						{'x': x3, 'y': y3}
					]
				})
		elif pointList == [1, 2]:
			# pointList0 = [
			# 	{'x': x1, 'y': y1},
			# 	{'x': Lp/2.0, 'y': Hp/2.0},
			# 	{'x': x2, 'y': y2}
			# ]
			y00 = Hp/2.0 - y1
			x00 = Lp/2.0 - x2
			Ls = pow(y00*y00 + x00*x00, 0.5)
			h0 = x00*y00/Ls
			d0 = h0/3
			section = x00*y00/2.0
			sa = section*pu*d0/(Ls*tp*tp/4) # Wpl = bh^2/4
			if sa > output['sa']:
				output['sa'] = sa
				output['Ls'] = Ls
				output['pointList'] = pointList
				output['angle'] = round(math.atan(y00/x00)*180/math.pi*10.0)/10.0
				output['section'] = section
				output['d0'] = d0
				output['coor'] = [
					{'x': x1, 'y': y1},
					{'x': x2, 'y': y2}
				]
		elif pointList == [1, 4]:
			# pointList0 = [
			# 	{'x': x1, 'y': y1},
			# 	{'x': Lp/2.0, 'y': Hp/2.0},
			# 	{'x': -Lp/2.0, 'y': Hp/2.0},
			# 	{'x': x4, 'y': y4}
			# ]
			Ls = pow(Lp*Lp + pow(y4 - y1 ,2) , 0.5)
			L1 = Hp/2 - y4
			L2 = Hp/2 - y1
			h0 = L1/3 + L2*L2/3/(L1 + L2)
			d0 = h0*Lp/Ls
			section = Hp*(L1/2 + L2/2)
			sa = section*pu*d0/(Ls*tp*tp/4) # Wpl = bh^2/4
			if sa > output['sa']:
				output['sa'] = sa
				output['Ls'] = Ls
				output['pointList'] = pointList
				output['angle'] = round(math.atan((y4-y1)/Lp)*180/math.pi*10.0)/10.0
				output['section'] = section
				output['d0'] = d0
				output['coor'] = [
					{'x': x1, 'y': y1},
					{'x': x4, 'y': y4}
				]
	return output

def butonPython(paroiParam, projetParam, data):
	# print(paroiParam["butonDispo"])
	from readCsv import readCsvJson, readCsvList
	Cprofiles = readCsvList("C:/Users/mnnguyen/Documents/References/profiles_C.csv", startLine=2, keyLine=1, delimiter=",")
	# {'Profils': 'C323.9x5', 'G (kg/m)': 39.3, 'h (mm)': 323.9, 'b (mm)': 323.9, 'tw (mm)': 5, 'tf (mm)': 5, 'r (mm)': '', 'A (cm2)': 50.1, 'hi (mm)': '', 'd (mm)': '', 'F': '', 'Pmin (mm)': '', 'Pmax (mm)': '', 'AL (m2/m)': 1.018, 'AG (m2/t)': '', 'Iy (cm4)': 6369.4, 'Wy (cm3)': 393.3, 'Wply (cm3)': 508.5, 'iy (cm)': 11.3, 'Avz (cm2)': 31.9, 'Iz (cm4)': 6369.4, 'Wz (cm3)': 393.3, 'Wplz (cm3)': 508.5, 'iz (cm)': 11.3, 'Ss (mm)': '', 'IT (cm4)': 12738.8, 'Iwx10-3 (cm6)': 0, 'ys (cm)': '', 'ym (cm)': '', 'zs (cm)': '', 'zm (cm)': '', 'Avy (cm2)': 31.89, 'Wvyel (cm3)': 393.3, 'Wvzel (cm3)': 393.3, 'Wvypl (cm3)': 508.53, 'Wvzpl (cm3)': 508.53, 'Aw (cm2)': 31.89, 'Af (cm2)': 31.89, 'aw': 0.5, 'af': 0.5, 'y0 (cm)': 0, 'z0 (cm)': 0, 'W (mm2)': 79873}
	# print(Cprofiles[0])

	# print(data['butons'])
	projetParam['materiaux']['metal']['mortier']['scplim'] = 0.2*projetParam['materiaux']['metal']['mortier']['fck']/1.5
	projetParam['materiaux']['metal']['mortier']['fcd'] = projetParam['materiaux']['metal']['mortier']['fck']/1.5

	for but in data['butons']:
		but['P1'] = but['F1']*but['influence1']
		but['P2'] = but['F2']*but['influence2']
		but['F1_a'] = but['P1']/math.sin(math.radians(but['angle1']))
		but['F2_a'] = but['P2']/math.sin(math.radians(but['angle2']))
		but['Famax'] = max(but['F1_a'], but['F2_a'])
		
		dilatationT = projetParam['materiaux']['metal']['buton']['dilatation']*projetParam['materiaux']['metal']['buton']['dT']*but['length']/2.0
		but['Lcr'] = 0.7*but['length']
					
		if 'Ksol1' not in but.keys():
			but['Ksol1'] = 10000.0 # t/m/m

		if 'Ksol2' not in but.keys():
			but['Ksol2'] = 10000.0 # t/m/m

		Eyoung = projetParam['materiaux']['metal']['E']*100000.0 # t/m²
		Gyoung = projetParam['materiaux']['metal']['G']*100000.0 # t/m²
		condition = False
		C1 = 1.13
		i = 0
		while (i < len(Cprofiles)) & (not condition):

			but['profile'] = Cprofiles[i]

			but['K1r'] = but['profile']['A (cm2)']/10000.0*21000000.0/but['length']/but['influence1']*pow(math.sin(math.radians(but['angle1'])), 2) # t/m/m
			but['K2r'] = but['profile']['A (cm2)']/10000.0*21000000.0/but['length']/but['influence2']*pow(math.sin(math.radians(but['angle2'])), 2) # t/m/m

			
			but['Ft1'] = dilatationT*but['K1r']/(1.0 + but['Ksol1']/but['K1r'])
			but['Ft2'] = dilatationT*but['K1r']/(1.0 + but['Ksol1']/but['K1r'])

			but['poids'] = but['profile']['G (kg/m)']*but['length']/1000.0 # t

			but['FEdx'] = 1.35*but['Famax'] + 1.5*max(but['Ft1'], but['Ft2'])
			but['FEdz'] = 1.35*but['poids']/2.0
			but['MEdy'] = 1.35*but['poids']*but['length']/8

			but['NEd'] = but['FEdx']

			but['Ncr'] = math.pi*but['profile']['Iy (cm4)']/100000000.0*Eyoung/but['Lcr']/but['Lcr'] # t

			but['T1'] = pow(pow(but['FEdx']*math.cos(math.radians(but['angle1'])), 2) + but['FEdz']*but['FEdz'], 0.5)
			but['T2'] = pow(pow(but['FEdx']*math.cos(math.radians(but['angle2'])), 2) + but['FEdz']*but['FEdz'], 0.5)

			but['N1'] = but['FEdx']*math.sin(math.radians(but['angle1']))
			but['N2'] = but['FEdx']*math.sin(math.radians(but['angle2']))

			but['fy'] = projetParam['materiaux']['metal']['buton']['fy']


			if (but['profile']['h (mm)'] <= projetParam['materiaux']['metal']['buton']['Dmax']) & (but['NEd'] < but['Ncr']):
				
				# Vérification de la raideur des butons
				condition = but['K1r'] >= but['K1']
				condition = condition & (but['K2r'] >= but['K2'])
				
				but['dte2'] = but['profile']['h (mm)']*but['profile']['tf (mm)']/pow(235.0/but['fy'], 0.5)
				if but['dte2'] <= 50.0:
					but['classe'] = 1
				elif but['dte2'] <= 70.0:
					but['classe'] = 2
				elif but['dte2'] <= 90.0:
					but['classe'] = 3
				
				but['lambdaFL'] = pow( but['profile']['A (cm2)']/10000.0 * but['fy'] * 100.0 / but['Ncr'], 0.5)
				but['alphaFL'] = 0.49
				but['phiFL'] = 0.5*(1.0 + but['alphaFL']*(but['lambdaFL'] - 0.2) + but['lambdaFL']*but['lambdaFL'])
				but['chiFL'] = min(1.0/( but['phiFL'] + pow(but['phiFL']*but['phiFL'] - but['lambdaFL']*but['lambdaFL'], 0.5) ), 1.0)
				but['NbRd'] = but['chiFL']*but['profile']['A (cm2)']/10000.0 * but['fy'] * 100.0

				but['Mcr'] = 1.13*math.pi*pow(but['profile']['Iz (cm4)']/100000000.0*but['profile']['IT (cm4)']/100000000.0*Eyoung*Gyoung, 0.5)/but['length'] # tm

				but['lambdaLT'] = pow( but['profile']['Wy (cm3)']/1000000.0 * but['fy'] * 100.0 / but['Mcr'], 0.5)
				but['alphaLT'] = 0.76
				but['phiLT'] = 0.5*(1.0 + but['alphaLT']*(but['lambdaLT'] - 0.2) + but['lambdaLT']*but['lambdaLT'])
				but['chiLT'] = min( 1.0/( but['phiLT'] + pow(but['phiLT']*but['phiLT'] - but['lambdaLT']*but['lambdaLT'], 0.5) ), 1.0)

				if but['lambdaLT'] <= 0.2:
					but['MbRd'] = but['profile']['Wy (cm3)']/1000000.0 * but['fy'] * 100.0 # tm
				else:
					but['MbRd'] = but['chiLT']*but['profile']['Wy (cm3)']/1000000.0 * but['fy'] * 100.0 # tm

				# Flexion - compression
				but['NcrT'] = but['profile']['IT (cm4)']/100000000.0 * Gyoung / 2.0 / but['profile']['iy (cm)']/ but['profile']['iy (cm)'] * 10000.0 # t
				but['NcrTF'] = min(but['Ncr'], but['NcrT'])
				but['lambdacr'] = 0.2*pow(1.13, 0.5)*pow((1 - but['NEd']/but['Ncr']) * (1 - but['NEd']/but['NcrTF']), 0.25)

				but['Cmy0'] = 1 + 0.03*but['NEd']/but['Ncr']

				if but['lambdaLT'] <= but['lambdacr']:
					but['Cmy'] = but['Cmy0']
					but['CmLT'] = 1.0
				else:
					but['aLT'] = max(1 - but['profile']['IT (cm4)']/but['profile']['Iy (cm4)'], 0.0)
					but['varepsilony'] = but['MEdy']/but['NEd']*but['profile']['A (cm2)']/but['profile']['Wy (cm3)']*100.0

					but['Cmy'] = but['Cmy0'] + (1 - but['Cmy0'])*pow(but['varepsilony'], 0.5)*but['aLT']/(1 + pow(but['varepsilony'], 0.5)*but['aLT'])
					but['CmLT'] = max(but['Cmy0']*but['Cmy0'] * but['aLT'] / pow((1 - but['NEd']/but['Ncr']) * (1 - but['NEd']/but['NcrT']), 0.5), 1.0)
				
				but['muy'] = (1 - but['NEd']/but['Ncr']) / (1 - but['chiFL'] * but['NEd']/but['Ncr'])
				but['kyy'] = but['Cmy'] * but['CmLT'] * but['muy'] / (1 - but['NEd']/but['Ncr'])
				but['DeltaFC'] = but['NEd']/but['NbRd'] + but['kyy']*but['MEdy']/but['MbRd']

				condition = condition & (but['DeltaFC'] <= 1.0)

			i += 1
		
		tpList = [10, 12, 15, 20, 25, 30, 35, 40, 50, 1000]
		for cote in list('12'):
			but['platine' + cote] = {
				'a1': 0.150,
				's1': 1000.0,
				's2': 1000.0,
				's3': 999.0,
				'tp': 20.0,
				'dt': 30.0,
			}
			
			for p in ['dt']:
				if (p + cote) in but.keys():
					but['platine' + cote][p] = but[p + cote]
			
			
			but['platine' + cote]['dt0'] = but['platine' + cote]['dt'] + 2

			but['platine' + cote]['Hp0'] = but['profile']['h (mm)']/1000.0 + 0.3
			but['platine' + cote]['Lp0'] = but['profile']['h (mm)']/1000.0/math.sin(math.radians(but['angle' + cote])) + 0.3

			but['platine' + cote]['pu0'] = but['N' + cote]/but['platine' + cote]['Hp0']/but['platine' + cote]['Lp0']

			# smax = 1000.0
			# iPlatine = 0
			# while (smax > but['fy']) & (iPlatine < len(tpList)):
			# 	but['platine' + cote]['tp'] = tpList[iPlatine]
			# 	but['platine' + cote]['s1'] = 2.0*but['platine' + cote]['pu0']/100.0*pow(but['platine' + cote]['a1'], 3)/3.0/pow(but['platine' + cote]['tp']/1000.0, 2)/(2*but['platine' + cote]['a1'] - pow(2.0, 0.5)*but['platine' + cote]['dt0']/1000.0)

			# 	step = 0.01

			# 	j = 0
			# 	while (but['platine' + cote]['s2'] > but['platine' + cote]['s3']) & (j <= (0.3/step)) & (max([but['platine' + cote]['s1'], but['platine' + cote]['s2'], but['platine' + cote]['s3']]) > but['fy']):
			# 		but['platine' + cote]['Hp'] = but['profile']['h (mm)']/1000.0 + 0.3 - j*step

			# 		i = 0
			# 		while (max([but['platine' + cote]['s1'], but['platine' + cote]['s2'], but['platine' + cote]['s3']]) > but['fy']) & (i <= (0.3/step)):

			# 			but['platine' + cote]['Lp'] = but['profile']['h (mm)']/1000.0/math.sin(math.radians(but['angle' + cote])) + 0.3 - i*step

			# 			but['platine' + cote]['pu'] = but['N' + cote]/but['platine' + cote]['Hp']/but['platine' + cote]['Lp']

			# 			c = contraintePlatine(but['platine' + cote]['Lp'], but['platine' + cote]['Hp'], but['profile']['h (mm)']/2000.0/math.sin(math.radians(but['angle' + cote])), but['profile']['h (mm)']/2000.0, but['platine' + cote]['pu'], but['platine' + cote]['tp'])
						
			# 			but['platine' + cote]['Ls'] = c['Ls']
			# 			but['platine' + cote]['d0'] = c['d0']
			# 			but['platine' + cote]['angle'] = c['angle']
			# 			but['platine' + cote]['aire'] = c['section']
			# 			but['platine' + cote]['s2'] = c['sa']

			# 			but['platine' + cote]['a3'] = 0.3 - i*step
			# 			but['platine' + cote]['s3'] = 2.0*but['platine' + cote]['pu']/100.0*pow(but['platine' + cote]['a3'], 2)/pow(but['platine' + cote]['tp']/1000.0, 2)

			# 			i += 1

			# 		j += 1
				
			# 	smax = max([but['platine' + cote]['s1'], but['platine' + cote]['s2'], but['platine' + cote]['s3']])
				
			# 	iPlatine += 1

			but['platine' + cote]['tp'] = but['tp' + cote]
			but['platine' + cote]['Hp'] = but['platine' + cote]['Hp0']
			but['platine' + cote]['Lp'] = but['platine' + cote]['Lp0']

			but['assemblage' + cote] = {
				'tige': {},
				'beche': {},
				'mortier': {}
			}

			but['assemblage' + cote]['Vfa'] = but['N' + cote]*projetParam['materiaux']['metal']['beton-beton']
			but['assemblage' + cote]['Vfb'] = but['N' + cote]*projetParam['materiaux']['metal']['beton-acier']
			but['assemblage' + cote]['VA'] = but['T' + cote] - but['assemblage' + cote]['Vfa']
			but['assemblage' + cote]['VA'] = max(but['assemblage' + cote]['VA'], 0.0)

			but['assemblage' + cote]['V'] = but['FEdx']*math.cos(math.radians(but['angle' + cote]))
			but['assemblage' + cote]['VB'] = but['assemblage' + cote]['V'] - but['assemblage' + cote]['Vfb']
			but['assemblage' + cote]['VB'] = max(but['assemblage' + cote]['VB'], 0.0)

			
			k1 = min(2.8*75/but['platine' + cote]['dt0'] - 1.7, 2.5)
			alphad = 75.0/3/but['platine' + cote]['dt0']
			alphab = min(alphad, 800/510, 1.0)

			but['assemblage' + cote]['tige']['As'] = math.pi*but['platine' + cote]['dt']*but['platine' + cote]['dt']/4.0/1000000.0 # m²
			
			#but['assemblage' + cote]['tige']['sbadm'] = 3.0*but['fckeff' + cote]['fcd']['FOND']
			but['assemblage' + cote]['tige']['sbadm'] = 3.0*but['fckeff1']

			but['assemblage' + cote]['tige']['nt'] = max(
				1.25*but['assemblage' + cote]['VA']/(0.6*800*100*but['assemblage' + cote]['tige']['As']), 
				1.25*but['assemblage' + cote]['VA']/(0.248*800*100*but['assemblage' + cote]['tige']['As']),
				1.25*but['assemblage' + cote]['VA']/(k1*alphab*510*but['platine' + cote]['dt']*but['platine' + cote]['tp']/10000),
				2.0*but['assemblage' + cote]['VA']/but['platine' + cote]['dt']/(0.4 - but['platine' + cote]['tp']/1000-0.07)/but['assemblage' + cote]['tige']['sbadm'], 
				6
			)

			but['assemblage' + cote]['tige']['nt'] = math.ceil(but['assemblage' + cote]['tige']['nt']/2)*2

			but['assemblage' + cote]['tige']['sb'] = 2.0*but['assemblage' + cote]['VA']/but['assemblage' + cote]['tige']['nt']/but['platine' + cote]['dt']/(0.4 - but['platine' + cote]['tp']/1000-0.07)
			
			but['assemblage' + cote]['tige']['txt'] = str(but['assemblage' + cote]['tige']['nt']) + '$\\phi$' + str(but['platine' + cote]['dt'])
			but['assemblage' + cote]['tige']['Lt'] = 400.0

			but['assemblage' + cote]['tige']['espacement'] = (but['platine' + cote]['Lp0'] - 0.15)/(but['assemblage' + cote]['tige']['nt']/2 - 1)
			but['assemblage' + cote]['tige']['espacement'] = math.ceil(but['assemblage' + cote]['tige']['espacement']*100)/100

			but['assemblage' + cote]['mortier']['d'] = 1000.0*but['platine' + cote]['Lp0']
			but['assemblage' + cote]['mortier']['k'] = 1 + pow(200.0/but['assemblage' + cote]['mortier']['d'], 0.5)
			# but['assemblage' + cote]['mortier']['vmin'] = 0.035*pow(but['assemblage' + cote]['mortier']['k'], 1.5)*pow(projetParam['materiaux']['metal']['mortier']['fck'], 0.5)

			but['assemblage' + cote]['mortier']['vmin'] = 0.23*pow(projetParam['materiaux']['metal']['mortier']['fck'], 0.5)

			but['assemblage' + cote]['mortier']['Ac'] = but['platine' + cote]['Lp0']*but['platine' + cote]['Hp0']
			but['assemblage' + cote]['mortier']['scp'] = but['N' + cote]/100.0/but['assemblage' + cote]['mortier']['Ac']
			but['assemblage' + cote]['mortier']['scp'] = min(but['assemblage' + cote]['mortier']['scp'], projetParam['materiaux']['metal']['mortier']['scplim'])
			
			but['assemblage' + cote]['mortier']['VRdc'] = (but['assemblage' + cote]['mortier']['vmin'] + 0.15*but['assemblage' + cote]['mortier']['scp'])*but['platine' + cote]['Lp0']*but['platine' + cote]['Hp0']*100.0

			# but['assemblage' + cote]['mortier']['taux'] = "OK"
			# if but['assemblage' + cote]['mortier']['VRdc'] < but['T' + cote]:
			# 	but['assemblage' + cote]['mortier']['taux'] = "Non"

			but['assemblage' + cote]['VBA'] = but['assemblage' + cote]['VB'] - but['assemblage' + cote]['mortier']['VRdc']
			but['assemblage' + cote]['VBA'] = max(but['assemblage' + cote]['VBA'], 0.0)

			but['assemblage' + cote]['beche']['da'] = 0.07
			but['assemblage' + cote]['beche']['La'] = but['platine' + cote]['Hp0'] - 0.2

			but['assemblage' + cote]['beche']['MRd1'] = but['fy']*but['assemblage' + cote]['beche']['La']*0.007*0.007/4.0*100.0
			but['assemblage' + cote]['beche']['MRd2'] = but['fy']*but['assemblage' + cote]['beche']['La']*0.016*0.016/4.0*100.0

			but['assemblage' + cote]['beche']['nbeches'] = max(
				but['assemblage' + cote]['VBA']*0.007333/but['assemblage' + cote]['beche']['MRd1'],
				but['assemblage' + cote]['VBA']*0.0163333/but['assemblage' + cote]['beche']['MRd2'],
				2.0*but['assemblage' + cote]['VB']/100.0/but['assemblage' + cote]['beche']['da']/but['assemblage' + cote]['beche']['La']/projetParam['materiaux']['metal']['mortier']['fcd']
			)
			
			but['assemblage' + cote]['beche']['nbeches'] = math.ceil(but['assemblage' + cote]['beche']['nbeches'])
			but['assemblage' + cote]['beche']['nbeches'] = max(but['assemblage' + cote]['beche']['nbeches'], 3, math.ceil(but['platine' + cote]['Lp0']/0.3)+1)

			but['assemblage' + cote]['beche']['sb'] = 2.0*but['assemblage' + cote]['VB']/100.0/but['assemblage' + cote]['beche']['da']/but['assemblage' + cote]['beche']['La']/but['assemblage' + cote]['beche']['nbeches']

			but['assemblage' + cote]['beche']['espacement'] = (but['platine' + cote]['Lp0'] - 0.2)/(but['assemblage' + cote]['beche']['nbeches'] - 1)

			# ======================= Soudures ============================
			r = but['profile']['h (mm)']
			R = but['profile']['h (mm)']/math.sin(math.radians(but['angle' + cote]))
			but['platine' + cote]['pt'] = math.pi*(3*(R+r) - pow((3*R + r)*(R + 3*r), 0.5))
			but['platine' + cote]['ab'] = pow(3, 0.5)*0.9*1.25*but['T' + cote]*10000.0/510/but['platine' + cote]['pt']
			but['platine' + cote]['ab'] = max(math.ceil(but['platine' + cote]['ab']), 3)

			but['platine' + cote]['ac'] = pow(31, 0.5)/6.0*0.9*1.25*but['assemblage' + cote]['VB']*10000.0/510/but['assemblage' + cote]['beche']['La']/1000.0/but['assemblage' + cote]['beche']['nbeches']
			but['platine' + cote]['ac'] = max(math.ceil(but['platine' + cote]['ac']), 3)

		# !!!!!!!!!!!!!!!! Attention: calculs ne compte de différence niveau !!!!!!!!!!!!!!!!!
		but["section"] = but['profile']['Profils']
		but["d"] = but['profile']['h (mm)']
		but["t"] = but['profile']['tw (mm)']
		but["Lpg"] = but['platine1']['Lp0']*1000.0
		but["Lpd"] = but['platine2']['Lp0']*1000.0
		but["tpg"] = but['platine1']['tp']
		but["tpd"] = but['platine2']['tp']
		but['LA'] = but['length']*1000.0 - (but["tpg"] + 70.0)/math.sin(math.radians(but['angle1'])) - (but["tpd"] + 70.0)/math.sin(math.radians(but['angle2']))
		but['GL'] = but['LA'] + but['profile']['h (mm)']/2.0*(1/math.tan(math.radians(but['angle1'])) + 1/math.tan(math.radians(but['angle2'])))
		but['PL'] = but['LA'] - but['profile']['h (mm)']/2.0*(1/math.tan(math.radians(but['angle1'])) + 1/math.tan(math.radians(but['angle2'])))
		but["TG"] = but['profile']['h (mm)']/math.sin(math.radians(but['angle1']))
	
	params = ["d", "t", "tpg", "tpd", "Lpg", "Lpd", "section"]
	defaults = {
		"d": 400.0,
		"t": 100.0,
		"Lpg": 1000.0,
		"Lpd": 1000.0,
		"section": "XXX",
		'tpg': 30.0,
		'tpd': 30.0,
	}
	for but in data['butons']:
		for key in defaults.keys():
			if key not in but.keys():
				but[key] = defaults[key]
	
	if 'butonVerif' in paroiParam.keys():
		butonList = readCsvJson(paroiParam['butonVerif'], startLine=2, keyLine=1, colkey=5, delimiter=",")
		for but in data['butons']:
			for p in params:
				if but['label'] in butonList.keys():
					but[p] = butonList[but['label']][p]
