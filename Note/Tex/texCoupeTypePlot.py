def getStyle(param):
	i = 0
	txt = ""
	for s in param.keys():
		str0 = ""
		if s != "style":
			str0 = s + "="

		if i==0:
			txt += str0 + param[s]
		else:
			txt += "," + str0 + param[s]
		i += 1
	return txt

def texCoupeTypePlot(param):
	from RIDOLSTdonnees import RIDOLSTdonnees
	paramCoupe = RIDOLSTdonnees(param["filename"])

	# from RIDOLSTtables import RIDOLSTtables
	# phases = RIDOLSTtables(LSTfileName, paramCoupe)
	import math

	tirants = [appui for appui in paramCoupe['appuis'] if appui['type'] == 'tirant']
	butons = [appui for appui in paramCoupe['appuis'] if appui['type'] == 'buton']
	dalles = [appui for appui in paramCoupe['appuis'] if appui['type'] == 'dalle']
	charges = paramCoupe['charges']
	couches = paramCoupe['couches']
	excavation = paramCoupe['excavation']
	ep = paramCoupe["param"]["Eppm"]

	# print(tirants)
	Ltirant = 0.0
	for tirant in tirants:
	    Ltirant = max(Ltirant, (tirant['Lu'] + tirant['Ls']/2.0)*math.cos(math.radians(tirant['angle'])))
	
	coteTerre = max(10.0, Ltirant + 2.0)
	for charge in charges:
	    if charge['cote'] == 'Gauche':
	        if charge['type'] == 'Boussinesq':
	            coteTerre = max(charge['d'] + 2.0, coteTerre)
	
	
	# print("Ltirant = ", Ltirant)
	
	coteFouille = 10.0
	for i, exca in enumerate(excavation):
		coteFouille = max(exca['B'] + 2.0, coteFouille)

	scale = round(min(21.0/(paramCoupe["param"]["TN"] - paramCoupe["param"]["AIpmH"]), 17.0/(coteTerre + coteFouille + paramCoupe["param"]["Eppm"]))*1000.0)/1000.0

	# print("scale = ", scale, "coteTerre = ", coteTerre)

	# print("scale", scale)
	txt = ""
	txt += "\\begin{figure}[h!] \n \
	\\begin{tikzpicture}[scale=" + str(scale) + "] \n"
	style = {
		"PANNEAU": {"color": "black", "style": "solid", "line width": "1pt"},
		"PANNEAU_HATCH": {"pattern": "north west lines", "pattern color": "blue"},
		"PANNEAU_FICTIF": {"color": "black", "dash pattern": "on 3pt off 3pt", "line width": "0.5pt"},
		"PANNEAU_TEXT": {"anchor": "south west"},
		"EXCAVATION_TEXT": {"anchor": "south east"},
		"COUCHE_TEXT": {"anchor": "north west"},
		"NAPPE": {"color": "blue", "style": "solid", "line width": "1pt"},
	}

	styleBarDispo = {"color": "black", "style": "dashed", "line width": "2pt"}

	# Panneau réel
	txt += "\draw [" + getStyle(style["PANNEAU"]) + "] (0," + str(paramCoupe["param"]["AIpm"]) + ") rectangle (" + str(paramCoupe["param"]["Eppm"]) + "," + str(paramCoupe["param"]["ASpm"]) + ");\n"

	# Panneau hatch
	txt += "\draw [" + getStyle(style["PANNEAU_HATCH"]) + "] (0," + str(paramCoupe["param"]["AIpmH"]) + ") rectangle (" + str(paramCoupe["param"]["Eppm"]) + "," + str(paramCoupe["param"]["ASpm"]) + ");\n"

	# Panneau fictif
	txt += "\draw [" + getStyle(style["PANNEAU_FICTIF"]) + "] (0," + str(paramCoupe["param"]["ASpm"]) + ") rectangle (" + str(paramCoupe["param"]["Eppm"]) + "," + str(paramCoupe["param"]["TN"]) + ");\n"

	# Panneau niveaux
	for p in ["AIpmH", "AIpm", "ASpm", "TN"]:
		str0 = ""
		if (p == "AIpmH") & (paramCoupe["param"]["AIpmH"] != paramCoupe["param"]["AIpm"]):
			str0 = " (fiche hydraulique)"
		txt += "\draw [" + getStyle(style["PANNEAU_TEXT"]) + "] (" + str(paramCoupe["param"]["Eppm"]) + "," + str(paramCoupe["param"][p]) + ") node  {\\tiny $" + str(paramCoupe["param"][p]) + str0 + "$};\n"
	
	txt += "\draw (" + str(ep*0.5) + "," + str(paramCoupe["param"]["AIpm"]*0.5+paramCoupe["param"]["ASpm"]*0.5) + r") node  {\rotatebox{90}{\tiny Paroi $" + str(ep*100.0) + "$cm}};\n"
	
	hatchSol = {
	    'TN': 'AR-HBONE',
	    'excavation': 'EARTH',
	    'remblai': 'CORK', # EARTH
	    'limon': 'DASH', # DOTS  
	    'sable': 'DASH', # DOTS  
	    'alluvion': 'AR-SAND', # (0.01)
	    'argile': 'CLAY',
	    'eboulis': 'DASH',
	    'marne': 'GRAVEL',
	    'craie': 'DOLMIT',
	    'calcaire': 'DOLMIT',
	    'roche': 'AR-CONC'
	}

	hatchSolColor = {
	    'remblai': 32, # EARTH
	    'limon': 40, # DOTS  
	    'sable': 24, # DOTS  
	    'alluvion': 54, # (0.01)
	    'argile': 64,
	    'eboulis': 40,
	    'marne': 9,
	    'craie': 7,
	    'calcaire': 8,
	    'roche': 9
	}

	print(couches)
	for i, couche in enumerate(couches):
	    coucheNom = "remblai"
	    if (i == 0):
	        sup = paramCoupe['param']['TN']
	    else:
	        # sup = min(couche['sup'],paramCoupe['param']['TN'])
	        sup = couche['sup']
	    # sup = min(couche['sup'],paramCoupe['param']['plateforme'])
	    # sup = max(couche['sup'], paramCoupe['param']['TN'])
	    inf = couche['inf']
	    if i == (len(couches) - 1):
	        inf = min(couche['sup'] - 5.0, paramCoupe["param"]["AIpm"] - 5.0)

	    txtCouche = couche['nom'].upper()

	    txt += "\draw [anchor=north west,text opacity=0.5] (" + str(-coteTerre + 0.5) + "," + str(sup - 0.2) + ") node  {\scriptsize " + txtCouche + "};\n"
	    
	    if (i!=0):
	    	txt += "\draw [anchor=south west] (" + str(-coteTerre) + "," + str(sup) + ") node  {\\tiny $" + str(sup) + "$};\n"
	    
	    txt += "\draw [" + getStyle(style["PANNEAU"]) + ",opacity=0.2] (0," + str(sup) + ") -- (" + str(-coteTerre) + "," + str(sup) + ");\n"

	    # ======================== Côté Fouille =========================
	    if inf < excavation[-1]['niveau']:
	        sup = min(sup, excavation[-1]['niveau'])
	
	        # msp.add_lwpolyline([(ep, sup), (coteFouille, sup)], dxfattribs={'layer': 'COUCHE'})
	        # hatch = msp.add_hatch(dxfattribs={'layer': coucheNom})
	        # with hatch.edit_boundary() as boundary: # edit boundary path (context manager)
	        #     boundary.add_polyline_path([(ep, inf), (ep, sup), (coteFouille, sup), (coteFouille, inf), (ep, inf)], is_closed=1)
	        # # color – AutoCAD Color Index (ACI), ( 0 = BYBLOCK; 256 =BYLAYER)
	        # # set_pattern_fill(name: str, color: int = 7, angle: float = 0.0, scale: float = 1.0, double: int = 0, style: int = 1, pattern_type: int = 1, definition=None) → None
	        # hatch.set_pattern_fill(pattern, 256, 0.0, scale[pattern], 0, 1, 2, definition=None)

	        txt += "\draw [" + getStyle(style["PANNEAU"]) + ",opacity=0.2] (" + str(ep) + "," + str(sup) + ") -- (" + str(coteFouille) + "," + str(sup) + ");\n"
	            
	    for key, value in hatchSolColor.items():
	        if str(key) in couche['nom']:
	            coucheNom = str(key)
	
	    for key in hatchSol.keys():
	        if key in couche['nom'].lower():
	            # ======================== Côté Terre =========================
	            # print(couche['nom'], hatchSol[key])
	            pattern = hatchSol[key]
	                
	            # msp.add_lwpolyline([(0, sup), (-coteTerre, sup)], dxfattribs={'layer': 'COUCHE'})
	
	            # # hatch = msp.add_hatch(dxfattribs={'layer': couche['nom']}) # by default a solid fill hatch with fill color=7 (white/black)
	            # hatch = msp.add_hatch(dxfattribs={'layer': coucheNom}) # by default a solid fill hatch with fill color=7 (white/black)
	            # with hatch.edit_boundary() as boundary: # edit boundary path (context manager)
	            #     boundary.add_polyline_path([(0, inf), (0, sup), (-coteTerre, sup), (-coteTerre, inf), (0, inf)], is_closed=1)
	            # # color – AutoCAD Color Index (ACI), ( 0 = BYBLOCK; 256 =BYLAYER)
	            # # set_pattern_fill(name: str, color: int = 7, angle: float = 0.0, scale: float = 1.0, double: int = 0, style: int = 1, pattern_type: int = 1, definition=None) → None
	            # hatch.set_pattern_fill(pattern, 256, 0.0, scale[pattern], 0, 1, 2, definition=None)
	            # # msp.add_text(couche['nom'].upper(), dxfattribs={'layer': 'COUCHE', 'style': 'COUCHE_STYLE', 'height': 0.45}).set_pos((-coteTerre/2.0, sup/2.0 + inf/2.0), align='MIDDLE_CENTER')

	            # txt += "\draw [" + getStyle(style["PANNEAU_HATCH"]) + "] (0," + str(inf) + ") rectangle (" + str(-coteTerre) + "," + str(sup) + ");\n"
	
	            # txtCouche += r"{\H1.0833x;γ} = " + str(couche['PVh']*10.0) + r"kN/m3, {\H1.0833x;γ}' = " + str(couche['PVd']*10.0) + "kN/m3, pl = " + str(couche['ple']/100.0) + "MPa\n"
	            # txtCouche += "Em = " + str(couche['Em']/100.0) + "MPa, phi = " + str(couche['phi']) + "°, C = " + str(couche['C']*10.0) + "kPa"
	
	            # # https://ezdxf.readthedocs.io/en/stable/dxfentities/mtext.html
	            # msp.add_mtext(txt, 
	            #     dxfattribs={
	            #         'layer': 'COUCHE',
	            #         'style': 'COUCHE_STYLE',
	            #         'attachment_point': 1,
	            #         'char_height': 0.30
	            #     }).set_location((-coteTerre + 0.5, sup - 0.5))
	            
	            # msp.add_text, dxfattribs={'layer': 'COUCHE', 'style': 'COUCHE_STYLE', 'height': 0.45}).set_pos((-coteTerre/2.0, sup/2.0 + inf/2.0 - 0.45), align='MIDDLE_CENTER')
	
	            # sign = '-' if sup < 0.0 else '+'
	            # msp.add_text(sign + str(sup), dxfattribs={'layer': 'COTE', 'style': 'TEXT_STYLE', 'height': 0.35}).set_pos((0.0-0.1, sup+0.1), align='BOTTOM_RIGHT')



				# txt += "\draw [anchor=west,text opacity=0.5] (" + str(-coteTerre + 2.0) + "," + str(sup*0.5 + inf*0.5 - 0.2) + ") node  {\scriptsize " + txtCouche + "};\n"

	            # if (i==0):
				# 	txt += "\draw [anchor=north west] (" + str(-coteTerre) + "," + str(sup) + ") node  {\\tiny $" + str(sup) + "$};\n"
	            # else:
	            # # ======================== Hatch sous la paroi =========================
	            # if inf < AIpmH:
	            #     sup = min(sup, AIpmH)
	            #     msp.add_lwpolyline([(0, sup), (ep, sup)], dxfattribs={'layer': 'COUCHE'})
	            #     hatch = msp.add_hatch(dxfattribs={'layer': coucheNom})
	            #     with hatch.edit_boundary() as boundary: # edit boundary path (context manager)
	            #         boundary.add_polyline_path([(0, inf), (0, sup), (ep, sup), (ep, inf), (0, inf)], is_closed=1)
	            #     # color – AutoCAD Color Index (ACI), ( 0 = BYBLOCK; 256 =BYLAYER)
	            #     # set_pattern_fill(name: str, color: int = 7, angle: float = 0.0, scale: float = 1.0, double: int = 0, style: int = 1, pattern_type: int = 1, definition=None) → None
	            #     hatch.set_pattern_fill(pattern, 256, 0.0, scale[pattern], 0, 1, 2, definition=None)
	
	# ============== Nappe =======================
	nappes = {n: paramCoupe['param'][n] for n in ['EE', 'EH', 'EC', 'EB']}

	di = 0
	ii = 0
	for nappe, niveau in nappes.items():
	    L = 4.0
	    di0 = 2.0
	    if di%2 == 0:
	        di0 = -2.0

	    # x = -coteTerre/4.0 + di0
	    x = -L + di0
	    # x = -(ii + 0.5)*di0
	    stepX = 0.3
	    stepY = 0.2
	    
	    for i in range(3):
	        txt += "\draw [color=blue, solid, line width=0.5pt] (" + str(x - L/2.0 + 2*i*stepX) + "," + str(niveau - i*stepY) + ") -- (" + str(x + L/2.0 - 2*i*stepX) + "," + str(niveau - i*stepY) + ");\n"
	    
	    txt += "\draw [color=blue, anchor=south] (" + str(x) + "," + str(niveau) + ") node  {\\tiny " + nappe + "=$" + str(niveau) + "$};\n"
	    di += 1
	    ii += 1
	
	
	# ============== Excavation =======================
	# Côté Terre
	pattern = 'ANSI31'
	# sup = min(couches[0]['sup'], paramCoupe['param']['plateforme'])
	sup = paramCoupe['param']['TN']
	inf = sup-0.5
	L = coteTerre
	# msp.add_lwpolyline([(0, sup), (-L, sup)], dxfattribs={'layer': 'EXCAVATION'})
	# hatch = msp.add_hatch(dxfattribs={'layer': 'EXCAVATION'})
	# with hatch.edit_boundary() as boundary: # edit boundary path (context manager)
	#     boundary.add_polyline_path([(0, inf), (0, sup), (-L, sup), (-L, inf), (ep, inf)], is_closed=1)
	# hatch.set_pattern_fill(pattern, 256, 0.0, scale[pattern], 0, 1, 2, definition=None)
	
	txt += "\\fill [pattern=north west lines, pattern color=black] (" + str(0) + "," + str(inf) + ") rectangle (" + str(-L) + "," + str(sup) + ");\n"

	# Côté fouille
	minTerre = min([exca['niveau'] for exca in excavation if exca['cote'] == "Gauche"] + 	[couches[0]['sup']])
	minFouille = min([exca['niveau'] for exca in excavation if exca['cote'] == "Droite"])
	
	
	for i, exca in enumerate(excavation):
	    
		sup = exca['niveau']
		inf = exca['niveau']-0.5

		#print(exca)
		if exca['B'] > 0:
			if exca['cote'] == "Droite":
				line = [(ep, sup), (ep + exca['A'], sup), (ep + exca['B'], exca['Z2']), (ep + exca['B']+2.0, exca['Z2'])]
				hatchPoly = [(ep, inf), (ep, sup), (exca['A'], sup), (exca['A'], inf), (ep, inf)]
				textPosA = (exca['A'], exca['niveau'] + 0.1)
				textPosB = (exca['B'], exca['Z2'] + 0.1)
				textAlign = 'BOTTOM_CENTER'
				
				
				for j in range(3):
					txt += "\draw [" + getStyle(style["PANNEAU"]) + "] (" + str(line[j][0]) + "," + str(line[j][1]) + ") -- (" + str(line[j+1][0]) + "," + str(line[j+1][1]) + ");\n"
				
				txt += "\draw [" + getStyle(style["EXCAVATION_TEXT"]) + "] (" + str(textPosA[0]) + "," + str(textPosA[1]) + ") node  {\\tiny $" + str(exca['niveau']) + "(L=" + str(exca['A']) +  "m)" + "$};\n"

				txt += "\draw [" + getStyle(style["EXCAVATION_TEXT"]) + "] (" + str(textPosB[0]) + "," + str(textPosB[1]) + ") node  {\\tiny $" + str(exca['Z2']) + "(L=" + str(exca['B']) +  "m)" + "$};\n"
				
				txt += "\\fill [pattern=north west lines, pattern color=black] (" + str(hatchPoly[0][0]) + "," + str(hatchPoly[0][1]) + ") rectangle (" + str(hatchPoly[2][0]) + "," + str(hatchPoly[2][1]) + ");\n"

			# else:
				# 	line = [(0, sup), (L, sup)]
				# 	hatchPoly = [(0, inf), (0, sup), (L, sup), (L, inf), (0, inf)]
				# 	textPos = (L, exca['niveau'] + 0.1)
				# 	textAlign = 'BOTTOM_CENTER'
		else:
			if exca['cote'] == "Droite":
				L = coteFouille
				if sup < minFouille:
					L = coteFouille/2.0
				line = [(ep, sup), (L, sup)]
				hatchPoly = [(ep, inf), (ep, sup), (L, sup), (L, inf), (ep, inf)]
				textPos = (L, exca['niveau'] + 0.1)
				textAlign = 'BOTTOM_CENTER'
			else:
				L = -coteTerre
				if sup < minTerre:
					L = -coteTerre/2.0
				line = [(0, sup), (L, sup)]
				hatchPoly = [(0, inf), (0, sup), (L, sup), (L, inf), (0, inf)]
				textPos = (L, exca['niveau'] + 0.1)
				textAlign = 'BOTTOM_CENTER'
			
			txt += "\draw [" + getStyle(style["PANNEAU"]) + "] (" + str(line[0][0]) + "," + str(line[0][1]) + ") -- (" + str(line[1][0]) + "," + str(line[1][1]) + ");\n"
			
			txt += "\draw [" + getStyle(style["EXCAVATION_TEXT"]) + "] (" + str(textPos[0]) + "," + str(textPos[1]) + ") node  {\\tiny $" + str(exca['niveau']) + "$};\n"
			
			txt += "\\fill [pattern=north west lines, pattern color=black] (" + str(hatchPoly[0][0]) + "," + str(hatchPoly[0][1]) + ") rectangle (" + str(hatchPoly[2][0]) + "," + str(hatchPoly[2][1]) + ");\n"

		
		
		# {"pattern": "north west lines", "pattern color": "blue"}
		# \fill [orange] (0.1,0.1) rectangle (0.2,0.2);
	    # msp.add_lwpolyline(line, dxfattribs={'layer': 'EXCAVATION'})
	    # hatch = msp.add_hatch(dxfattribs={'layer': 'EXCAVATION'})
	    # with hatch.edit_boundary() as boundary: # edit boundary path (context manager)
	    #     boundary.add_polyline_path(hatchPoly, is_closed=1)
	    # hatch.set_pattern_fill(pattern, 256, 0.0, scale[pattern], 0, 1, 2, definition=None)
	
	    # sign = '' if exca['niveau'] < 0.0 else '+'
	    # msp.add_text(sign + str(exca['niveau']), dxfattribs={'layer': 'COTE', 'style': 'TEXT_STYLE', 'height': 0.35}).set_pos(textPos, align=textAlign)
	
	# ============== Charges =======================
	# Côté terre
	n = 10
	# \draw [->] (A) edge (B) (B) edge (C) (C) edge (D);\draw [->] (A) -- (B) -- (C) -- (D);
	fleche1 = 0.5
	fleche2 = 0.2
	chargeHeights = []
	for i, charge in enumerate(charges):
	    h = 2.0
	    if charge['cote'] == 'Gauche':
	        niveauCharge = min(charge['niveau'], paramCoupe['param']['TN'])
	        # print(charge)
	        if charge['type'] == 'Caquot':
	            niveauCharge = paramCoupe['param']['TN']
	            sup = niveauCharge + h
	            inf = niveauCharge
	            # msp.add_lwpolyline([(0, sup), (-coteTerre, sup)], dxfattribs={'layer': 'CHARGES'})
	            txt += "\draw [color=black, solid, line width=0.5pt] (0," + str(sup) + ") -- (" + str(-coteTerre) + "," + str(sup) + ");\n"
	    
	            step = [-coteTerre/n*i for i in range(n+1)]
	            # Flèche
	            for s in step:
	                # msp.add_lwpolyline([(s, inf), (s, sup)], dxfattribs={'layer': 'CHARGES'})
	                # msp.add_lwpolyline([(s-fleche2, inf+fleche1), (s, inf), (s+fleche2, inf+fleche1)], dxfattribs={'layer': 'CHARGES'})

	                txt += "\draw [->] (" + str(s) + "," + str(sup) + ") -- (" + str(s) + "," + str(inf) + ");\n"

	            # msp.add_text("Q(Caquot)=" + str(round(charge['F']*10.0*100.0)/100.0) + "kN/m²", dxfattribs={'layer': 'CHARGES', 'style': 'TEXT_STYLE', 'height': 0.45}).set_pos((-coteTerre/2.0, sup+0.1), align='BOTTOM_CENTER')

	            txt += "\draw [color=black, anchor=south] (" + str(-coteTerre*0.5) + "," + str(sup) + ") node  {\\tiny Q(Caquot)=$" + str(round(charge['F']*10.0*100.0)/100.0) + "$kN/m²};\n"
	        
	        elif charge['type'] == 'Boussinesq':
	            # print(charge)
	            # if (i>0):
	            #     chargeHeights.append(2.0*charge['F']/chargeHeights[-1])
	            # h = chargeHeights[-1]
	            if (i>0):
	                h = min(2.0*charge['F']/2.0*charges[0]['F'], 4.0)
	            sup = niveauCharge + h
	            inf = niveauCharge
	            end = min(-charge['d'] - 5.0, max(-coteTerre, -charge['d']-charge['L']))

	            # msp.add_lwpolyline([(-charge['d'], sup), (end , sup)], dxfattribs={'layer': 'CHARGES'})
	            txt += "\draw [color=black, solid, line width=0.5pt] (" + str(-charge['d']) + "," + str(sup) + ") -- (" + str(end) + "," + str(sup) + ");\n"

	            step = [(end+charge['d'])/n*i - charge['d'] for i in range(n+1)]
	            # Flèche
	            for s in step:
	                # msp.add_lwpolyline([(s, inf), (s, sup)], dxfattribs={'layer': 'CHARGES'})
	                # msp.add_lwpolyline([(s-fleche2, inf+fleche1), (s, inf), (s+fleche2, inf+fleche1)], dxfattribs={'layer': 'CHARGES'})
	                txt += "\draw [->] (" + str(s) + "," + str(sup) + ") -- (" + str(s) + "," + str(inf) + ");\n"

	            # msp.add_text("Q(Boussinesq)=" + str(round(charge['F']*10.0*100.0)/100.0) + "kN/m²", dxfattribs={'layer': 'CHARGES', 'style': 'TEXT_STYLE', 'height': 0.45}).set_pos(((-charge['d']+end)/2.0, sup+0.1), align='BOTTOM_CENTER')

	            txt += "\draw [color=black, anchor=south] (" + str(-coteTerre*0.5) + "," + str(sup) + ") node  {\\tiny Q(Boussinesq)=$" + str(round(charge['F']*10.0*100.0)/100.0) + "$kN/m²};\n"
	
	            # msp.add_aligned_dim( p1=(0, sup), p2=(-charge['d'], sup), distance = -sup-1, dimstyle='PANNEAU_DIMSTYLE', dxfattribs={
	            # 'layer': 'PANNEAU_DIM',
	            # 'dimtype': 1
	            # })
	
	# ============== Tirants =======================
	for tirant in tirants:
	    # Llibre = tirant['Lu'] - tirant['Ls']/2.0 + ep/math.cos(math.radians(tirant['angle']))
	    Llibre = tirant['Lu'] - tirant['Ls']/2.0
	    Dlibre = 0.18
	    Dscellement = 0.5
	    
	    opacity = "0.2"
	    # print("dxfCoupeType :", ep, ep/math.cos(math.radians(tirant['angle'])), Llibre, tirant['angle'])
	    # =================== Llibre ==================
	    # Axe
	    x1 = ep
	    y1 = tirant['niveau']
	    x2 = x1 - Llibre*math.cos(math.radians(tirant['angle']))
	    y2 = y1 - Llibre*math.sin(math.radians(tirant['angle']))
	    # msp.add_lwpolyline([(x1, y1), (x2, y2)], dxfattribs={'layer': 'APPUI_PROVISOIRE_AXE'})
	    # msp.add_text("Ll =" + str(tirant['Lu'] - tirant['Ls']/2.0) + "m", dxfattribs={'layer': 'APPUI_PROVISOIRE', 'style': 'TEXT_STYLE', 'height': 0.25}).set_pos((x1/2.0 + x2/2.0, y1/2.0 + y2/2.0 + 0.1), align='BOTTOM_CENTER')

	    txt += "\draw [anchor=south] (" + str(x1/2.0 + x2/2.0) + "," + str(y1/2.0 + y2/2.0) + r") node  {\rotatebox{" + str(tirant['angle']) + r"}{\tiny " + "Ll =$" + str(tirant['Lu'] - tirant['Ls']/2.0) + "$m" + "}};\n"

	    txt += "\draw [dash pattern=on 3pt off 4pt on \\the\pgflinewidth off 4pt, opacity=" + opacity + "] (" + str(x1) + "," + str(y1) + ") -- (" + str(x2) + "," + str(y2) + ");\n"
		
	    x1a = x1 - Dlibre/2.0*math.sin(math.radians(tirant['angle']))
	    y1a = y1 + Dlibre/2.0*math.cos(math.radians(tirant['angle']))
	    x1b = x1 + Dlibre/2.0*math.sin(math.radians(tirant['angle']))
	    y1b = y1 - Dlibre/2.0*math.cos(math.radians(tirant['angle']))

	    # Lscellement
	    x1 = x2 + 0.0
	    y1 = y2 + 0.0
	    x2 = x1 - tirant['Ls']*math.cos(math.radians(tirant['angle']))
	    y2 = y1 - tirant['Ls']*math.sin(math.radians(tirant['angle']))
	    # msp.add_lwpolyline([(x1, y1), (x2, y2)], dxfattribs={'layer': 'APPUI_PROVISOIRE_AXE'})
	    # msp.add_text("Ls =" + str(tirant['Ls']) + "m", dxfattribs={'layer': 'APPUI_PROVISOIRE', 'style': 'TEXT_STYLE', 'height': 0.25}).set_pos((x1/2.0 + x2/2.0, y1/2.0 + y2/2.0 + 0.1), align='BOTTOM_CENTER')

	    txt += "\draw [anchor=south] (" + str(x1/2.0 + x2/2.0) + "," + str(y1/2.0 + y2/2.0) + r") node  {\rotatebox{" + str(tirant['angle']) + r"}{\tiny " + "Ls =$" + str(tirant['Ls']) + "$m (" + str(tirant['nToront'])  + " toronts)}};\n"

	    txt += "\draw [dash pattern=on 3pt off 4pt on \\the\pgflinewidth off 4pt, opacity=" + opacity + "] (" + str(x1) + "," + str(y1) + ") -- (" + str(x2) + "," + str(y2) + ");\n"
	
	    # msp.add_text(str(tirant['nToront']) + " toronts (esp =" + str(round(tirant['espacement']*100.0)/100.0) + "m)", dxfattribs={'layer': 'APPUI_PROVISOIRE', 'style': 'TEXT_STYLE', 'height': 0.25}).set_pos((x1, y1), align='BOTTOM_CENTER')
	
	    x2a = x2 - Dlibre/2.0*math.sin(math.radians(tirant['angle']))
	    y2a = y2 + Dlibre/2.0*math.cos(math.radians(tirant['angle']))
	    x2b = x2 + Dlibre/2.0*math.sin(math.radians(tirant['angle']))
	    y2b = y2 - Dlibre/2.0*math.cos(math.radians(tirant['angle']))
	    # msp.add_lwpolyline([(x1a, y1a), (x2a, y2a), (x2b, y2b), (x1b, y1b)], dxfattribs={'layer': 'APPUI_PROVISOIRE'})

	    txt += "\draw [color=black, solid, line width=0.5pt, opacity=" + opacity + "] (" + str(x1a) + "," + str(y1a) + ") -- (" + str(x2a) + "," + str(y2a) + ") -- (" + str(x2b) + "," + str(y2b) + ") -- (" + str(x1b) + "," + str(y1b) + ") -- (" + str(x1a) + "," + str(y1a) + ");\n"

	    x1a = x1 - Dscellement/2.0*math.sin(math.radians(tirant['angle']))
	    y1a = y1 + Dscellement/2.0*math.cos(math.radians(tirant['angle']))
	    x2a = x2 - Dscellement/2.0*math.sin(math.radians(tirant['angle']))
	    y2a = y2 + Dscellement/2.0*math.cos(math.radians(tirant['angle']))
	    x1b = x1 + Dscellement/2.0*math.sin(math.radians(tirant['angle']))
	    y1b = y1 - Dscellement/2.0*math.cos(math.radians(tirant['angle']))
	    x2b = x2 + Dscellement/2.0*math.sin(math.radians(tirant['angle']))
	    y2b = y2 - Dscellement/2.0*math.cos(math.radians(tirant['angle']))
	    # msp.add_lwpolyline([(x1a, y1a), (x2a, y2a)], dxfattribs={'layer': 'APPUI_PROVISOIRE'})
	    # msp.add_lwpolyline([(x1b, y1b), (x2b, y2b)], dxfattribs={'layer': 'APPUI_PROVISOIRE'})

	    txt += "\draw [color=black, solid, line width=1pt, opacity=" + opacity + "] (" + str(x1a) + "," + str(y1a) + ") -- (" + str(x2a) + "," + str(y2a) + ") -- (" + str(x2b) + "," + str(y2b) + ") -- (" + str(x1b) + "," + str(y1b) + ") -- (" + str(x1a) + "," + str(y1a) + ");\n"

	    # sign = '-' if tirant['niveau'] < 0.0 else '+'
	    # msp.add_text(sign + str(tirant['niveau']), dxfattribs={'layer': 'COTE', 'style': 'TEXT_STYLE', 'height': 0.35}).set_pos((ep+0.1, tirant['niveau'] + 0.1), align='BOTTOM_LEFT')

	    txt += "\draw [anchor=south west] (" + str(ep) + "," + str(tirant['niveau']) + ") node  {\\tiny $" + str(tirant['niveau']) + "$};\n"
	    
	
	for da in dalles:
	    epDalle = 0.2
	    txt += "\draw [" + getStyle(style["PANNEAU_FICTIF"]) + "] (" + str(ep) + "," + str(da['niveau']) + ") -- (" + str(coteFouille - 2.0) + "," + str(da['niveau']) + ");\n"
	    txt += "\draw [" + getStyle(style["PANNEAU_FICTIF"]) + "] (" + str(ep) + "," + str(da['niveau'] - epDalle) + ") -- (" + str(coteFouille - 2.0) + "," + str(da['niveau'] - epDalle) + ");\n"
	    txt += "\draw [" + getStyle(style["PANNEAU_TEXT"]) + "] (" + str(ep + coteFouille*0.5) + "," + str(da['niveau']) + ") node  {\\tiny $" + str(da['niveau']) + "$};\n"
		
		
	    # msp.add_lwpolyline([(ep, da['niveau']), (coteFouille, da['niveau'])], dxfattribs={'layer': 'APPUI_DEFINITIF'})
	    # msp.add_lwpolyline([(ep, da['niveau'] - epDalle), (coteFouille, da['niveau'] - epDalle)], dxfattribs={'layer': 'APPUI_DEFINITIF'})
	    # sign = '-' if da['niveau'] < 0.0 else '+'
	    # msp.add_text(sign + str(da['niveau']), dxfattribs={'layer': 'COTE', 'style': 'TEXT_STYLE', 'height': 0.35}).set_pos((coteFouille - 0.1, da['niveau'] + 0.1), align='BOTTOM_RIGHT')

	    

	# print(butons)
	# # ============== Butons =======================
	for buton in butons:

		# Bracons
		if buton['angle'] > 10.0:
			Dbuton = 0.8
			ePlatine = 0.1
			hPlatine = 1.1
			opacity = "0.2"

			# Axe
			# msp.add_lwpolyline([(ep - 0.5, buton['niveau']), (coteFouille/2.0, buton['niveau'])], dxfattribs={'layer': 'APPUI_PROVISOIRE_AXE'})
			#print("textCoupeTypePlot", buton['angle'], math.tan(math.radians(buton['angle'])))
			txt += "\draw [dash pattern=on 3pt off 4pt on \\the\pgflinewidth off 4pt, opacity=" + opacity + "] (" + str(ep  + ePlatine) + "," + str(buton['niveau']) + ") -- (" + str(ep + ePlatine + (buton['niveau'] - paramCoupe['param']['FF'])/math.tan(math.radians(buton['angle']))) + "," + str(paramCoupe['param']['FF']) + ");\n"

			# paramCoupe['param']['FF']

			# Platine
			# msp.add_lwpolyline([(ep, buton['niveau'] - hPlatine/2.0), (ep + ePlatine, buton['niveau'] - hPlatine/2.0), (ep + ePlatine, buton['niveau'] + hPlatine/2.0), (ep, buton['niveau'] + hPlatine/2.0), (ep, buton['niveau'] - hPlatine/2.0)], dxfattribs={'layer':'APPUI_PROVISOIRE'})

			txt += "\draw [color=black, solid, line width=0.5pt, opacity=" + opacity + "] (" + str(ep) + "," + str(buton['niveau'] - hPlatine/2.0) + ") -- (" + str(ep + ePlatine) + "," + str(buton['niveau'] - hPlatine/2.0) + ") -- (" + str(ep + ePlatine) + "," + str(buton['niveau'] + hPlatine/2.0) + ") -- (" + str(ep + ePlatine) + "," + str(buton['niveau'] - hPlatine/2.0) + ") -- (" + str(ep) + "," + str(buton['niveau'] - hPlatine/2.0) + ");\n"

			# Buton
			# msp.add_lwpolyline([(ep + ePlatine, buton['niveau'] + Dbuton/2.0), (coteFouille/2.0 - 0.5, buton['niveau'] + Dbuton/2.0)],dxfattribs={'layer': 'APPUI_PROVISOIRE'})
			# msp.add_lwpolyline([(ep + ePlatine, buton['niveau'] - Dbuton/2.0), (coteFouille/2.0 - 0.5, buton['niveau'] - Dbuton/2.0)],dxfattribs={'layer': 'APPUI_PROVISOIRE'})

			txt += "\draw [color=black, solid, line width=0.5pt, opacity=" + opacity + "] (" + str(ep + ePlatine) + "," + str(buton['niveau'] + Dbuton/2.0) + ") -- (" + str(ep + ePlatine + (buton['niveau'] + Dbuton/2.0 - paramCoupe['param']['FF'])/math.tan(math.radians(buton['angle']))) + "," + str(paramCoupe['param']['FF']) + ");\n"

			txt += "\draw [color=black, solid, line width=0.5pt, opacity=" + opacity + "] (" + str(ep + ePlatine) + "," + str(buton['niveau'] - Dbuton/2.0) + ") -- (" + str(ep + ePlatine + (buton['niveau'] - Dbuton/2.0 - paramCoupe['param']['FF'])/math.tan(math.radians(buton['angle']))) + "," + str(paramCoupe['param']['FF']) + ");\n"

			# sign = '-' if buton['niveau'] < 0.0 else '+'
			# msp.add_text(sign + str(buton['niveau']), dxfattribs={'layer': 'COTE', 'style': 'TEXT_STYLE', 'height': 0.35}).set_pos((ep+0.1,buton['niveau'] + 0.1), align='BOTTOM_LEFT')

			txt += "\draw [anchor=south west] (" + str(ep) + "," + str(buton['niveau']) + ") node  {\\tiny $" + str(buton['niveau']) + "$};\n"

		else:
			Dbuton = 0.8
			ePlatine = 0.1
			hPlatine = 1.1
			opacity = "0.2"

			# Axe
			# msp.add_lwpolyline([(ep - 0.5, buton['niveau']), (coteFouille/2.0, buton['niveau'])], dxfattribs={'layer': 'APPUI_PROVISOIRE_AXE'})
			txt += "\draw [dash pattern=on 3pt off 4pt on \\the\pgflinewidth off 4pt, opacity=" + opacity + "] (" + str(ep - 0.3) + "," + str(buton['niveau']) + ") -- (" + str(coteFouille/2.0) + "," + str(buton['niveau']) + ");\n"

			# Platine
			# msp.add_lwpolyline([(ep, buton['niveau'] - hPlatine/2.0), (ep + ePlatine, buton['niveau'] - hPlatine/2.0), (ep + ePlatine, buton['niveau'] + hPlatine/2.0), (ep, buton['niveau'] + hPlatine/2.0), (ep, buton['niveau'] - hPlatine/2.0)], dxfattribs={'layer':'APPUI_PROVISOIRE'})

			txt += "\draw [color=black, solid, line width=0.5pt, opacity=" + opacity + "] (" + str(ep) + "," + str(buton['niveau'] - hPlatine/2.0) + ") -- (" + str(ep + ePlatine) + "," + str(buton['niveau'] - hPlatine/2.0) + ") -- (" + str(ep + ePlatine) + "," + str(buton['niveau'] + hPlatine/2.0) + ") -- (" + str(ep + ePlatine) + "," + str(buton['niveau'] - hPlatine/2.0) + ") -- (" + str(ep) + "," + str(buton['niveau'] - hPlatine/2.0) + ");\n"

			# Buton
			# msp.add_lwpolyline([(ep + ePlatine, buton['niveau'] + Dbuton/2.0), (coteFouille/2.0 - 0.5, buton['niveau'] + Dbuton/2.0)],dxfattribs={'layer': 'APPUI_PROVISOIRE'})
			# msp.add_lwpolyline([(ep + ePlatine, buton['niveau'] - Dbuton/2.0), (coteFouille/2.0 - 0.5, buton['niveau'] - Dbuton/2.0)],dxfattribs={'layer': 'APPUI_PROVISOIRE'})

			txt += "\draw [color=black, solid, line width=0.5pt, opacity=" + opacity + "] (" + str(ep + ePlatine) + "," + str(buton['niveau'] + Dbuton/2.0) + ") -- (" + str(coteFouille/2.0 - 0.5) + "," + str(buton['niveau'] + Dbuton/2.0) + ");\n"

			txt += "\draw [color=black, solid, line width=0.5pt, opacity=" + opacity + "] (" + str(ep + ePlatine) + "," + str(buton['niveau'] - Dbuton/2.0) + ") -- (" + str(coteFouille/2.0 - 0.5) + "," + str(buton['niveau'] - Dbuton/2.0) + ");\n"

			# sign = '-' if buton['niveau'] < 0.0 else '+'
			# msp.add_text(sign + str(buton['niveau']), dxfattribs={'layer': 'COTE', 'style': 'TEXT_STYLE', 'height': 0.35}).set_pos((ep+0.1,buton['niveau'] + 0.1), align='BOTTOM_LEFT')

			txt += "\draw [anchor=south west] (" + str(ep) + "," + str(buton['niveau']) + ") node  {\\tiny $" + str(buton['niveau']) + "$};\n"
	

	txt +="	\end{tikzpicture} \n \
	\caption{" + param["caption"] + "} \n \
	\label{Label} \n \
\end{figure} \n "

	return txt
