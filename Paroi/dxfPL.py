# -*- coding: utf-8 -*-
def distanceDim(start, end, d):
    if abs(start['x'] - end['x']) > abs(start['y'] - end['y']):
        distance = -start['y']/2.0 - end['y']/2.0 + d
    else:
        distance = -start['x']/2.0 - end['x']/2.0 + d
    return distance

def dxfPL(data, filename, options):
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
    dwg.layers.new(name='PANNEAU_HATCH_CONSECUTIF', dxfattribs={'color': 111})
    dwg.layers.new(name='PANNEAU_HATCH_PRIMAIRE', dxfattribs={'color': 30})
    dwg.layers.new(name='PANNEAU_HATCH_FERMETURE', dxfattribs={'color': 6})
    dwg.layers.new(name='PANNEAU_LABEL', dxfattribs={'color': 7})
    dwg.layers.new(name='PANNEAU_COUPE', dxfattribs={'color': 4})
    dwg.layers.new(name='PANNEAU_ID', dxfattribs={'color': 3})
    dwg.layers.new(name='EDGE_DIM', dxfattribs={'color': 7})
    dwg.layers.new(name='PANNEAU_DIM', dxfattribs={'color': 7})
    dwg.layers.new(name='AXE_TIRANT', dxfattribs={'linetype': 'CENTER', 'color': 1})
    dwg.layers.new(name='TEXT', dxfattribs={'color': 7})

    dwg.layers.new(name='CAGE', dxfattribs={'color': 30})
    dwg.layers.new(name='CAGE_LABEL', dxfattribs={'color': 7})
    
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
    dwg.styles.new('PANNEAU_COUPE_STYLE', dxfattribs={'font': 'arial.ttf', 'width': 0.8}) # Arial, default width factor of 0.8
    dwg.styles.new('PANNEAU_ID_STYLE', dxfattribs={'font': 'arial.ttf', 'width': 0.8}) # Arial, default width factor of 0.8
    dwg.styles.new('CAGE_LABEL_STYLE', dxfattribs={'font': 'arial.ttf', 'width': 0.8}) # Arial, default width factor of 0.8
    dwg.styles.new('BUTON_LABEL_STYLE', dxfattribs={'font': 'arial.ttf', 'width': 0.8}) # Arial, default width factor of 0.8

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
        msp.add_text(edge['id'], dxfattribs={'layer': 'EDGE_ID', 'style': 'EDGE_ID_STYLE', 'height': 0.45}).set_pos((edge['start']['x']/2.0 + edge['end']['x']/2.0, edge['start']['y']/2.0 + edge['end']['y']/2.0), align='MIDDLE_CENTER')

    # # ============== PANNEAUX =======================
    # for pan in data['panneaux']:
    #     polyline = []
    #     for i in range(4):
    #         polyline.append((pan['poly'][2*i], pan['poly'][2*i+1]))
    #     polyline.append((pan['poly'][0], pan['poly'][1]))
    #     msp.add_lwpolyline(polyline, dxfattribs={'layer': 'PANNEAU'})

    #     distance = distanceDim({'x': pan['poly'][0], 'y': pan['poly'][1]}, {'x': pan['poly'][2], 'y': pan['poly'][3]}, -2.0)

    #     msp.add_aligned_dim( p1=(pan['poly'][0], pan['poly'][1]), p2=(pan['poly'][2], pan['poly'][3]), distance = distance, dimstyle='PANNEAU_DIMSTYLE', dxfattribs={
    #         'layer': 'PANNEAU_DIM',
    #         'dimtype': 1
    #         })
    
    #     # ============== HATCH PANNEAUX =======================
    #     if  pan['typePan'] in hatchPan.keys():
    #         hatch = msp.add_hatch(dxfattribs={'layer': hatchPan[pan['typePan']]}) # by default a solid fill hatch with fill color=7 (white/black)
    #         with hatch.edit_boundary() as boundary: # edit boundary path (context manager)
    #             # every boundary path is always a 2D element
    #             # vertex format for the polyline path is: (x, y[, bulge])
    #             # there are no bulge values in this example
    #             boundary.add_polyline_path(polyline, is_closed=1)
    #         # color – AutoCAD Color Index (ACI), ( 0 = BYBLOCK; 256 =BYLAYER)
    #         # set_pattern_fill(name: str, color: int = 7, angle: float = 0.0, scale: float = 1.0, double: int = 0, style: int = 1, pattern_type: int = 1, definition=None) → None
    #         hatch.set_pattern_fill("ANSI31", 256, 0.0, 0.1, 0, 1, 2, definition=None)

    #     # ============== TEXT PANNEAUX =======================
    #     msp.add_text(pan['coupe'], dxfattribs={'layer': 'PANNEAU_COUPE', 'style': 'PANNEAU_COUPE_STYLE', 'height': 0.2}).set_pos((pan['x'], pan['y']), align='MIDDLE_CENTER')
    #     msp.add_text(pan['label'], dxfattribs={'layer': 'PANNEAU_LABEL', 'style': 'PANNEAU_LABEL_STYLE', 'height': 0.35}).set_pos((pan['x'], pan['y']), align='MIDDLE_CENTER')
    #     msp.add_text(pan['id'], dxfattribs={'layer': 'PANNEAU_ID', 'style': 'PANNEAU_ID_STYLE', 'height': 0.25}).set_pos((pan['x'], pan['y']), align='MIDDLE_CENTER')
        
    #     # ============== AXE TIRANT =======================
    #     if len(pan['tirants']) > 0:
    #         # print(len(pan['tirants']), int(len(pan['tirants'])/4))
    #         for i in range(int(len(pan['tirants'])/4)):
    #             # print(i, [(pan['tirants'][4*i], pan['tirants'][4*i+1]), (pan['tirants'][4*i+2], pan['tirants'][4*i+3])])
    #             msp.add_lwpolyline([(pan['tirants'][4*i], pan['tirants'][4*i+1]), (pan['tirants'][4*i+2], pan['tirants'][4*i+3])], dxfattribs={'layer': 'AXE_TIRANT'})

    # # ============== CAGES =======================
    # for pan in data['cages']:
    #     polyline = []
    #     for i in range(4):
    #         polyline.append((pan['poly'][2*i], pan['poly'][2*i+1]))
    #     polyline.append((pan['poly'][0], pan['poly'][1]))
    #     msp.add_lwpolyline(polyline, dxfattribs={'layer': 'CAGE'})
    
    #     # ============== TEXT CAGE =======================
    #     msp.add_text(pan['label'], dxfattribs={'layer': 'CAGE_LABEL', 'style': 'CAGE_LABEL_STYLE', 'height': 0.25}).set_pos((pan['x'], pan['y']), align='MIDDLE_CENTER')

    # # ============== BUTONS =======================
    # for key, butList in data['butons'].items():
    #     layer1 = 'BUTON_AXE_LIT_' + str(key)
    #     layer2 = 'BUTON_LABEL_LIT_' + str(key)
    #     dwg.layers.new(name=layer1, dxfattribs={'linetype': 'CENTER', 'color': 9})
    #     dwg.layers.new(name=layer2, dxfattribs={'color': 7})

    #     for but in butList:
    #         # ============== AXE =======================
    #         msp.add_lwpolyline([(but['start']['x'], but['start']['y']), (but['end']['x'], but['end']['y'])], dxfattribs={'layer': layer1})

    #         for i in range(int(len(but['platine'])/8)):
    #             msp.add_lwpolyline([(but['platine'][8*i], but['platine'][8*i+1]), (but['platine'][8*i+2], but['platine'][8*i+3]), (but['platine'][8*i+4], but['platine'][8*i+5]), (but['platine'][8*i+6], but['platine'][8*i+7])], dxfattribs={'layer': layer2})

    #         # ============== BUTON =======================
    #         for i in range(int(len(but['poly'])/4)):
    #             msp.add_lwpolyline([(but['poly'][4*i], but['poly'][4*i+1]), (but['poly'][4*i+2], but['poly'][4*i+3])], dxfattribs={'layer': layer2})

    #         # ============== TEXT BUTON =======================
    #         msp.add_text(but['label'] + '|' + but['section'] + '|' + str(round(but['length'],2)), dxfattribs={'layer': layer2, 'style': 'BUTON_LABEL_STYLE', 'height': 0.45}).set_pos((but['start']['x']/2.0 + but['end']['x']/2.0, but['start']['y']/2.0 + but['end']['y']/2.0), align='MIDDLE_CENTER')

    #         for bout in ['start', 'end']:
    #             # sign = '-' if but[bout]['niveau'] < 0.0 else '+'
    #             # msp.add_text(sign + str(but[bout]['niveau']) + '|' + str(but[bout]['pre']), dxfattribs={'layer': layer2, 'style': 'BUTON_LABEL_STYLE', 'height': 0.35}).set_pos((but[bout]['x'], but[bout]['y']), align='MIDDLE_CENTER')
    #             msp.add_text('{:+.2f}'.format(but[bout]['niveau']) + '|' + str(but[bout]['pre']), dxfattribs={'layer': layer2, 'style': 'BUTON_LABEL_STYLE', 'height': 0.35}).set_pos((but[bout]['x'], but[bout]['y']), align='MIDDLE_CENTER')

    dwg.saveas(filename)
    print("Le fichier dxf " + filename + " a été créé")