# -*- coding: utf-8 -*-
from Core.Dict.getList import txt2List

def distanceDim(start, end, d):
    if abs(start['x'] - end['x']) > abs(start['y'] - end['y']):
        distance = -start['y']/2.0 - end['y']/2.0 + d
    else:
        distance = -start['x']/2.0 - end['x']/2.0 + d
    return distance

def dxfParoi(data, filename, options):
    print("Start dxf Paroi")
    import ezdxf
    dwg = ezdxf.new('AC1015')  # hatch requires the DXF R2000 (AC1015) format or later
    msp = dwg.modelspace()  # adding entities to the model space

    # ============== LINETYPE =======================
    from Dxf.dxfLinetype import dxfLinetype
    linetypes = dxfLinetype("C:/Users/mnnguyen/Documents/Luclak/Dxf/dwgviewr.lin")

    for typename in ['CENTER', 'DASHED']:
        dwg.linetypes.new(name=typename, dxfattribs={'description': linetypes[typename][1], 'pattern': linetypes[typename][2]})

    # print('available line types:')
    # for linetype in dwg.linetypes:
    #     print('{}: {}'.format(linetype.dxf.name, linetype.dxf.description))

    # Colors: 1: red | 2: yellow | 3: green | 4: Ocean | 5: Blue | 6: Purple | 7: white| 8: dark grey | 9: light grey
    # 32, 40, Buton: 30 Axe buton: 9

    # ============== LAYER =======================
    dwg.layers.new(name='AXES', dxfattribs={'linetype': 'CENTER', 'color': 1})
    dwg.layers.new(name='COFFRAGE', dxfattribs={'linetype': 'DASHED', 'color': 5})
    dwg.layers.new(name='PANNEAU', dxfattribs={'color': 5})
    dwg.layers.new(name='EDGE_ID', dxfattribs={'color': 1})
    dwg.layers.new(name='EDGE_ID0', dxfattribs={'color': 5})
    dwg.layers.new(name='EDGE_COUPE', dxfattribs={'color': 2})
    dwg.layers.new(name='EDGE_LENGTH', dxfattribs={'color': 1})
    dwg.layers.new(name='PANNEAU_HATCH_CONSECUTIF', dxfattribs={'color': 111})
    dwg.layers.new(name='PANNEAU_HATCH_PRIMAIRE', dxfattribs={'color': 30})
    dwg.layers.new(name='PANNEAU_HATCH_FERMETURE', dxfattribs={'color': 6})
    dwg.layers.new(name='PANNEAU_LABEL', dxfattribs={'color': 7})
    dwg.layers.new(name='PANNEAU_COUPE', dxfattribs={'color': 4})
    dwg.layers.new(name='PANNEAU_ID', dxfattribs={'color': 3})
    dwg.layers.new(name='PANNEAU_ID0', dxfattribs={'color': 3})
    dwg.layers.new(name='PANNEAU_SUP', dxfattribs={'color': 7})
    dwg.layers.new(name='PANNEAU_PLATEFORME', dxfattribs={'linetype': 'DASHED', 'color': 9})
    dwg.layers.new(name='EDGE_DIM', dxfattribs={'color': 7})
    dwg.layers.new(name='PANNEAU_DIM', dxfattribs={'color': 7})
    dwg.layers.new(name='PANNEAU_LENGTH', dxfattribs={'color': 7})
    dwg.layers.new(name='AXE_TIRANT', dxfattribs={'linetype': 'CENTER', 'color': 1})
    dwg.layers.new(name='TEXT', dxfattribs={'color': 7})
    dwg.layers.new(name='BUTON', dxfattribs={'color': 7})
    dwg.layers.new(name='TIRANT', dxfattribs={'color': 7})
    dwg.layers.new(name='PIEU', dxfattribs={'color': 5})
    dwg.layers.new(name='PIEU_HATCH_CONSECUTIF', dxfattribs={'color': 111})
    dwg.layers.new(name='PIEU_HATCH_PRIMAIRE', dxfattribs={'color': 30})
    dwg.layers.new(name='PIEU_LF', dxfattribs={'color': 6})
    dwg.layers.new(name='PIEU_LABEL', dxfattribs={'color': 7})
    dwg.layers.new(name='PIEU_DIAMETRE', dxfattribs={'color': 4})
    dwg.layers.new(name='PIEU_NOM', dxfattribs={'color': 7})
    dwg.layers.new(name='PIEU_ID', dxfattribs={'color': 3})
    dwg.layers.new(name='PIEU_DIM', dxfattribs={'color': 7})
    dwg.layers.new(name='PIEU_COUPE', dxfattribs={'color': 4})

    dwg.layers.new(name='CAGE', dxfattribs={'color': 30})
    dwg.layers.new(name='CAGE_LABEL', dxfattribs={'color': 7})
    dwg.layers.new(name='CAGE_ID', dxfattribs={'color': 7})
    dwg.layers.new(name='CAGE_LENGTH', dxfattribs={'color': 7})

    dwg.layers.new(name='COUCHE', dxfattribs={'color': 7})
    dwg.layers.new(name='BUTON_LABEL', dxfattribs={'color': 7})

    # Turn off layers to set coupe
    if 'dxfLayOff' in options:
        # print(options['dxfLayOff'])
        if options['dxfLayOff'] != [""]:
            for lay in options['dxfLayOff']:
                lay_off = dwg.layers.get(lay)
                lay_off.off()

    # iteration
    # for layer in dwg.layers:
    #     if layer.dxf.name != '0':
    #         layer.off() # switch all layers off except layer '0'
    # # check for existing layer definition
    # if 'MyLines' in dwg.layers::
    #     layer = dwg.layers.get('MyLines')
    # layer_count = len(dwg.layers) # total count of layer definitions

    # ============== TEXT STYLES =======================
    dwg.styles.new('EDGE_ID_STYLE', dxfattribs={'font': 'arial.ttf', 'width': 1.0}) # Arial, default width factor of 0.8
    dwg.styles.new('PANNEAU_LABEL_STYLE', dxfattribs={'font': 'arial.ttf', 'width': 0.8}) # Arial, default width factor of 0.8
    dwg.styles.new('PANNEAU_LENGTH_STYLE', dxfattribs={'font': 'arial.ttf', 'width': 0.8}) # Arial, default width factor of 0.8
    dwg.styles.new('PANNEAU_COUPE_STYLE', dxfattribs={'font': 'arial.ttf', 'width': 0.8}) # Arial, default width factor of 0.8
    dwg.styles.new('PANNEAU_ID_STYLE', dxfattribs={'font': 'arial.ttf', 'width': 0.8}) # Arial, default width factor of 0.8
    dwg.styles.new('CAGE_LABEL_STYLE', dxfattribs={'font': 'arial.ttf', 'width': 0.8}) # Arial, default width factor of 0.8
    dwg.styles.new('CAGE_ID_STYLE', dxfattribs={'font': 'arial.ttf', 'width': 0.8}) # Arial, default width factor of 0.8
    dwg.styles.new('BUTON_LABEL_STYLE', dxfattribs={'font': 'arial.ttf', 'width': 0.8}) # Arial, default width factor of 0.8
    dwg.styles.new('PIEU_LABEL_STYLE', dxfattribs={'font': 'arial.ttf', 'width': 0.8}) # Arial, default width factor of 0.8
    dwg.styles.new('PIEU_STYLE', dxfattribs={'font': 'arial.ttf', 'width': 0.8}) # Arial, default width factor of 0.8
    dwg.styles.new('PIEU_ID_STYLE', dxfattribs={'font': 'arial.ttf', 'width': 0.8}) # Arial, default width factor of 0.8

    # ============== PAROI =======================
    msp.add_text(data['paroiName'], dxfattribs={'layer': 'TEXT', 'style': 'PANNEAU_LABEL_STYLE', 'height': 0.55}).set_pos((data['canvas']['x']['max']/2.0 + data['canvas']['x']['min']/2.0, data['canvas']['y']['max'] + 2.0), align='MIDDLE_CENTER')

    # ============== COFFRAGES =======================
    for edge in data['coffrage']:
        msp.add_lwpolyline([(edge['start']['x'], edge['start']['y']), (edge['end']['x'], edge['end']['y'])], dxfattribs={'layer': 'COFFRAGE'})

    # 
    hatchPan = {
        "cons": "PANNEAU_HATCH_CONSECUTIF",
        "prim": "PANNEAU_HATCH_PRIMAIRE",
        "ferm": "PANNEAU_HATCH_FERMETURE",
    }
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

    # for dimstyle0 in dwg.dimstyles:
    #     print('{}'.format(dimstyle0.dxf.name))

    # msp.add_aligned_dim(p1=(0, 0), p2=(0, 10),distance=1, dimstyle='Standard')
    # msp.add_aligned_dim(p1=(0, 0), p2=(20, 10),distance=100, dimstyle='Standard',text="test")

    # ============== EDGES =======================
    xEdgesMax = max([e['start']['x'] for e in data['edges']] + [e['end']['x'] for e in data['edges']])
    for edge in data['edges']:
        msp.add_lwpolyline([(edge['start']['x'], edge['start']['y']), (edge['end']['x'], edge['end']['y'])], dxfattribs={'layer': 'AXES'})

        distance = distanceDim(edge['start'], edge['end'], -3.5)

        msp.add_aligned_dim( p1=(edge['start']['x'], edge['start']['y']), p2=(edge['end']['x'], edge['end']['y']), distance = distance, dimstyle='PANNEAU_DIMSTYLE', dxfattribs={
            'layer': 'EDGE_DIM',
            'dimtype': 1
            })
        # dim = msp.add_aligned_dim((edge['start']['x'], edge['start']['y']), (edge['end']['x'], edge['end']['y']), 1.0, dxfattribs={'dimstyle': 'Standard'})
        # dim = msp.add_aligned_dim((edge['start']['x'], edge['start']['y']), (edge['end']['x'], edge['end']['y']), 1.0)
        # dim.dimstyle = "Standard"
        # dim.defpoint3 = 
        msp.add_text(edge['id0'], dxfattribs={'layer': 'EDGE_ID0', 'style': 'EDGE_ID_STYLE', 'height': 0.45}).set_pos((edge['start']['x']/2.0 + edge['end']['x']/2.0, edge['start']['y']/2.0 + edge['end']['y']/2.0), align='MIDDLE_CENTER')
        msp.add_text(edge['id'], dxfattribs={'layer': 'EDGE_ID', 'style': 'EDGE_ID_STYLE', 'height': 0.45}).set_pos((edge['start']['x']/2.0 + edge['end']['x']/2.0, edge['start']['y']/2.0 + edge['end']['y']/2.0), align='MIDDLE_CENTER')

        msp.add_text(edge['coupe'], dxfattribs={'layer': 'EDGE_COUPE', 'style': 'EDGE_ID_STYLE', 'height': 0.45}).set_pos((edge['start']['x']/2.0 + edge['end']['x']/2.0, edge['start']['y']/2.0 + edge['end']['y']/2.0), align='MIDDLE_CENTER')

        msp.add_text(edge['length'], dxfattribs={'layer': 'EDGE_LENGTH', 'style': 'EDGE_ID_STYLE', 'height': 0.2}).set_pos((edge['start']['x']/2.0 + edge['end']['x']/2.0, edge['start']['y']/2.0 + edge['end']['y']/2.0), align='TOP_CENTER')

        # EDGE_COUPE
    
    # ============== PIEUX =======================
    # print("dxfParoi.py", data['pieux'])
    for pieu in data['pieux']:
        
        msp.add_circle(center=(pieu['x'], pieu['y']), radius=pieu['diametre']/2.0, dxfattribs={'layer': 'PIEU'})

        # ============== TEXT PIEUX =======================
        msp.add_text(pieu['id'], dxfattribs={'layer': 'PIEU_NOM', 'style': 'PIEU_STYLE', 'height': 0.2}).set_pos((pieu['x'], pieu['y']), align='TOP_CENTER')

        msp.add_text(str(pieu['diametre']), dxfattribs={'layer': 'PIEU_DIAMETRE', 'style': 'PIEU_STYLE', 'height': 0.2}).set_pos((pieu['x'], pieu['y']), align='BOTTOM_CENTER')
        msp.add_text(str(pieu['coupe']), dxfattribs={'layer': 'PIEU_COUPE', 'style': 'PIEU_STYLE', 'height': 0.2}).set_pos((pieu['x'], pieu['y']), align='MIDDLE_RIGHT')
        msp.add_text(str(pieu['Lf']), dxfattribs={'layer': 'PIEU_LF', 'style': 'PIEU_STYLE', 'height': 0.2}).set_pos((pieu['x'], pieu['y']), align='MIDDLE_LEFT')

        # msp.add_text(str(pieu['Lf']), dxfattribs={'layer': 'PIEU_LF', 'style': 'PIEU_STYLE', 'height': 0.2}).set_pos((coor['x'], coor['y']), align='MIDDLE_LEFT')

        drawHatch = True

        if 'paroi' in pieu.keys():
            if pieu['paroi'] == 'SEC':
                if pieu['type'] == 'secondaire':
                    drawHatch = False
        
        if drawHatch:
            # ============== HATCH PIEUX =======================
            hatch = msp.add_hatch(dxfattribs={'layer': hatchPan['cons']}) # by default a solid fill hatch with fill color=7 (white/black)
            with hatch.edit_boundary() as boundary: # edit boundary path (context manager)
                # every boundary path is always a 2D element
                edge_path = boundary.add_edge_path()
                edge_path.add_arc(center=(pieu['x'], pieu['y']), radius=pieu['diametre']/2.0, start_angle=0., end_angle=360., is_counter_clockwise=0)
            hatch.set_pattern_fill("ANSI31", 256, 0.0, 0.1, 0, 1, 2, definition=None)

    # ============== PANNEAUX =======================
    # for pan in data['panneaux']:
    #     print({p: pan[p] for p in ['id', 'label', 'length', 'coupe', 'typePan']})
    annuleTirants = []
    # print(data['params'])
    if 'annuleTirants' in data['params'].keys():
        # print(data['params']['annuleTirants'])
        annuleTirants = txt2List(data['params']['annuleTirants'])

    # print(annuleTirants)
    for pan in data['panneaux']:
        # print(pan)
        if pan['type'] == "PMP":
            polyline = []
            for i in range(4):
                polyline.append((pan['poly'][2*i], pan['poly'][2*i+1]))
            polyline.append((pan['poly'][0], pan['poly'][1]))
            msp.add_lwpolyline(polyline, dxfattribs={'layer': 'PANNEAU'})

            distance = distanceDim({'x': pan['poly'][0], 'y': pan['poly'][1]}, {'x': pan['poly'][2], 'y': pan['poly'][3]}, -2.0)

            msp.add_aligned_dim( p1=(pan['poly'][0], pan['poly'][1]), p2=(pan['poly'][2], pan['poly'][3]), distance = distance, dimstyle='PANNEAU_DIMSTYLE', dxfattribs={
                'layer': 'PANNEAU_DIM',
                'dimtype': 1
                })
        
            # ============== HATCH PANNEAUX =======================
            if  pan['typePan'] in hatchPan.keys():
                hatch = msp.add_hatch(dxfattribs={'layer': hatchPan[pan['typePan']]}) # by default a solid fill hatch with fill color=7 (white/black)
                with hatch.edit_boundary() as boundary: # edit boundary path (context manager)
                    # every boundary path is always a 2D element
                    # vertex format for the polyline path is: (x, y[, bulge])
                    # there are no bulge values in this example
                    boundary.add_polyline_path(polyline, is_closed=1)
                # color – AutoCAD Color Index (ACI), ( 0 = BYBLOCK; 256 =BYLAYER)
                # set_pattern_fill(name: str, color: int = 7, angle: float = 0.0, scale: float = 1.0, double: int = 0, style: int = 1, pattern_type: int = 1, definition=None) → None
                hatch.set_pattern_fill("ANSI31", 256, 0.0, 0.1, 0, 1, 2, definition=None)

            # ============== TEXT PANNEAUX =======================
            msp.add_text(pan['coupe'], dxfattribs={'layer': 'PANNEAU_COUPE', 'style': 'PANNEAU_COUPE_STYLE', 'height': 0.2}).set_pos((pan['x'], pan['y']), align='MIDDLE_CENTER')
            msp.add_text(str(pan['label']), dxfattribs={'layer': 'PANNEAU_LABEL', 'style': 'PANNEAU_LABEL_STYLE', 'height': 0.35}).set_pos((pan['x'], pan['y']), align='MIDDLE_CENTER')
            msp.add_text(pan['length'], dxfattribs={'layer': 'PANNEAU_LENGTH', 'style': 'PANNEAU_LENGTH_STYLE', 'height': 0.35}).set_pos((pan['x'], pan['y']), align='MIDDLE_LEFT')
            msp.add_text(pan['id'], dxfattribs={'layer': 'PANNEAU_ID', 'style': 'PANNEAU_ID_STYLE', 'height': 0.25}).set_pos((pan['x'], pan['y']), align='MIDDLE_CENTER')
            msp.add_text(pan['id0'], dxfattribs={'layer': 'PANNEAU_ID0', 'style': 'PANNEAU_ID_STYLE', 'height': 0.25}).set_pos((pan['x'], pan['y']), align='MIDDLE_CENTER')
            msp.add_text(str(min(pan['param']['param']['ASpm'], pan['param']['param']['plateforme'])), dxfattribs={'layer': 'PANNEAU_SUP', 'style': 'PANNEAU_ID_STYLE', 'height': 0.25}).set_pos((pan['x'], pan['y']), align='MIDDLE_CENTER')
            
            # ============== AXE TIRANT =======================
            # if len(pan['polyTirants']) > 0:
                # print(len(pan['tirants']), int(len(pan['tirants'])/4))
                # for i in range(int(len(pan['tirants'])/4)):
                #     # print(i, [(pan['tirants'][4*i], pan['tirants'][4*i+1]), (pan['tirants'][4*i+2], pan['tirants'][4*i+3])])
                #     msp.add_lwpolyline([(pan['tirants'][4*i], pan['tirants'][4*i+1]), (pan['tirants'][4*i+2], pan['tirants'][4*i+3])], dxfattribs={'layer': 'AXE_TIRANT'})
            # print(pan['id0'])
            if pan['id0'] not in annuleTirants:
                for lit in pan['polyTirants']:
                    for tir in lit:
                        msp.add_lwpolyline(tir['Llibre'], dxfattribs={'layer': 'AXE_TIRANT'})
                        msp.add_lwpolyline(tir['Lscellement'], dxfattribs={'layer': 'AXE_TIRANT'})
        
        if pan['type'] == "PMT":
            # print(pan)
            msp.add_lwpolyline(pan['panneau1'], dxfattribs={'layer': 'PANNEAU'})
            msp.add_lwpolyline(pan['panneau2'], dxfattribs={'layer': 'PANNEAU'})

            # distance = distanceDim({'x': pan['panneau1'][0], 'y': pan['panneau1'][1]}, {'x': pan['poly'][2], 'y': pan['poly'][3]}, -2.0)

            # msp.add_aligned_dim( p1=(pan['poly'][0], pan['poly'][1]), p2=(pan['poly'][2], pan['poly'][3]), distance = distance, dimstyle='PANNEAU_DIMSTYLE', dxfattribs={
            #     'layer': 'PANNEAU_DIM',
            #     'dimtype': 1
            #     })
        
            # ============== HATCH PANNEAUX =======================
            if  pan['typePan'] in hatchPan.keys():
                hatch = msp.add_hatch(dxfattribs={'layer': hatchPan[pan['typePan']]}) # by default a solid fill hatch with fill color=7 (white/black)
                with hatch.edit_boundary() as boundary: # edit boundary path (context manager)
                    # every boundary path is always a 2D element
                    # vertex format for the polyline path is: (x, y[, bulge])
                    # there are no bulge values in this example
                    boundary.add_polyline_path(pan['panneau1'], is_closed=1)
                # color – AutoCAD Color Index (ACI), ( 0 = BYBLOCK; 256 =BYLAYER)
                # set_pattern_fill(name: str, color: int = 7, angle: float = 0.0, scale: float = 1.0, double: int = 0, style: int = 1, pattern_type: int = 1, definition=None) → None
                hatch.set_pattern_fill("ANSI31", 256, 0.0, 0.1, 0, 1, 2, definition=None)

                hatch = msp.add_hatch(dxfattribs={'layer': hatchPan[pan['typePan']]}) # by default a solid fill hatch with fill color=7 (white/black)
                with hatch.edit_boundary() as boundary: # edit boundary path (context manager)
                    # every boundary path is always a 2D element
                    # vertex format for the polyline path is: (x, y[, bulge])
                    # there are no bulge values in this example
                    boundary.add_polyline_path(pan['panneau2'], is_closed=1)
                # color – AutoCAD Color Index (ACI), ( 0 = BYBLOCK; 256 =BYLAYER)
                # set_pattern_fill(name: str, color: int = 7, angle: float = 0.0, scale: float = 1.0, double: int = 0, style: int = 1, pattern_type: int = 1, definition=None) → None
                hatch.set_pattern_fill("ANSI31", 256, 0.0, 0.1, 0, 1, 2, definition=None)


            # ============== TEXT PANNEAUX =======================
            msp.add_text(pan['coupe'], dxfattribs={'layer': 'PANNEAU_COUPE', 'style': 'PANNEAU_COUPE_STYLE', 'height': 0.2}).set_pos((pan['x'], pan['y']), align='MIDDLE_CENTER')
            msp.add_text(pan['label'], dxfattribs={'layer': 'PANNEAU_LABEL', 'style': 'PANNEAU_LABEL_STYLE', 'height': 0.35}).set_pos((pan['x'], pan['y']), align='MIDDLE_CENTER')
            msp.add_text(pan['length'], dxfattribs={'layer': 'PANNEAU_LENGTH', 'style': 'PANNEAU_LENGTH_STYLE', 'height': 0.35}).set_pos((pan['x'], pan['y']), align='MIDDLE_LEFT')
            msp.add_text(pan['id0'], dxfattribs={'layer': 'PANNEAU_ID', 'style': 'PANNEAU_ID_STYLE', 'height': 0.25}).set_pos((pan['x'], pan['y']), align='MIDDLE_CENTER')
            
            # # ============== AXE TIRANT =======================
            # # if len(pan['polyTirants']) > 0:
            #     # print(len(pan['tirants']), int(len(pan['tirants'])/4))
            #     # for i in range(int(len(pan['tirants'])/4)):
            #     #     # print(i, [(pan['tirants'][4*i], pan['tirants'][4*i+1]), (pan['tirants'][4*i+2], pan['tirants'][4*i+3])])
            #     #     msp.add_lwpolyline([(pan['tirants'][4*i], pan['tirants'][4*i+1]), (pan['tirants'][4*i+2], pan['tirants'][4*i+3])], dxfattribs={'layer': 'AXE_TIRANT'})
            # for lit in pan['polyTirants']:
            #     for tir in lit:
            #         msp.add_lwpolyline(tir['Llibre'], dxfattribs={'layer': 'AXE_TIRANT'})
            #         msp.add_lwpolyline(tir['Lscellement'], dxfattribs={'layer': 'AXE_TIRANT'})


    # ============== CAGES =======================
    for pan in data['cages']:
        # polyline = []
        # for i in range(4):
        #     polyline.append((pan['poly'][2*i], pan['poly'][2*i+1]))
        # polyline.append((pan['poly'][0], pan['poly'][1]))
        msp.add_lwpolyline(pan['poly'], dxfattribs={'layer': 'CAGE'})
    
        # ============== TEXT CAGE =======================
        msp.add_text(pan['label'], dxfattribs={'layer': 'CAGE_LABEL', 'style': 'CAGE_LABEL_STYLE', 'height': 0.25}).set_pos((pan['x'], pan['y']), align='MIDDLE_CENTER')
        msp.add_text(pan['id'], dxfattribs={'layer': 'CAGE_ID', 'style': 'CAGE_ID_STYLE', 'height': 0.25}).set_pos((pan['x'], pan['y']), align='MIDDLE_CENTER')

    # ============== BUTONS =======================
    """
    for key, butList in data['butons'].items():
        layer1 = 'BUTON_AXE_LIT_' + str(key)
        layer2 = 'BUTON_LABEL_LIT_' + str(key)
        dwg.layers.new(name=layer1, dxfattribs={'linetype': 'CENTER', 'color': 9})
        dwg.layers.new(name=layer2, dxfattribs={'color': 7})

        for but in butList:
            # ============== AXE =======================
            msp.add_lwpolyline([(but['start']['x'], but['start']['y']), (but['end']['x'], but['end']['y'])], dxfattribs={'layer': layer1})

            for i in range(int(len(platine)/8)):
                msp.add_lwpolyline([(platine[8*i], platine[8*i+1]), (platine[8*i+2], platine[8*i+3]), (platine[8*i+4], platine[8*i+5]), (platine[8*i+6], platine[8*i+7])], dxfattribs={'layer': layer2})

            # ============== BUTON =======================
            for i in range(int(len(poly)/4)):
                msp.add_lwpolyline([(poly[4*i], poly[4*i+1]), (poly[4*i+2], poly[4*i+3])], dxfattribs={'layer': layer2})

            # ============== TEXT BUTON =======================
            msp.add_text(but['label'] + '|' + but['section'] + '|' + str(round(but['length'],2)), dxfattribs={'layer': layer2, 'style': 'BUTON_LABEL_STYLE', 'height': 0.45}).set_pos((but['start']['x']/2.0 + but['end']['x']/2.0, but['start']['y']/2.0 + but['end']['y']/2.0), align='MIDDLE_CENTER')

            for bout in ['start', 'end']:
                # sign = '-' if but[bout]['niveau'] < 0.0 else '+'
                # msp.add_text(sign + str(but[bout]['niveau']) + '|' + str(but[bout]['pre']), dxfattribs={'layer': layer2, 'style': 'BUTON_LABEL_STYLE', 'height': 0.35}).set_pos((but[bout]['x'], but[bout]['y']), align='MIDDLE_CENTER')
                msp.add_text('{:+.2f}'.format(but[bout]['niveau']) + '|' + str(but[bout]['pre']), dxfattribs={'layer': layer2, 'style': 'BUTON_LABEL_STYLE', 'height': 0.35}).set_pos((but[bout]['x'], but[bout]['y']), align='MIDDLE_CENTER')
    """
    layer1 =dict()
    layer2 =dict()
    for lit in list(set([but['lit'] for but in data['butons']])):
        layer1[lit] = 'BUTON_AXE_LIT_' + str(lit)
        layer2[lit] = 'BUTON_LABEL_LIT_' + str(lit)
        dwg.layers.new(name=layer1[lit], dxfattribs={'linetype': 'CENTER', 'color': 9})
        dwg.layers.new(name=layer2[lit], dxfattribs={'color': 7})

    from Geometre.core import dot2Ddict, angle2Ddict
    import math
    # print(layer1)
    def distance(v):
        return pow(pow(v['end']['x'] - v['start']['x'], 2) + pow(v['end']['y'] - v['start']['y'], 2), 0.5)

    def crossProduct(p1, p2, p3):
        # Line over p1 and p2
        return (p2['x'] - p1['x'])*(p3[1] - p1['y']) - (p2['y'] - p1['y'])*(p3[0] - p1['x'])

    for but in data['butons']:
        # print(but)
        # ============== AXE =======================
        msp.add_lwpolyline([(but['start']['x'], but['start']['y']), (but['end']['x'], but['end']['y'])], dxfattribs={'layer': layer1[but['lit']]})

        # ============== TEXT BUTON =======================
        msp.add_text(but['label'] + '|' + but['section'] + '|' + str(round(but['length'],2)), dxfattribs={'layer': layer2[but['lit']], 'style': 'BUTON_LABEL_STYLE', 'height': 0.45}).set_pos((but['start']['x']/2.0 + but['end']['x']/2.0, but['start']['y']/2.0 + but['end']['y']/2.0), align='MIDDLE_CENTER')

        poly = []
        platine = []
        
        vBut1 = {'x': (but['end']['x'] - but['start']['x'])/distance(but), 'y': (but['end']['y'] - but['start']['y'])/distance(but)}

        t1 = (but['tpg'] + 70.0)/1000.0
        t2 = (but['tpd'] + 70.0)/1000.0

        start = {
            'x': but['start']['x'] + vBut1['x']*t1/math.sin(math.radians(but['angle1'])),
            'y': but['start']['y'] + vBut1['y']*t1/math.sin(math.radians(but['angle1'])),
            }
        
        end = {
            'x': but['end']['x'] - vBut1['x']*t2/math.sin(math.radians(but['angle2'])),
            'y': but['end']['y'] - vBut1['y']*t2/math.sin(math.radians(but['angle2'])),
            }
        
        # print(start, end)
        msp.add_lwpolyline([(start['x'], start['y']), (end['x'], end['y'])], dxfattribs={'layer': "0"})

        vPan1P = {'x': but['vPan1']['y'], 'y': -but['vPan1']['x']}
        if (vPan1P['x']*vBut1['x'] + vPan1P['y']*vBut1['y']) < 0:
            vPan1P = {'x': -but['vPan1']['y'], 'y': but['vPan1']['x']}
        
        vPan2P = {'x': but['vPan2']['y'], 'y': -but['vPan2']['x']}
        if (-vPan2P['x']*vBut1['x'] - vPan2P['y']*vBut1['y']) < 0:
            vPan2P = {'x': -but['vPan2']['y'], 'y': but['vPan2']['x']}

        platine1 = [
            (start['x'] - but['vPan1']['x']*but['Lpg']/2000.0 - vPan1P['x']*t1, start['y'] - but['vPan1']['y']*but['Lpg']/2000.0 - vPan1P['y']*t1),
            (start['x'] - but['vPan1']['x']*but['Lpg']/2000.0, start['y'] - but['vPan1']['y']*but['Lpg']/2000.0),
            (start['x'] + but['vPan1']['x']*but['Lpg']/2000.0, start['y'] + but['vPan1']['y']*but['Lpg']/2000.0),
            (start['x'] + but['vPan1']['x']*but['Lpg']/2000.0 - vPan1P['x']*t1, start['y'] + but['vPan1']['y']*but['Lpg']/2000.0 - vPan1P['y']*t1),
        ]

        mortier1 = [
            (start['x'] - but['vPan1']['x']*but['Lpg']/2000.0 - vPan1P['x']*but['tpg']/1000.0, start['y'] - but['vPan1']['y']*but['Lpg']/2000.0 - vPan1P['y']*but['tpg']/1000.0),
            (start['x'] + but['vPan1']['x']*but['Lpg']/2000.0 - vPan1P['x']*but['tpg']/1000.0, start['y'] + but['vPan1']['y']*but['Lpg']/2000.0 - vPan1P['y']*but['tpg']/1000.0)
        ]
        
        platine2 = [
            (end['x'] - but['vPan2']['x']*but['Lpd']/2000.0 - vPan2P['x']*t2, end['y'] - but['vPan2']['y']*but['Lpd']/2000.0 - vPan2P['y']*t2),
            (end['x'] - but['vPan2']['x']*but['Lpd']/2000.0, end['y'] - but['vPan2']['y']*but['Lpd']/2000.0),
            (end['x'] + but['vPan2']['x']*but['Lpd']/2000.0, end['y'] + but['vPan2']['y']*but['Lpd']/2000.0),
            (end['x'] + but['vPan2']['x']*but['Lpd']/2000.0 - vPan2P['x']*t2, end['y'] + but['vPan2']['y']*but['Lpd']/2000.0 - vPan2P['y']*t2),
        ]

        mortier2 = [
            (end['x'] - but['vPan2']['x']*but['Lpd']/2000.0 - vPan2P['x']*but['tpd']/1000.0, end['y'] - but['vPan2']['y']*but['Lpd']/2000.0 - vPan2P['y']*but['tpd']/1000.0),
            (end['x'] + but['vPan2']['x']*but['Lpd']/2000.0 - vPan2P['x']*but['tpd']/1000.0, end['y'] + but['vPan2']['y']*but['Lpd']/2000.0 - vPan2P['y']*but['tpd']/1000.0)
        ]

        startP1 = (
            start['x'] - but['vPan1']['x']*but['d']/2000.0/math.sin(math.radians(but['angle1'])),
            start['y'] - but['vPan1']['y']*but['d']/2000.0/math.sin(math.radians(but['angle1']))
        )
        
        startP2 = (
            start['x'] + but['vPan1']['x']*but['d']/2000.0/math.sin(math.radians(but['angle1'])),
            start['y'] + but['vPan1']['y']*but['d']/2000.0/math.sin(math.radians(but['angle1']))
        )
        
        endP1 = (
            end['x'] - but['vPan2']['x']*but['d']/2000.0/math.sin(math.radians(but['angle2'])),
            end['y'] - but['vPan2']['y']*but['d']/2000.0/math.sin(math.radians(but['angle2']))
        )
        
        endP2 = (
            end['x'] + but['vPan2']['x']*but['d']/2000.0/math.sin(math.radians(but['angle2'])),
            end['y'] + but['vPan2']['y']*but['d']/2000.0/math.sin(math.radians(but['angle2']))
        )

        msp.add_lwpolyline(platine1, dxfattribs={'layer': layer2[but['lit']]})
        msp.add_lwpolyline(platine2, dxfattribs={'layer': layer2[but['lit']]})

        msp.add_lwpolyline(mortier1, dxfattribs={'layer': layer2[but['lit']]})
        msp.add_lwpolyline(mortier2, dxfattribs={'layer': layer2[but['lit']]})

        # Check if startP1 and endP1 are at the same side of the line cross (but['start'], but['end'])
        if crossProduct(but['start'], but['end'], startP1)*crossProduct(but['start'], but['end'], endP1) > 0:
            msp.add_lwpolyline([startP1, endP1], dxfattribs={'layer': layer2[but['lit']]})
            msp.add_lwpolyline([startP2, endP2], dxfattribs={'layer': layer2[but['lit']]})
        else:
            msp.add_lwpolyline([startP1, endP2], dxfattribs={'layer': layer2[but['lit']]})
            msp.add_lwpolyline([startP2, endP1], dxfattribs={'layer': layer2[but['lit']]})
            

        # ============== BUTON =======================
        # for i in range(int(len(poly)/4)):
        #     msp.add_lwpolyline([(poly[4*i], poly[4*i+1]), (poly[4*i+2], poly[4*i+3])], dxfattribs={'layer': layer2[but['lit']]})

        # ============== TEXT BUTON =======================
        msp.add_text(but['label'] + '|' + but['section'] + '|' + str(round(but['length'],2)), dxfattribs={'layer': layer2[but['lit']], 'style': 'BUTON_LABEL_STYLE', 'height': 0.45}).set_pos((but['start']['x']/2.0 + but['end']['x']/2.0, but['start']['y']/2.0 + but['end']['y']/2.0), align='MIDDLE_CENTER')

        msp.add_text('{:+.2f}'.format(but['niveau1']) + '|pre=' + str(but['precontrainte1']), dxfattribs={'layer': layer2[but['lit']], 'style': 'BUTON_LABEL_STYLE', 'height': 0.10}).set_pos((but['start']['x'], but['start']['y']), align='MIDDLE_CENTER')
        msp.add_text('{:+.2f}'.format(but['niveau2']) + '|pre=' + str(but['precontrainte2']), dxfattribs={'layer': layer2[but['lit']], 'style': 'BUTON_LABEL_STYLE', 'height': 0.10}).set_pos((but['end']['x'], but['end']['y']), align='MIDDLE_CENTER')
        
    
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

    # ============== LAYER =======================
    # dwg.layers.new(name='PANNEAU', dxfattribs={'color': 7})
    # dwg.layers.new(name='COUCHE', dxfattribs={'color': 7})
    dwg.layers.new(name='COUCHE_PROP', dxfattribs={'color': 7})
    dwg.layers.new(name='NAPPE', dxfattribs={'color': 5})
    # dwg.layers.new(name='TEXT', dxfattribs={'color': 7})
    dwg.layers.new(name='EXCAVATION', dxfattribs={'color': 7})
    dwg.layers.new(name='CHARGES', dxfattribs={'color': 7})
    dwg.layers.new(name='APPUI_PROVISOIRE_AXE', dxfattribs={'linetype': 'CENTER','color': 9})
    dwg.layers.new(name='APPUI_PROVISOIRE', dxfattribs={'color': 7})
    dwg.layers.new(name='APPUI_DEFINITIF', dxfattribs={'linetype': 'DASHED', 'color': 1})
    dwg.layers.new(name='COTE', dxfattribs={'color': 7})

    # ============== TEXT STYLES =======================
    dwg.styles.new('COUCHE_STYLE', dxfattribs={'font': 'arial.ttf', 'width': 1.0}) # Arial, default width factor of 0.8
    dwg.styles.new('COUCHE_PROP_STYLE', dxfattribs={'font': 'arial.ttf', 'width': 0.8}) # Arial, default width factor of 0.8
    dwg.styles.new('TEXT_STYLE', dxfattribs={'font': 'arial.ttf', 'width': 0.8}) # Arial, default width factor of 0.8

    for coucheNom in hatchSolColor.keys():
        dwg.layers.new(name=coucheNom, dxfattribs={'color': hatchSolColor[coucheNom]})

    # ============== ELEVATION =======================
    if data['elevation']:
        startX = xEdgesMax + 50.0
        startY = 0.0
        import math
        labels = [int(pan['label']) for pan in data['panneaux']]
        # print(labels)
        labels0 = []
        for lab in sorted(labels):
            if lab not in labels0:
                labels0.append(lab)

        for lab in labels0:
            for pan in [p for p in data['panneaux'] if p['label'] == lab]:
                
                niveauSupParoi = pan['param']['param']['ASpm']
                

                for i, couche in enumerate(pan['param']['couches']):
                    coucheNom = "remblai"
                    for key, value in hatchSolColor.items():
                        if str(key) in couche['nom']:
                            coucheNom = str(key)
                    
                    if couche['sup'] > pan['param']['param']['AIpm']:
                        for key in hatchSol.keys():
                            if key in couche['nom'].lower():
                                # ======================== Côté Terre =========================
                                # print(couche['nom'], hatchSol[key])
                                pattern = hatchSol[key]
                                sup = min(couche['sup'], niveauSupParoi)
                                inf = max(couche['inf'], pan['param']['param']['AIpm'])
                                msp.add_lwpolyline([(startX, sup), (startX + pan['length'], sup)], dxfattribs={'layer': 'COUCHE'})

                                hatch = msp.add_hatch(dxfattribs={'layer': coucheNom}) # by default a solid fill hatch with fill color=7 (white/black)
                                # hatch = msp.add_hatch(dxfattribs={'layer': "couche" + str(i)}) # by default a solid fill hatch with fill color=7 (white/black)
                                with hatch.edit_boundary() as boundary: # edit boundary path (context manager)
                                    boundary.add_polyline_path([(startX, inf), (startX, sup), (startX + pan['length'], sup), (startX + pan['length'], inf), (0, inf)], is_closed=1)
                                # color – AutoCAD Color Index (ACI), ( 0 = BYBLOCK; 256 =BYLAYER)
                                # set_pattern_fill(name: str, color: int = 7, angle: float = 0.0, scale: float = 1.0, double: int = 0, style: int = 1, pattern_type: int = 1, definition=None) → None
                                hatch.set_pattern_fill(pattern, 256, 0.0, scale[pattern], 0, 1, 2, definition=None)
                                # msp.add_text(couche['nom'].upper(), dxfattribs={'layer': 'COUCHE', 'style': 'COUCHE_STYLE', 'height': 0.45}).set_pos((-coteTerre/2.0, sup/2.0 + inf/2.0), align='MIDDLE_CENTER')

                                txt = couche['nom'].upper()
                                # txt = couche['nom'].upper() + "\n"
                                # txt += r"{\H1.0833x;γ} = " + str(couche['PVh']*10.0) + r"kN/m3, {\H1.0833x;γ}' = " + str(couche['PVd']*10.0) + "kN/m3, pl = " + str(couche['ple']/100.0) + "MPa\n"
                                # txt += "Em = " + str(couche['Em']/100.0) + "MPa, phi = " + str(couche['phi']) + "°, C = " + str(couche['C']*10.0) + "kPa"

                                # https://ezdxf.readthedocs.io/en/stable/dxfentities/mtext.html
                                msp.add_mtext(txt, 
                                    dxfattribs={
                                        'layer': 'COUCHE',
                                        'style': 'COUCHE_STYLE',
                                        'attachment_point': 1,
                                        'char_height': 0.30
                                    }).set_location((startX + 0.5, sup - 0.5))
                                
                                # msp.add_text, dxfattribs={'layer': 'COUCHE', 'style': 'COUCHE_STYLE', 'height': 0.45}).set_pos((-coteTerre/2.0, sup/2.0 + inf/2.0 - 0.45), align='MIDDLE_CENTER')

                                sign = '-' if sup < 0.0 else '+'
                                msp.add_text(sign + str(sup), dxfattribs={'layer': 'COTE', 'style': 'TEXT_STYLE', 'height': 0.35}).set_pos((startX-0.1, sup+0.1), align='BOTTOM_LEFT')

                
                # ============== Nappe =======================
                nappes = {n: pan['param']['param'][n] for n in ['EE', 'EH', 'EC', 'EB']}
                
                di = 0
                for nappe, niveau in nappes.items():
                    di0 = 0.0
                    # di0 = 3.0
                    # if di%2 == 0:
                    #     di0 = -3.0

                    x = startX + pan['length']/2.0 + di0
                    # stepX = 0.1
                    # stepY = 0.2
                    L = 4.0
                    msp.add_lwpolyline([(x - L/2.0, niveau), (x + L/2.0, niveau)], dxfattribs={'layer': 'NAPPE'})
                    # for i in range(5):
                    #     msp.add_lwpolyline([(x - L/2.0 + 2*i*stepX, niveau - i*stepY), (x + L/2.0 - 2*i*stepX, niveau - i*stepY)], dxfattribs={'layer': 'NAPPE'})
                    
                    sign = '' if niveau < 0.0 else '+'
                    msp.add_text(nappe + " " + sign + str(niveau), dxfattribs={'layer': 'NAPPE', 'style': 'TEXT_STYLE', 'height': 0.35}).set_pos((x, niveau + 0.1), align='BOTTOM_CENTER')

                #     di += 1
                
                # ============== Excavation =======================
                excavation = pan['param']['excavation']
                # Côté fouille
                minTerre = min([exca['niveau'] for exca in excavation if exca['cote'] == "Gauche"] + [pan['param']['couches'][0]['sup']])
                minFouille = min([exca['niveau'] for exca in excavation if exca['cote'] == "Droite"])

                for i, exca in enumerate(excavation):
                    sup = exca['niveau']
                    inf = exca['niveau']-0.5

                    if exca['cote'] == "Droite":
                        line = [(startX, sup), (startX + pan['length'], sup)]
                        hatchPoly = [(startX, inf), (startX, sup), (startX + pan['length'], sup), (startX + pan['length'], inf), (startX, inf)]
                        textPos = (startX + pan['length']/2.0, exca['niveau'] + 0.1)
                        textAlign = 'BOTTOM_CENTER'
                    
                        msp.add_lwpolyline(line, dxfattribs={'layer': 'EXCAVATION'})
                        hatch = msp.add_hatch(dxfattribs={'layer': 'EXCAVATION'})
                        with hatch.edit_boundary() as boundary: # edit boundary path (context manager)
                            boundary.add_polyline_path(hatchPoly, is_closed=1)
                        hatch.set_pattern_fill('ANSI31', 256, 0.0, scale['ANSI31'], 0, 1, 2, definition=None)

                        sign = '' if exca['niveau'] < 0.0 else '+'
                        msp.add_text(sign + str(exca['niveau']), dxfattribs={'layer': 'COTE', 'style': 'TEXT_STYLE', 'height': 0.35}).set_pos(textPos, align=textAlign)
                
                msp.add_lwpolyline([
                    (startX, pan['param']['param']['plateforme']),
                    (startX + pan['length'], pan['param']['param']['plateforme'])
                ], dxfattribs={'layer': 'PANNEAU_PLATEFORME'})

                # print(pan['label'], niveauSupParoi)
                msp.add_lwpolyline([
                    (startX, pan['param']['param']['AIpm']),
                    (startX + pan['length'], pan['param']['param']['AIpm']),
                    (startX + pan['length'], niveauSupParoi),
                    (startX, niveauSupParoi),
                    (startX, pan['param']['param']['AIpm'])
                ], dxfattribs={'layer': 'PANNEAU'})
                
                msp.add_text(pan['coupe'] + "(" + str(pan['param']['param']['Eppm']) + ")", dxfattribs={'layer': 'PANNEAU_COUPE', 'style': 'PANNEAU_COUPE_STYLE', 'height': 0.2}).set_pos((startX + pan['length']/2.0, niveauSupParoi*0.5 + pan['param']['param']['AIpm']*0.5), align='MIDDLE_CENTER')

                msp.add_text(str(pan['label']), dxfattribs={'layer': 'PANNEAU_LABEL', 'style': 'PANNEAU_LABEL_STYLE', 'height': 0.2}).set_pos((startX + pan['length']/2.0, niveauSupParoi*0.5 + pan['param']['param']['AIpm']*0.5), align='MIDDLE_LEFT')

                msp.add_text(pan['id'], dxfattribs={'layer': 'PANNEAU_ID', 'style': 'PANNEAU_ID_STYLE', 'height': 0.25}).set_pos((startX + pan['length']/2.0, niveauSupParoi*0.5 + pan['param']['param']['AIpm']*0.5), align='MIDDLE_CENTER')
                msp.add_text(pan['id0'], dxfattribs={'layer': 'PANNEAU_ID0', 'style': 'PANNEAU_ID_STYLE', 'height': 0.25}).set_pos((startX + pan['length']/2.0, niveauSupParoi*0.5 + pan['param']['param']['AIpm']*0.5), align='MIDDLE_CENTER')
                
                for i, but in enumerate([appui for appui in pan['appuis'] if appui['type']=='buton']):
                    butX = startX + pan['length']/2.0
                    butY = but['niveau']
                    rButon = 0.3
                    hPlatine = 1.0
                    LPlatine = 1.0
                    msp.add_lwpolyline([
                        (butX - LPlatine/2.0, butY - hPlatine/2.0),
                        (butX + LPlatine/2.0, butY - hPlatine/2.0),
                        (butX + LPlatine/2.0, butY + hPlatine/2.0),
                        (butX - LPlatine/2.0, butY + hPlatine/2.0),
                        (butX - LPlatine/2.0, butY - hPlatine/2.0),
                    ], dxfattribs={'layer': 'BUTON'})
                    
                    msp.add_circle(center=(butX, butY), radius=rButon, dxfattribs={'layer': 'BUTON'})

                    msp.add_text(str(but['niveau']), dxfattribs={'layer': 'COTE', 'style': 'TEXT_STYLE', 'height': 0.35}).set_pos((butX, butY), align='BOTTOM_LEFT')
                
                for i, lit in enumerate([appui for appui in pan['appuis'] if appui['type']=='tirant']):
                    nTirants = math.ceil(pan['length']/lit['espacement'])
                    for n in range(nTirants):
                        tirX = startX + pan['length']*(2*n+1)/nTirants/2.0
                        tirY = lit['niveau']
                        rTirant = 0.15
                        hPlatine = 0.6
                        LPlatine = 0.6
                        msp.add_lwpolyline([
                            (tirX - LPlatine/2.0, tirY - hPlatine/2.0),
                            (tirX + LPlatine/2.0, tirY - hPlatine/2.0),
                            (tirX + LPlatine/2.0, tirY + hPlatine/2.0),
                            (tirX - LPlatine/2.0, tirY + hPlatine/2.0),
                            (tirX - LPlatine/2.0, tirY - hPlatine/2.0),
                        ], dxfattribs={'layer': 'BUTON'})
                        
                        msp.add_circle(center=(tirX, tirY), radius=rTirant, dxfattribs={'layer': 'TIRANT'})
                        msp.add_circle(center=(tirX, tirY), radius=rTirant-0.1, dxfattribs={'layer': 'TIRANT'})

                        msp.add_text(str(lit['niveau']), dxfattribs={'layer': 'COTE', 'style': 'TEXT_STYLE', 'height': 0.35}).set_pos((tirX, tirY), align='BOTTOM_LEFT')

                
                startX += pan['length']
        

    dwg.saveas(filename)
    print("Le fichier dxf " + filename + " a été créé")
