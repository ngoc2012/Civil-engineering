# -*- coding: utf-8 -*-
def distanceDim(start, end, d):
    if abs(start['x'] - end['x']) > abs(start['y'] - end['y']):
        distance = -start['y']/2.0 - end['y']/2.0 + d
    else:
        distance = -start['x']/2.0 - end['x']/2.0 + d
    return distance

# def cote(niveau):

# def dxfCoupeType(paramCoupe, K4P):
def dxfCoupeType(paramCoupe, typeCoupe, K4P = None):
    import ezdxf
    dwg = ezdxf.new('AC1015')  # hatch requires the DXF R2000 (AC1015) format or later
    msp = dwg.modelspace()  # adding entities to the model space

    # ============== LINETYPE =======================
    from Dxf.dxfLinetype import dxfLinetype
    linetypes = dxfLinetype("C:/Users/mnnguyen/Documents/Luclak/Dxf/dwgviewr.lin")

    # Colors: 1: red | 2: yellow | 3: green | 4: Ocean | 5: Blue | 6: Purple | 7: white| 8: dark grey | 9: light grey
    # 32, 40, Buton: 30 Axe buton: 9
    # Pattern: GRATE (caillebotis)
    # AR-BRELM: tuong cu, AR-RROOF: da phien mong, DOLMIT: da phien day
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

    scale = {
        'AR-HBONE': 0.5,
        'EARTH': 0.5,
        'CORK': 0.5, # EARTH
        'DASH': 0.5, # DOTS  
        'AR-SAND': 0.5, # (0.01)
        'CLAY': 0.5,
        'GRAVEL': 0.5,
        'DOLMIT': 0.5,
        'AR-CONC': 0.5,
        'ANSI31': 0.5,
    }
    for typename in ['CENTER', 'DASHED']:
        dwg.linetypes.new(name=typename, dxfattribs={'description': linetypes[typename][1], 'pattern': linetypes[typename][2]})

    # ============== LAYER =======================
    dwg.layers.new(name='PANNEAU', dxfattribs={'color': 7})
    dwg.layers.new(name='PANNEAU_FICTIF', dxfattribs={'linetype': 'DASHED', 'color': 7})
    dwg.layers.new(name='COUCHE', dxfattribs={'color': 7})
    dwg.layers.new(name='COUCHE_PROP', dxfattribs={'color': 7})
    dwg.layers.new(name='NAPPE', dxfattribs={'color': 5})
    dwg.layers.new(name='TEXT', dxfattribs={'color': 7})
    dwg.layers.new(name='EXCAVATION', dxfattribs={'color': 7})
    dwg.layers.new(name='CHARGES', dxfattribs={'color': 7})
    dwg.layers.new(name='APPUI_PROVISOIRE_AXE', dxfattribs={'linetype': 'CENTER','color': 9})
    dwg.layers.new(name='APPUI_PROVISOIRE', dxfattribs={'color': 7})
    dwg.layers.new(name='APPUI_DEFINITIF', dxfattribs={'linetype': 'DASHED', 'color': 1})
    dwg.layers.new(name='COTE', dxfattribs={'color': 7})
    dwg.layers.new(name='PANNEAU_DIM', dxfattribs={'color': 7})

    for coucheNom in hatchSolColor.keys():
        dwg.layers.new(name=coucheNom, dxfattribs={'color': hatchSolColor[coucheNom]})

    # ============== TEXT STYLES =======================
    dwg.styles.new('COUCHE_STYLE', dxfattribs={'font': 'arial.ttf', 'width': 1.0}) # Arial, default width factor of 0.8
    dwg.styles.new('COUCHE_PROP_STYLE', dxfattribs={'font': 'arial.ttf', 'width': 0.8}) # Arial, default width factor of 0.8
    dwg.styles.new('TEXT_STYLE', dxfattribs={'font': 'arial.ttf', 'width': 0.8}) # Arial, default width factor of 0.8
    dwg.styles.new('PANNEAU_LABEL_STYLE', dxfattribs={'font': 'arial.ttf', 'width': 0.8}) # Arial, default width factor of 0.8

    dwg.dimstyles.new(name='PANNEAU_DIMSTYLE', dxfattribs={
        'dimexe': 0.1,
        'dimasz': 0.2,  # Scale factor arrows
        'dimexo': 0.1, # Distance from origin points to extension lines. (default imperial=0.0625, default metric=0.625)
        'dimtxt': 0.2, # Size of dimension text. (default imperial=0.28, default metric=2.5)
        'dimdec': 3, # Decimal places for dimension values. (default imperial=4, default metric=2)
        # 'dimdsep': ??, # Specifies a single character to use as a decimal separator. (default imperial=”.”, default metric=”,”)
        'dimdli': 0.75, # Incremental spacing between baseline dimensions. (default imperial=0.38, default metric=3.75)
        # 'dimpost': "<> m", # Prefix/suffix for primary units dimension values.
        'dimtxsty': 'PANNEAU_LABEL_STYLE', # Text style used for dimension text by name
        'dimgap': 0.1, # Gap size between dimension line and dimension text. (default imperial=0.09, default metric=0.625)
    })
    
    # ============== PANNEAU =======================
    # ep = paramCoupe['epaisseur']
    if typeCoupe == "KREA":
        ep = round(pow(12*float(K4P['EI'])/20000000, 0.3333),2)
        ASpm = float(K4P['sup'])
        AIpm = float(K4P['inf'])
    elif typeCoupe == "RIDO":
        ep = paramCoupe['param']['Eppm']
        ASpm = min(paramCoupe['param']['ASpm'], paramCoupe['param']['plateforme'])
        AIpmH = paramCoupe['param']['AIpmH']
        AIpm = paramCoupe['param']['AIpm']

    if (paramCoupe['param']['TN'] > paramCoupe['param']['ASpm']):
        msp.add_lwpolyline([(0, ASpm), (0, paramCoupe['param']['TN']), (ep, paramCoupe['param']['TN']), (ep, ASpm)], dxfattribs={'layer': 'PANNEAU_FICTIF'})
    

    msp.add_lwpolyline([(0, AIpmH), (ep, AIpmH), (ep, ASpm), (0, ASpm), (0, AIpmH)], dxfattribs={'layer': 'PANNEAU'})
    
    sign = '' if ASpm < 0.0 else '+'
    msp.add_text(sign + str(ASpm), dxfattribs={'layer': 'COTE', 'style': 'TEXT_STYLE', 'height': 0.35}).set_pos((ep+0.1, ASpm+0.1), align='BOTTOM_LEFT')
    

    if AIpmH != AIpm:
        msp.add_lwpolyline([(0, AIpm), (ep, AIpm)], dxfattribs={'layer': 'PANNEAU'})
        sign = '' if AIpmH < 0.0 else '+'
        msp.add_text("Fiche hydraulique " + sign + str(AIpmH), dxfattribs={'layer': 'COTE', 'style': 'TEXT_STYLE', 'height': 0.35}).set_pos((ep+0.1, AIpmH+0.1), align='BOTTOM_LEFT')
        sign = '' if AIpm < 0.0 else '+'
        msp.add_text("Fiche mécanique " + sign + str(AIpm), dxfattribs={'layer': 'COTE', 'style': 'TEXT_STYLE', 'height': 0.35}).set_pos((ep+0.1, AIpm+0.1), align='BOTTOM_LEFT')
    else:
        sign = '' if AIpmH < 0.0 else '+'
        msp.add_text(sign + str(AIpmH), dxfattribs={'layer': 'COTE', 'style': 'TEXT_STYLE', 'height': 0.35}).set_pos((ep+0.1, AIpmH+0.1), align='BOTTOM_LEFT')

    msp.add_aligned_dim( p1=(0.0, AIpmH), p2=(ep, AIpmH), distance = AIpmH - 0.7, dimstyle='PANNEAU_DIMSTYLE', dxfattribs={
        'layer': 'PANNEAU_DIM',
        'dimtype': 1
        })

    # ============== COUPE NAME =======================
    msp.add_text(paramCoupe['nom'], dxfattribs={'layer': 'TEXT', 'style': 'TEXT_STYLE', 'height': 1.0}).set_pos((0, ASpm + 5.0), align='BOTTOM_CENTER')

    # print(typeCoupe)
    # ============== COUCHES =======================
    # L tirant
    import math
    import random
    Ltirant = 0.0
    if typeCoupe == "KREA":
        tirants = K4P['tirants']
        butons = K4P['butons']
        charges = K4P['charges']
        couches = K4P['couches']
        excavation = K4P['excavation']
    elif typeCoupe == "RIDO":
        tirants = [appui for appui in paramCoupe['appuis'] if appui['type'] == 'tirant']
        butons = [appui for appui in paramCoupe['appuis'] if appui['type'] == 'buton']
        dalles = [appui for appui in paramCoupe['appuis'] if appui['type'] == 'dalle']
        charges = paramCoupe['charges']
        couches = paramCoupe['couches']
        excavation = paramCoupe['excavation']
    # print(tirants)
    # print(charges)
    # print(couches)
    # print(excavation)

    for tirant in tirants:
        Ltirant = max(Ltirant, (tirant['Lu'] + tirant['Ls']/2.0)*math.cos(math.radians(tirant['angle'])))

    coteTerre = max(10.0, Ltirant + 5.0)
    for charge in charges:
        if charge['cote'] == 'Gauche':
            if charge['type'] == 'Boussinesq':
                coteTerre = max(charge['d'] + 5.0, coteTerre)
    

    coteFouille = 10.0
    # print(couches)
    #{'id': 1, 'nom': ' 1 - Remblais', 'sup': 10.8, 'inf': 8.8, 'PVh': 2.0, 'PVd': 1.0, 'Ka': 0.321, 'K0': 0.546, 'Kp': 4.052, 'C': 0.0, 'phi': 27.0, 'Da': 0.667, 'Dp': -0.667, 'Re': 612.6, 'Em': 500.0, 'alpha': 0.333, 'typeSols': 1}
    
    for i, couche in enumerate(couches):
        coucheNom = "remblai"
        for key, value in hatchSolColor.items():
            if str(key) in couche['nom']:
                coucheNom = str(key)

        # dwg.layers.new(name="couche" + str(i), dxfattribs={'color': random.choice([32, 40, 24, 54, 64])})
        # dwg.layers.new(name="couche" + str(i), dxfattribs={'color': color})
        for key in hatchSol.keys():
            if key in couche['nom'].lower():
                # ======================== Côté Terre =========================
                # print(couche['nom'], hatchSol[key])
                pattern = hatchSol[key]
                if (i == 0):
                    sup = paramCoupe['param']['TN']
                else:
                    # sup = min(couche['sup'],paramCoupe['param']['TN'])
                    sup = couche['sup']
                # sup = min(couche['sup'],paramCoupe['param']['plateforme'])
                # sup = max(couche['sup'], paramCoupe['param']['TN'])
                inf = couche['inf']
                if i == (len(couches) - 1):
                    inf = min(couche['sup'] - 5.0, AIpmH - 5.0)
                    
                msp.add_lwpolyline([(0, sup), (-coteTerre, sup)], dxfattribs={'layer': 'COUCHE'})

                # hatch = msp.add_hatch(dxfattribs={'layer': couche['nom']}) # by default a solid fill hatch with fill color=7 (white/black)
                hatch = msp.add_hatch(dxfattribs={'layer': coucheNom}) # by default a solid fill hatch with fill color=7 (white/black)
                with hatch.edit_boundary() as boundary: # edit boundary path (context manager)
                    boundary.add_polyline_path([(0, inf), (0, sup), (-coteTerre, sup), (-coteTerre, inf), (0, inf)], is_closed=1)
                # color – AutoCAD Color Index (ACI), ( 0 = BYBLOCK; 256 =BYLAYER)
                # set_pattern_fill(name: str, color: int = 7, angle: float = 0.0, scale: float = 1.0, double: int = 0, style: int = 1, pattern_type: int = 1, definition=None) → None
                hatch.set_pattern_fill(pattern, 256, 0.0, scale[pattern], 0, 1, 2, definition=None)
                # msp.add_text(couche['nom'].upper(), dxfattribs={'layer': 'COUCHE', 'style': 'COUCHE_STYLE', 'height': 0.45}).set_pos((-coteTerre/2.0, sup/2.0 + inf/2.0), align='MIDDLE_CENTER')

                txt = couche['nom'].upper() + "\n"
                txt += r"{\H1.0833x;γ} = " + str(couche['PVh']*10.0) + r"kN/m3, {\H1.0833x;γ}' = " + str(couche['PVd']*10.0) + "kN/m3, pl = " + str(couche['ple']/100.0) + "MPa\n"
                txt += "Em = " + str(couche['Em']/100.0) + "MPa, phi = " + str(couche['phi']) + "°, C = " + str(couche['C']*10.0) + "kPa"

                # https://ezdxf.readthedocs.io/en/stable/dxfentities/mtext.html
                msp.add_mtext(txt, 
                    dxfattribs={
                        'layer': 'COUCHE',
                        'style': 'COUCHE_STYLE',
                        'attachment_point': 1,
                        'char_height': 0.30
                    }).set_location((-coteTerre + 0.5, sup - 0.5))
                
                # msp.add_text, dxfattribs={'layer': 'COUCHE', 'style': 'COUCHE_STYLE', 'height': 0.45}).set_pos((-coteTerre/2.0, sup/2.0 + inf/2.0 - 0.45), align='MIDDLE_CENTER')

                sign = '-' if sup < 0.0 else '+'
                msp.add_text(sign + str(sup), dxfattribs={'layer': 'COTE', 'style': 'TEXT_STYLE', 'height': 0.35}).set_pos((0.0-0.1, sup+0.1), align='BOTTOM_RIGHT')

                # ======================== Côté Fouille =========================
                if inf < excavation[-1]['niveau']:
                    sup = min(sup, excavation[-1]['niveau'])

                    msp.add_lwpolyline([(ep, sup), (coteFouille, sup)], dxfattribs={'layer': 'COUCHE'})
                    hatch = msp.add_hatch(dxfattribs={'layer': coucheNom})
                    with hatch.edit_boundary() as boundary: # edit boundary path (context manager)
                        boundary.add_polyline_path([(ep, inf), (ep, sup), (coteFouille, sup), (coteFouille, inf), (ep, inf)], is_closed=1)
                    # color – AutoCAD Color Index (ACI), ( 0 = BYBLOCK; 256 =BYLAYER)
                    # set_pattern_fill(name: str, color: int = 7, angle: float = 0.0, scale: float = 1.0, double: int = 0, style: int = 1, pattern_type: int = 1, definition=None) → None
                    hatch.set_pattern_fill(pattern, 256, 0.0, scale[pattern], 0, 1, 2, definition=None)
                
                # ======================== Sous la paroi =========================
                if inf < AIpmH:
                    sup = min(sup, AIpmH)
                    msp.add_lwpolyline([(0, sup), (ep, sup)], dxfattribs={'layer': 'COUCHE'})
                    hatch = msp.add_hatch(dxfattribs={'layer': coucheNom})
                    with hatch.edit_boundary() as boundary: # edit boundary path (context manager)
                        boundary.add_polyline_path([(0, inf), (0, sup), (ep, sup), (ep, inf), (0, inf)], is_closed=1)
                    # color – AutoCAD Color Index (ACI), ( 0 = BYBLOCK; 256 =BYLAYER)
                    # set_pattern_fill(name: str, color: int = 7, angle: float = 0.0, scale: float = 1.0, double: int = 0, style: int = 1, pattern_type: int = 1, definition=None) → None
                    hatch.set_pattern_fill(pattern, 256, 0.0, scale[pattern], 0, 1, 2, definition=None)
    
    # ============== Nappe =======================
    if typeCoupe == "KREA":
        nappes = {'EC': float(K4P['nappe'])}
    elif typeCoupe == "RIDO":
        nappes = {n: paramCoupe['param'][n] for n in ['EE', 'EH', 'EC', 'EB']}
    
    di = 0
    for nappe, niveau in nappes.items():
        di0 = 3.0
        if di%2 == 0:
            di0 = -3.0

        x = -coteTerre/2.0 + di0
        stepX = 0.1
        stepY = 0.2
        L = 4.0
        for i in range(5):
            msp.add_lwpolyline([(x - L/2.0 + 2*i*stepX, niveau - i*stepY), (x + L/2.0 - 2*i*stepX, niveau - i*stepY)], dxfattribs={'layer': 'NAPPE'})
        
        sign = '' if niveau < 0.0 else '+'
        msp.add_text(nappe + " " + sign + str(niveau), dxfattribs={'layer': 'NAPPE', 'style': 'TEXT_STYLE', 'height': 0.35}).set_pos((x, niveau + 0.1), align='BOTTOM_CENTER')

        di += 1

    
    # ============== Excavation =======================
    # Côté Terre
    pattern = 'ANSI31'
    # sup = min(couches[0]['sup'], paramCoupe['param']['plateforme'])
    sup = paramCoupe['param']['TN']
    inf = sup-0.5
    L = coteTerre
    msp.add_lwpolyline([(0, sup), (-L, sup)], dxfattribs={'layer': 'EXCAVATION'})
    hatch = msp.add_hatch(dxfattribs={'layer': 'EXCAVATION'})
    with hatch.edit_boundary() as boundary: # edit boundary path (context manager)
        boundary.add_polyline_path([(0, inf), (0, sup), (-L, sup), (-L, inf), (ep, inf)], is_closed=1)
    hatch.set_pattern_fill(pattern, 256, 0.0, scale[pattern], 0, 1, 2, definition=None)
    
    # Côté fouille
    minTerre = min([exca['niveau'] for exca in excavation if exca['cote'] == "Gauche"] + [couches[0]['sup']])
    minFouille = min([exca['niveau'] for exca in excavation if exca['cote'] == "Droite"])

    for i, exca in enumerate(excavation):
        
        
        sup = exca['niveau']
        inf = exca['niveau']-0.5

        if exca['cote'] == "Droite":
            L = coteFouille
            if sup < minFouille:
                L = coteFouille/2.0
            line = [(ep, sup), (L, sup)]
            hatchPoly = [(ep, inf), (ep, sup), (L, sup), (L, inf), (ep, inf)]
            textPos = (L/2.0, exca['niveau'] + 0.1)
            textAlign = 'BOTTOM_CENTER'
        else:
            L = -coteTerre
            if sup < minTerre:
                L = -coteTerre/2.0
            line = [(0, sup), (L, sup)]
            hatchPoly = [(0, inf), (0, sup), (L, sup), (L, inf), (0, inf)]
            textPos = (L/2.0, exca['niveau'] + 0.1)
            textAlign = 'BOTTOM_CENTER'
        
        msp.add_lwpolyline(line, dxfattribs={'layer': 'EXCAVATION'})
        hatch = msp.add_hatch(dxfattribs={'layer': 'EXCAVATION'})
        with hatch.edit_boundary() as boundary: # edit boundary path (context manager)
            boundary.add_polyline_path(hatchPoly, is_closed=1)
        hatch.set_pattern_fill(pattern, 256, 0.0, scale[pattern], 0, 1, 2, definition=None)

        sign = '' if exca['niveau'] < 0.0 else '+'
        msp.add_text(sign + str(exca['niveau']), dxfattribs={'layer': 'COTE', 'style': 'TEXT_STYLE', 'height': 0.35}).set_pos(textPos, align=textAlign)
    
    # ============== Charges =======================
    # Côté terre
    n = 10
    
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
                msp.add_lwpolyline([(0, sup), (-coteTerre, sup)], dxfattribs={'layer': 'CHARGES'})
                step = [-coteTerre/n*i for i in range(n+1)]
                # Flèche
                for s in step:
                    msp.add_lwpolyline([(s, inf), (s, sup)], dxfattribs={'layer': 'CHARGES'})
                    msp.add_lwpolyline([(s-fleche2, inf+fleche1), (s, inf), (s+fleche2, inf+fleche1)], dxfattribs={'layer': 'CHARGES'})
                msp.add_text("Q(Caquot)=" + str(round(charge['F']*10.0*100.0)/100.0) + "kN/m²", dxfattribs={'layer': 'CHARGES', 'style': 'TEXT_STYLE', 'height': 0.45}).set_pos((-coteTerre/2.0, sup+0.1), align='BOTTOM_CENTER')
            
            elif charge['type'] == 'Boussinesq':
                # print(charge)
                # if (i>0):
                #     chargeHeights.append(2.0*charge['F']/chargeHeights[-1])
                # h = chargeHeights[-1]
                if (i>0):
                    h = 2.0*charge['F']/2.0*charges[0]['F']
                sup = niveauCharge + h
                inf = niveauCharge
                end = min(-charge['d'] - 5.0, max(-coteTerre, -charge['d']-charge['L']))
                msp.add_lwpolyline([(-charge['d'], sup), (end , sup)], dxfattribs={'layer': 'CHARGES'})
                step = [(end+charge['d'])/n*i - charge['d'] for i in range(n+1)]
                # Flèche
                for s in step:
                    msp.add_lwpolyline([(s, inf), (s, sup)], dxfattribs={'layer': 'CHARGES'})
                    msp.add_lwpolyline([(s-fleche2, inf+fleche1), (s, inf), (s+fleche2, inf+fleche1)], dxfattribs={'layer': 'CHARGES'})
                msp.add_text("Q(Boussinesq)=" + str(round(charge['F']*10.0*100.0)/100.0) + "kN/m²", dxfattribs={'layer': 'CHARGES', 'style': 'TEXT_STYLE', 'height': 0.45}).set_pos(((-charge['d']+end)/2.0, sup+0.1), align='BOTTOM_CENTER')

                msp.add_aligned_dim( p1=(0, sup), p2=(-charge['d'], sup), distance = -sup-1, dimstyle='PANNEAU_DIMSTYLE', dxfattribs={
                'layer': 'PANNEAU_DIM',
                'dimtype': 1
                })
    
    # ============== Tirants =======================
    for tirant in tirants:
        # Llibre = tirant['Lu'] - tirant['Ls']/2.0 + ep/math.cos(math.radians(tirant['angle']))
        Llibre = tirant['Lu'] - tirant['Ls']/2.0
        Dlibre = 0.18
        Dscellement = 0.5
        
        # print("dxfCoupeType :", ep, ep/math.cos(math.radians(tirant['angle'])), Llibre, tirant['angle'])
        # =================== Llibre ==================
        # Axe
        x1 = ep
        y1 = tirant['niveau']
        x2 = x1 - Llibre*math.cos(math.radians(tirant['angle']))
        y2 = y1 - Llibre*math.sin(math.radians(tirant['angle']))
        msp.add_lwpolyline([(x1, y1), (x2, y2)], dxfattribs={'layer': 'APPUI_PROVISOIRE_AXE'})
        msp.add_text("Ll =" + str(tirant['Lu'] - tirant['Ls']/2.0) + "m", dxfattribs={'layer': 'APPUI_PROVISOIRE', 'style': 'TEXT_STYLE', 'height': 0.25}).set_pos((x1/2.0 + x2/2.0, y1/2.0 + y2/2.0 + 0.1), align='BOTTOM_CENTER')

        x1a = x1 - Dlibre/2.0*math.sin(math.radians(tirant['angle']))
        y1a = y1 + Dlibre/2.0*math.cos(math.radians(tirant['angle']))
        x1b = x1 + Dlibre/2.0*math.sin(math.radians(tirant['angle']))
        y1b = y1 - Dlibre/2.0*math.cos(math.radians(tirant['angle']))

        # Lscellement
        x1 = x2 + 0.0
        y1 = y2 + 0.0
        x2 = x1 - tirant['Ls']*math.cos(math.radians(tirant['angle']))
        y2 = y1 - tirant['Ls']*math.sin(math.radians(tirant['angle']))
        msp.add_lwpolyline([(x1, y1), (x2, y2)], dxfattribs={'layer': 'APPUI_PROVISOIRE_AXE'})
        msp.add_text("Ls =" + str(tirant['Ls']) + "m", dxfattribs={'layer': 'APPUI_PROVISOIRE', 'style': 'TEXT_STYLE', 'height': 0.25}).set_pos((x1/2.0 + x2/2.0, y1/2.0 + y2/2.0 + 0.1), align='BOTTOM_CENTER')

        msp.add_text(str(tirant['nToront']) + " toronts (esp =" + str(round(tirant['espacement']*100.0)/100.0) + "m)", dxfattribs={'layer': 'APPUI_PROVISOIRE', 'style': 'TEXT_STYLE', 'height': 0.25}).set_pos((x1, y1), align='BOTTOM_CENTER')

        x2a = x2 - Dlibre/2.0*math.sin(math.radians(tirant['angle']))
        y2a = y2 + Dlibre/2.0*math.cos(math.radians(tirant['angle']))
        x2b = x2 + Dlibre/2.0*math.sin(math.radians(tirant['angle']))
        y2b = y2 - Dlibre/2.0*math.cos(math.radians(tirant['angle']))
        msp.add_lwpolyline([(x1a, y1a), (x2a, y2a), (x2b, y2b), (x1b, y1b)], dxfattribs={'layer': 'APPUI_PROVISOIRE'})

        x1a = x1 - Dscellement/2.0*math.sin(math.radians(tirant['angle']))
        y1a = y1 + Dscellement/2.0*math.cos(math.radians(tirant['angle']))
        x2a = x2 - Dscellement/2.0*math.sin(math.radians(tirant['angle']))
        y2a = y2 + Dscellement/2.0*math.cos(math.radians(tirant['angle']))
        x1b = x1 + Dscellement/2.0*math.sin(math.radians(tirant['angle']))
        y1b = y1 - Dscellement/2.0*math.cos(math.radians(tirant['angle']))
        x2b = x2 + Dscellement/2.0*math.sin(math.radians(tirant['angle']))
        y2b = y2 - Dscellement/2.0*math.cos(math.radians(tirant['angle']))
        msp.add_lwpolyline([(x1a, y1a), (x2a, y2a)], dxfattribs={'layer': 'APPUI_PROVISOIRE'})
        msp.add_lwpolyline([(x1b, y1b), (x2b, y2b)], dxfattribs={'layer': 'APPUI_PROVISOIRE'})

        # {\fArial|b0|i0|c0|p34;\H1.2083x;α}
        sign = '-' if tirant['niveau'] < 0.0 else '+'
        msp.add_text(sign + str(tirant['niveau']), dxfattribs={'layer': 'COTE', 'style': 'TEXT_STYLE', 'height': 0.35}).set_pos((ep+0.1, tirant['niveau'] + 0.1), align='BOTTOM_LEFT')
        
    
    for da in dalles:
        epDalle = 0.2
        msp.add_lwpolyline([(ep, da['niveau']), (coteFouille, da['niveau'])], dxfattribs={'layer': 'APPUI_DEFINITIF'})
        msp.add_lwpolyline([(ep, da['niveau'] - epDalle), (coteFouille, da['niveau'] - epDalle)], dxfattribs={'layer': 'APPUI_DEFINITIF'})
        sign = '-' if da['niveau'] < 0.0 else '+'
        msp.add_text(sign + str(da['niveau']), dxfattribs={'layer': 'COTE', 'style': 'TEXT_STYLE', 'height': 0.35}).set_pos((coteFouille - 0.1, da['niveau'] + 0.1), align='BOTTOM_RIGHT')
    # print(butons)
    # ============== Butons =======================
    for buton in butons:
        Dbuton = 0.6
        ePlatine = 0.1
        hPlatine = 1.5
        msp.add_lwpolyline([(ep - 0.5, buton['niveau']), (coteFouille/2.0, buton['niveau'])], dxfattribs={'layer': 'APPUI_PROVISOIRE_AXE'})
        # Platine
        msp.add_lwpolyline([(ep, buton['niveau'] - hPlatine/2.0), (ep + ePlatine, buton['niveau'] - hPlatine/2.0), (ep + ePlatine, buton['niveau'] + hPlatine/2.0), (ep, buton['niveau'] + hPlatine/2.0), (ep, buton['niveau'] - hPlatine/2.0)], dxfattribs={'layer':'APPUI_PROVISOIRE'})
        # Buton
        msp.add_lwpolyline([(ep + ePlatine, buton['niveau'] + Dbuton/2.0), (coteFouille/2.0 - 0.5, buton['niveau'] + Dbuton/2.0)],dxfattribs={'layer': 'APPUI_PROVISOIRE'})
        msp.add_lwpolyline([(ep + ePlatine, buton['niveau'] - Dbuton/2.0), (coteFouille/2.0 - 0.5, buton['niveau'] - Dbuton/2.0)],dxfattribs={'layer': 'APPUI_PROVISOIRE'})
        sign = '-' if buton['niveau'] < 0.0 else '+'
        msp.add_text(sign + str(buton['niveau']), dxfattribs={'layer': 'COTE', 'style': 'TEXT_STYLE', 'height': 0.35}).set_pos((ep+0.1,buton['niveau'] + 0.1), align='BOTTOM_LEFT')
    """
        if not buton['provisoire']:
            
        else:
            Dbuton = 1.0
            ePlatine = 0.1
            hPlatine = 1.5

            if buton['cote'] == "Droite":
                # Axe
                msp.add_lwpolyline([(ep - 0.5, buton['niveau']), (coteFouille/2.0, buton['niveau'])], dxfattribs={'layer': 'APPUI_PROVISOIRE_AXE'})
                # Platine
                msp.add_lwpolyline([(ep, buton['niveau'] - hPlatine/2.0), (ep + ePlatine, buton['niveau'] - hPlatine/2.0), (ep + ePlatine, buton['niveau'] + hPlatine/2.0), (ep, buton['niveau'] + hPlatine/2.0), (ep, buton['niveau'] - hPlatine/2.0)], dxfattribs={'layer': 'APPUI_PROVISOIRE'})
                # Buton
                msp.add_lwpolyline([(ep + ePlatine, buton['niveau'] + Dbuton/2.0), (coteFouille/2.0 - 0.5, buton['niveau'] + Dbuton/2.0)], dxfattribs={'layer': 'APPUI_PROVISOIRE'})
                msp.add_lwpolyline([(ep + ePlatine, buton['niveau'] - Dbuton/2.0), (coteFouille/2.0 - 0.5, buton['niveau'] - Dbuton/2.0)], dxfattribs={'layer': 'APPUI_PROVISOIRE'})
                sign = '-' if buton['niveau'] < 0.0 else '+'
                msp.add_text(sign + str(buton['niveau']), dxfattribs={'layer': 'COTE', 'style': 'TEXT_STYLE', 'height': 0.45}).set_pos((ep+0.1, buton['niveau'] + 0.1), align='BOTTOM_LEFT')
            else:
                # Axe
                msp.add_lwpolyline([(0.5, buton['niveau']), (-coteTerre/2.0, buton['niveau'])], dxfattribs={'layer': 'APPUI_PROVISOIRE_AXE'})
                # Platine
                msp.add_lwpolyline([(0, buton['niveau'] - hPlatine/2.0), (-ePlatine, buton['niveau'] - hPlatine/2.0), (-ePlatine, buton['niveau'] + hPlatine/2.0), (0, buton['niveau'] + hPlatine/2.0), (0, buton['niveau'] - hPlatine/2.0)], dxfattribs={'layer': 'APPUI_PROVISOIRE'})
                # Buton
                msp.add_lwpolyline([(-ePlatine, buton['niveau'] + Dbuton/2.0), (-coteTerre/2.0 + 0.5, buton['niveau'] + Dbuton/2.0)], dxfattribs={'layer': 'APPUI_PROVISOIRE'})
                msp.add_lwpolyline([(-ePlatine, buton['niveau'] - Dbuton/2.0), (-coteTerre/2.0 + 0.5, buton['niveau'] - Dbuton/2.0)], dxfattribs={'layer': 'APPUI_PROVISOIRE'})
                sign = '-' if buton['niveau'] < 0.0 else '+'
                msp.add_text(sign + str(buton['niveau']), dxfattribs={'layer': 'COTE', 'style': 'TEXT_STYLE', 'height': 0.45}).set_pos((-0.1, buton['niveau'] + 0.1), align='BOTTOM_RIGHT')

        # Llibre = tirant['Lu'] - tirant['Ls']/2.0
    """
    filename = paramCoupe['folder'] + '/' + paramCoupe['nom'] + '.dxf'
    dwg.saveas(filename)
    print("Le fichier dxf " + filename + " a été créé (dxfCoupeType)")
    