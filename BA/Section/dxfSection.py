# -*- coding: utf-8 -*-
def distanceDim(start, end, d):
    if abs(start['x'] - end['x']) > abs(start['y'] - end['y']):
        distance = -start['y']/2.0 - end['y']/2.0 + d
    else:
        distance = -start['x']/2.0 - end['x']/2.0 + d
    return distance

def dxfSection(data, filename, options):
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
    dwg.layers.new(name='BETON', dxfattribs={'color': 5})
    dwg.layers.new(name='BETON_MAILLE', dxfattribs={'color': 5})
    dwg.layers.new(name='ARMA', dxfattribs={'color': 1})
    dwg.layers.new(name='HA', dxfattribs={'color': 7})
    dwg.layers.new(name='ID', dxfattribs={'color': 1})
    for etat in data['arma'][0]['fa'].keys():
        dwg.layers.new(name='CONTRAINTE_' + etat.upper(), dxfattribs={'color': 7})
    
    # Turn off layers to set coupe
    if 'dxfLayOff' in options:
        # print(options['dxfLayOff'])
        if options['dxfLayOff'] != [""]:
            for lay in options['dxfLayOff']:
                lay_off = dwg.layers.get(lay)
                lay_off.off()

    # ============== TEXT STYLES =======================
    dwg.styles.new('CONTRAINTE', dxfattribs={'font': 'arial.ttf', 'width': 1.0}) # Arial, default width factor of 0.8

    # ============== PAROI =======================
    # msp.add_text(data['paroiName'], dxfattribs={'layer': 'TEXT', 'style': 'PANNEAU_LABEL_STYLE', 'height': 0.55}).set_pos((data['canvas']['x']['max']/2.0 + data['canvas']['x']['min']/2.0, data['canvas']['y']['max'] + 2.0), align='MIDDLE_CENTER')

    # ============== BETON =======================
    msp.add_lwpolyline(data['beton'], dxfattribs={'layer': 'BETON'})

    # ============== ARMA =======================
    for arma in data['arma']:
        
        msp.add_circle(center=(arma['x'], arma['y']), radius=arma['encomb']/2000.0, dxfattribs={'layer': 'ARMA'})

        # ============== TEXT PIEUX =======================
        msp.add_text(str(arma['id']), dxfattribs={'layer': 'ID', 'style': 'CONTRAINTE', 'height': 0.02}).set_pos((arma['x'], arma['y']), align='TOP_CENTER')
        msp.add_text(str(arma['HA']), dxfattribs={'layer': 'HA', 'style': 'CONTRAINTE', 'height': 0.02}).set_pos((arma['x'], arma['y']), align='BOTTOM_CENTER')
        for etat in arma['fa'].keys():
            msp.add_text(str(round(arma['fa'][etat]*10.0)/10.0), dxfattribs={'layer': 'CONTRAINTE_' + etat.upper(), 'style': 'CONTRAINTE', 'height': 0.04}).set_pos((arma['x'], arma['y']), align='MIDDLE_LEFT')

        # # msp.add_text(str(arma['Lf']), dxfattribs={'layer': 'PIEU_LF', 'style': 'PIEU_STYLE', 'height': 0.2}).set_pos((coor['x'], coor['y']), align='MIDDLE_LEFT')
        # drawHatch = True

        # if drawHatch:
        #     # ============== HATCH PIEUX =======================
        #     hatch = msp.add_hatch(dxfattribs={'layer': 'ARMA'}) # by default a solid fill hatch with fill color=7 (white/black)
        #     with hatch.edit_boundary() as boundary: # edit boundary path (context manager)
        #         # every boundary path is always a 2D element
        #         edge_path = boundary.add_edge_path()
        #         edge_path.add_arc(center=(arma['x'], arma['y']), radius=arma['HA']/2000.0, start_angle=0., end_angle=360., is_counter_clockwise=0)
        #     hatch.set_pattern_fill("ANSI31", 256, 0.0, 0.1, 0, 1, 2, definition=None)

    for arma in data['elements']:
        
        msp.add_circle(center=(arma['x'], arma['y']), radius=0.05, dxfattribs={'layer': 'BETON_MAILLE'})


    dwg.saveas(filename)
    print("Le fichier dxf " + filename + " a été créé")