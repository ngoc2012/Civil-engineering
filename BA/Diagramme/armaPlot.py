# -*- coding: utf-8 -*-

import sys
sys.path.insert(0, "C:/Users/mnnguyen/Documents/Luclak")
# parentdir:  

# from Parser.Coupe.Krea.coupeKREA import coupeKREA
# coupe = coupeKREA()

from Core.importJson import importJson
projetList = importJson("C:/Users/mnnguyen/Documents/Luclak/Paroi/projet.json")

projetName = sys.argv[1]
version = sys.argv[2] + '/'
# coupe.name = sys.argv[3]

projExist = False
for proj in projetList:
	if proj['name'] == projetName:
		projetDir = proj['dir'] + '/'
		projetVerDir = proj['dir'] + '/' + version
		projExist = True

paroiParam = importJson(projetVerDir + 'paroiParam.json')

for coupeName, coupeParam in paroiParam['coupes'].items():
	if coupeParam['calcul']:
		print(coupeName)
		if coupeParam['logiciel'] == "RIDO":
			from Parser.Coupe.Rido.coupeRIDO import coupeRIDO
			coupe = coupeRIDO(coupeParam)
			coupe.name = coupeName
			coupe.codesParam = []
			coupe.section = None
			
		elif coupeParam['logiciel'] == "KREA":
			from Parser.Coupe.Krea.coupeKREA import coupeKREA
			coupe = coupeKREA(coupeParam)
			coupe.name = coupeName
			coupe.getEtatList()
			
			# * ==========================================================
			# TODO: Calculer les armatures des panneaux
			if paroiParam['output']['arma']:
				print("\rCalculer les armatures de la coupe: ", coupe.name)
				from BA.Paroi.armaDispose import armaDispose
				from BA.Paroi.calculArmaKREA import calculArmaKREA
				from BA.Materiaux.materiaux import BAmat
				
				armaDispose(coupe, paroiParam['armaDipose'])
				calculArmaKREA(coupe, coupeParam, BAmat(paroiParam['materiaux']['BA']), coupeParam['arma'])

				# ===========================================================
				# coupeParam = paroiParam['coupes'][coupe.name]

				import pandas as pd
				arma = pd.read_csv(coupeParam['arma'], sep=',')
				pd.set_option('display.max_row', 10)

				import matplotlib.pyplot as plt
				f = plt.figure(1, figsize=(6.36, 9))
				ax = f.add_subplot(111)

				linewidth = 0.5
				dashes = [5, 1]
				# ============================================================
				# Armatures nécessaires de tous les états
				for etatName, etat0 in coupeParam['etatsLimite'].items():
					linePlotMax = ax.plot(arma[(arma['Etat'] == etatName) & (arma['Cote'] == 'F')]['Section'], arma[(arma['Etat'] == etatName) & (arma['Cote'] == 'F')]['Niveau'])
					plt.setp(linePlotMax, color=etat0['color'], linewidth=linewidth, label=etat0['labels'][0])
					linePlotMax = ax.plot(arma[(arma['Etat'] == etatName) & (arma['Cote'] == 'T')]['Section'], arma[(arma['Etat'] == etatName) & (arma['Cote'] == 'T')]['Niveau'])
					plt.setp(linePlotMax, color=etat0['color'],dashes=dashes,  linewidth=linewidth, label=etat0['labels'][1])

				# Enveloppes des armatures de tous les états
				# ax.plot(Afouille, niveau, color='b', linewidth=linewidth*2, label='ENV')
				# ax.plot(Aterre, niveau, color='b', linewidth=linewidth*2, label='ENV')

				# Armatures disposées:
				ax.plot(coupe.AfDispo, coupe.niveauAf, color='k', linewidth=linewidth*2, label='A fouille')
				ax.plot(coupe.AtDispo, coupe.niveauAt, color='k',dashes=dashes, linewidth=linewidth*2, label='A terre')
				# densely dashed
				esp = 10

				for i, bar in enumerate(coupe.barListF + coupe.barListT):
					
					if i < len(coupe.barListF):
						dis = (i+1.0)*esp
						ax.plot([dis, dis], [bar.start.z, bar.end.z], color='k', alpha=0.4, linewidth=linewidth*4)
					else:
						dis = -(i-len(coupe.barListF)+1.0)*esp
						ax.plot([dis, dis], [bar.start.z, bar.end.z], color='k', dashes=dashes, alpha=0.4, linewidth=linewidth*4)
					
					ax.text(dis + 2.0, (bar.start.z*0.25 + bar.end.z*0.75), str(round(bar.nBars,2)) \
					+ " HA" + "{:.0f}".format(bar.diametre) + " (L={:.2f})".format(bar.start.z - bar.end.z), fontsize=6, rotation=90)
					ax.text(dis + 1.0, bar.start.z, str(round(bar.start.z,3)), alpha=1.0, fontsize=6)
					ax.text(dis + 1.0, bar.end.z, str(round(bar.end.z,3)), alpha=1.0, fontsize=6)

				plt.xlabel('Armatures (cm²)', fontsize=8)
				plt.ylabel('Niveau', fontsize=8)

				plt.title('Diagramme des armatures', fontsize=8)

				from matplotlib.ticker import MultipleLocator
				ax.xaxis.set_minor_locator(MultipleLocator(2.5))
				ax.yaxis.set_minor_locator(MultipleLocator(0.5))

				ax.grid(b=True, which='major', alpha=0.5, dashes = [4, 6])
				ax.grid(b=True, which='minor', alpha=0.3, dashes = [3, 7])
				ax.tick_params(axis='both', labelsize=6)
				plt.legend(loc=4, prop={'size': 6})

				if coupeParam['show']:
					plt.show()

				f.savefig(coupeParam['armaPDF'], orientation='portrait', papertype='a4', format='pdf', bbox_inches='tight')

				plt.clf()