# -*- coding: utf-8 -*-

def butonEdge(coupesList, param, paroiParam, paroiName, edges, panList):
	import math
	from readCsv import readCsvList
	butonList = readCsvList(paroiParam['butonPython'], startLine=2)

	butonList0 = []
	toleranceButon = 0.4

	from Core.Dict.getList import txt2List


	for iBut, but in enumerate(butonList):
		niveauxButons = []
		if but['pan1'][0] == "E":
			edge1 = edges[int(but['pan1'][1:])-1]
			edge1['coupe'] = but['coupe1']
			edge1['appuis'] = coupesList[edge1['coupe']]['paramLST']['appuis']
			appuiButons1 = []
			if 'fck_eff' in param['materiaux']['beton'].keys():
				fck1 = param['materiaux']['beton']['fck_eff']
			else:
				fck1 = param['materiaux']['beton']['fck']
			#niveauxButons += [a['niveau'] for a in edge1['appuis'] if a['type'] == "buton"]
			niveauxButons += [edge1['appuis'][i-1]['niveau'] for i in txt2List(but['lits1'])]
		else:
			edge1 = [pan for pan in panList if pan['id0'] == int(but['pan1'][1:])][0]
			appuiButons1 = [a for a in edge1['appuis'] if a['type'] == "buton"]
			niveauxButons += [a['niveau'] for a in edge1['appuis'] if a['type'] == "buton"]
			fck1 = edge1['fckEff']

		if but['pan2'][0] == "E":
			edge2 = edges[int(but['pan2'][1:])-1]
			edge2['coupe'] = but['coupe2']
			edge2['appuis'] = coupesList[edge2['coupe']]['paramLST']['appuis']
			appuiButons2 = []
			if 'fck_eff' in param['materiaux']['beton'].keys():
				fck2 = param['materiaux']['beton']['fck_eff']
			else:
				fck2 = param['materiaux']['beton']['fck']
			#for niveau in [a['niveau'] for a in edge2['appuis'] if a['type'] == "buton"]:
			for niveau in [edge2['appuis'][i-1]['niveau'] for i in txt2List(but['lits2'])]:
				if len([n for n in niveauxButons if abs(niveau-n) <= toleranceButon]) == 0:
					niveauxButons.append(niveau)
		else:
			edge2 = [pan for pan in panList if pan['id0'] == int(but['pan2'][1:])][0]
			appuiButons2 = [a for a in edge2['appuis'] if a['type'] == "buton"]
			fck2 = edge2['fckEff']
			for niveau in [a['niveau'] for a in edge2['appuis'] if a['type'] == "buton"]:
				if len([n for n in niveauxButons if abs(niveau-n) <= toleranceButon]) == 0:
					niveauxButons.append(niveau)

		# print([a for a in edge1['appuis'] if a['type'] == "buton"], [a for a in edge2['appuis'] if a['type'] == "buton"])
		appui1 = []
		appui2 = []
		params = ['FELU', 'niveau', 'espacement', 'K', 'pre']
		for niveau in niveauxButons:
			but1 = [a for a in edge1['appuis'] if (a['type'] == "buton") & (abs(niveau - a['niveau']) <= toleranceButon)]
			but2 = [a for a in edge2['appuis'] if (a['type'] == "buton") & (abs(niveau - a['niveau']) <= toleranceButon)]
			if len(but1) > 0:
				appui1.append({p: but1[0][p] for p in params})
				
			else:
				appui1.append({p: but2[0][p] for p in params})
			
			if len(but2) > 0:
				appui2.append({p: but2[0][p] for p in params})
			else:
				appui2.append({p: but1[0][p] for p in params})

		litList = "all"
		if 'lit' in but:
			litList = but['lit']

		# print(txt2List(litList))

		def length(edge0):
			return pow( pow(edge0['start']['x'] - edge0['end']['x'], 2) + pow(edge0['start']['y'] - edge0['end']['y'], 2),0.5)
		# print(sorted(niveauxButons, reverse=True))
		for i, lit in enumerate(sorted(niveauxButons, reverse=True)):
			# but1 = [a for a in edge1['appuis'] if (a['type'] == "buton") & (abs(niveau - a['niveau']) <= toleranceButon)]
			# but2 = [a for a in edge2['appuis'] if (a['type'] == "buton") & (abs(niveau - a['niveau']) <= toleranceButon)]
			
			if (litList == "all") | ((i+1) in txt2List(litList)):
				v1 = {
					'x': (edge1['end']['x'] - edge1['start']['x'])/length(edge1),
					'y': (edge1['end']['y'] - edge1['start']['y'])/length(edge1)
					}
				v2 = {
					'x': (edge2['end']['x'] - edge2['start']['x'])/length(edge2),
					'y': (edge2['end']['y'] - edge2['start']['y'])/length(edge2)
					}
				p1 = {'x': -v1['y'], 'y': v1['x']}
				p2 = {'x': -v2['y'], 'y': v2['x']}
				

				but['start'] = {
					'x': edge1['start']['x']/2.0 + edge1['end']['x']/2.0 + v1['x']*but['dis1'] + p1['x']*but['face1'],
					'y': edge1['start']['y']/2.0 + edge1['end']['y']/2.0 + v1['y']*but['dis1'] + p1['y']*but['face1']
				}

				but['end'] = {
					'x': edge2['start']['x']/2.0 + edge2['end']['x']/2.0 + v2['x']*but['dis2'] + p2['x']*but['face2'],
					'y': edge2['start']['y']/2.0 + edge2['end']['y']/2.0 + v2['y']*but['dis2'] + p2['y']*but['face2']
				}
				
				vBut = {'x': but['end']['x'] - but['start']['x'], 'y': but['end']['y'] - but['start']['y']}

				from Geometre.core import angle2Ddict
				# angle1 = round(angle2Ddict(v1, vBut)*180.0/math.pi*10000.0)/10000.0
				angle1 = angle2Ddict(v1, vBut)*180.0/math.pi
				if angle1 > 90.0:
					angle1 = 180.0 - angle1

				# angle2 = round(angle2Ddict(v2, vBut)*180.0/math.pi*10000.0)/10000.0
				angle2 = angle2Ddict(v2, vBut)*180.0/math.pi
				if angle2 > 90.0:
					angle2 = 180.0 - angle2

				#if but['pan1'][0] == "E":
				#	bouts1 = [b['dis1'] for b in butonList if (b['pan1'] == but['pan1']) & (b['id'] != but['id'])]
				#	bouts1 += [b['dis2'] for b in butonList if (b['pan2'] == but['pan1']) & (b['id'] != but['id'])]

				#	if len(bouts1) == 0:
				#		left = but['dis1']
				#		right = length(edge1) - but['dis1']
				#	else:
				#		if min(bouts1) > but['dis1']:
				#			left = but['dis1']
				#		else:
				#			left = min([but['dis1']/2.0-b/2 for b in bouts1 if b < but['dis1']])
				#		if max(bouts1) < but['dis1']:
				#			right = length(edge1) - but['dis1']
				#		else:
				#			right = min([b/2-but['dis1']/2.0 for b in bouts1 if b > but['dis1']])
				#	
				#	influence1 = round((left + right)*1000.0)/1000.0
				#else:
				#	influence1 = edge1['length']

				#if but['pan2'][0] == "E":
				#	bouts2 = [b['dis1'] for ii, b in enumerate(butonList) if (b['pan1'] == but['pan2']) & (ii != iBut)]
				#	bouts2 += [b['dis2'] for ii, b in enumerate(butonList) if (b['pan2'] == but['pan2']) & (ii != iBut)]

				#	if len(bouts2) == 0:
				#		left = but['dis2']
				#		right = length(edge2) - but['dis2']
				#	else:
				#		if min(bouts2) > but['dis2']:
				#			left = but['dis2']
				#		else:
				#			left = min([but['dis2']/2.0-b/2 for b in bouts2 if b < but['dis2']])
				#		if max(bouts2) < but['dis2']:
				#			right = length(edge2) - but['dis2']
				#		else:
				#			right = min([b/2-but['dis2']/2.0 for b in bouts2 if b > but['dis2']])

				#	influence2 = round((left + right)*1000.0)/1000.0
				#else:
				#	influence2 = edge2['length']
				
				# if len(but1) > 0:
				# 	influence1 /= len(but1)
				
				# if len(but2) > 0:
				# 	influence2 /= len(but2)
				
				from Geometre.core import dot2Ddict, angle2Ddict
				
				vPan1 = {'x': (edge1['end']['x'] - edge1['start']['x'])/edge1['length'], 'y': (edge1['end']['y'] - edge1['start']['y'])/edge1['length']}
				vPan2 = {'x': (edge2['end']['x'] - edge2['start']['x'])/edge2['length'], 'y': (edge2['end']['y'] - edge2['start']['y'])/edge2['length']}

				influence1 = 0.0
				influence2 = 0.0
				if but["infl1"] != 0:
					influence1 = but["infl1"]
				if but["infl2"] != 0:
					influence2 = but["infl2"]

				# print(i+1, litList, "B" + str((i+1)*100 + iBut + 1), appui1[i]['niveau'], appui2[i]['niveau'])
				newBut = {
					**{
						'id': len(butonList0)+1,
						'lit': i+1,
						'niveau1': appui1[i]['niveau'],
						'niveau2': appui2[i]['niveau'],
						'label': "B" + str((i+1)*100 + iBut + 1),
						'n': 1,
						'length': round(length(but)*100.0)/100.0,
						'pan1': but['pan1'],
						'pan2': but['pan2'],
						'angle1': angle1,
						'angle2': angle2,
						'influence1': influence1,
						'influence2': influence2,
						'F1': round(-appui1[i]['FELU']/appui1[i]['espacement']*10.0)/10.0,
						'F2': round(-appui2[i]['FELU']/appui2[i]['espacement']*10.0)/10.0,
						'K1': appui1[i]['K'],
						'K2': appui2[i]['K'],
						'espacement1': appui1[i]['espacement'],
						'espacement2': appui2[i]['espacement'],
						'coupe1': edge1['coupe'],
						'coupe2': edge2['coupe'],
						'precontrainte1': -appui1[i]['pre'],
						'precontrainte2': -appui2[i]['pre'],
						'vPan1': vPan1,
						'vPan2': vPan2,
						'fckeff1': fck1,
						'fckeff2': fck2,
					},
					**but,
					**{
						'lit': i+1,
					}
				}

				butonList0.append(newBut)

	panList = {}
	for but in butonList0:
		for i in ['1', '2']:
			if but['pan' + i] not in panList:
				panList[but['pan' + i]] = {but['niveau' + i]: 1}
			else:
				if but['niveau' + i] not in panList[but['pan' + i]].keys():
					panList[but['pan' + i]][but['niveau' + i]] = 1
				else:
					panList[but['pan' + i]][but['niveau' + i]] += 1
	
	for but in butonList0:
		for i in ['1', '2']:
			but['influence' + i] /= panList[but['pan' + i]][but['niveau' + i]]
	
	# print(panList)

	param0 = ['start', 'end', 'vPan1', 'vPan2']
	if len(butonList0) > 0:
		# print(([key for key in butonList0[0].keys() if key not in param0]))
		butonCsv = ','.join([key for key in butonList0[0].keys() if key not in param0]) + '\n'
		for but in butonList0:
			# print([str(item) for key, item in but.items() if key not in param0])
			butonCsv += ','.join([str(item) for key, item in but.items() if key not in param0]) + '\n'

		filename = paroiParam['folder'] + '/' + paroiName + '_butons_output.csv'
		with open(filename, "w") as f:
			f.write(butonCsv)
		print("File csv: %s created" % filename)

	return butonList0

