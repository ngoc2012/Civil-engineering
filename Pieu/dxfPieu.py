# -*- coding: utf-8 -*-
def distanceDim(start, end, d):
    if abs(start['x'] - end['x']) > abs(start['y'] - end['y']):
        distance = -start['y']/2.0 - end['y']/2.0 + d
    else:
        distance = -start['x']/2.0 - end['x']/2.0 + d
    return distance

def dxfPieu(data, filename, options):
    import ezdxf
    dwg = ezdxf.new('AC1015')  # hatch requires the DXF R2000 (AC1015) format or later
    msp = dwg.modelspace()  # adding entities to the model space
    
    # ============== LINETYPE =======================
    from Dxf.dxfLinetype import dxfLinetype
    linetypes = dxfLinetype("C:/Users/mnnguyen/Documents/Luclak/Dxf/dwgviewr.lin")

    for typename in ['CENTER', 'DASHED']:
        dwg.linetypes.new(name=typename, dxfattribs={'description': linetypes[typename][1], 'pattern': linetypes[typename][2]})

    # Colors: 1: red | 2: yellow | 3: green | 4: Ocean | 5: Blue | 6: Purple | 7: white| 8: dark grey | 9: light grey
    # 32, 40, Buton: 30 Axe buton: 9

    # ============== LAYER =======================
    dwg.layers.new(name='AXES', dxfattribs={'linetype': 'CENTER', 'color': 1})
    dwg.layers.new(name='COFFRAGE', dxfattribs={'linetype': 'DASHED', 'color': 5})
    dwg.layers.new(name='APPUI_ID', dxfattribs={'color': 1})
    dwg.layers.new(name='SEMELLE', dxfattribs={'color': 7})
    dwg.layers.new(name='APPUI_COUPE', dxfattribs={'color': 2})
    dwg.layers.new(name='PIEU', dxfattribs={'color': 5})
    dwg.layers.new(name='PIEU_HATCH_CONSECUTIF', dxfattribs={'color': 111})
    dwg.layers.new(name='PIEU_HATCH_PRIMAIRE', dxfattribs={'color': 30})
    dwg.layers.new(name='PIEU_LF', dxfattribs={'color': 6})
    dwg.layers.new(name='PIEU_LABEL', dxfattribs={'color': 7})
    dwg.layers.new(name='PIEU_DIAMETRE', dxfattribs={'color': 4})
    dwg.layers.new(name='PIEU_NOM', dxfattribs={'color': 7})
    dwg.layers.new(name='PIEU_DtubeMax', dxfattribs={'color': 7})
    dwg.layers.new(name='PIEU_ID', dxfattribs={'color': 3})
    dwg.layers.new(name='APPUI_DIM', dxfattribs={'color': 7})
    dwg.layers.new(name='PIEU_DIM', dxfattribs={'color': 7})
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
    dwg.styles.new('APPUI_ID_STYLE', dxfattribs={'font': 'arial.ttf', 'width': 1.0}) # Arial, default width factor of 0.8
    dwg.styles.new('PIEU_LABEL_STYLE', dxfattribs={'font': 'arial.ttf', 'width': 0.8}) # Arial, default width factor of 0.8
    dwg.styles.new('PIEU_STYLE', dxfattribs={'font': 'arial.ttf', 'width': 0.8}) # Arial, default width factor of 0.8
    dwg.styles.new('PIEU_ID_STYLE', dxfattribs={'font': 'arial.ttf', 'width': 0.8}) # Arial, default width factor of 0.8
    dwg.styles.new('CAGE_LABEL_STYLE', dxfattribs={'font': 'arial.ttf', 'width': 0.8}) # Arial, default width factor of 0.8
    dwg.styles.new('BUTON_LABEL_STYLE', dxfattribs={'font': 'arial.ttf', 'width': 0.8}) # Arial, default width factor of 0.8

    hatchPan = {
        "cons": "PIEU_HATCH_CONSECUTIF",
        "prim": "PIEU_HATCH_PRIMAIRE",
        "ferm": "PIEU_HATCH_FERMETURE",
    }
    dwg.dimstyles.new(name='PIEU_DIMSTYLE', dxfattribs={
        'dimexe': 0.1,
        'dimasz': 0.2,  # Scale factor arrows
        'dimexo': 0.1, # Distance from origin points to extension lines. (default imperial=0.0625, default metric=0.625)
        'dimtxt': 0.2, # Size of dimension text. (default imperial=0.28, default metric=2.5)
        'dimdec': 3, # Decimal places for dimension values. (default imperial=4, default metric=2)
        # 'dimdsep': ??, # Specifies a single character to use as a decimal separator. (default imperial=”.”, default metric=”,”)
        'dimdli': 0.75, # Incremental spacing between baseline dimensions. (default imperial=0.38, default metric=3.75)
        # 'dimpost': "<> m", # Prefix/suffix for primary units dimension values.
        'dimtxsty': 'PIEU_LABEL_STYLE', # Text style used for dimension text by name
        'dimgap': 0.1, # Gap size between dimension line and dimension text. (default imperial=0.09, default metric=0.625)
    })

    # ============== APPUIS =======================
    Lcroix = 0.3
    for appui in data['appuis']:
        msp.add_lwpolyline([(appui['x']-Lcroix/2.0, appui['y']), (appui['x']+Lcroix/2.0, appui['y'])], dxfattribs={'layer': 'AXES'})
        msp.add_lwpolyline([(appui['x'], appui['y']-Lcroix/2.0), (appui['x'], appui['y']+Lcroix/2.0)], dxfattribs={'layer': 'AXES'})

        # print(appui)
        msp.add_text(str(appui['id']), dxfattribs={'layer': 'APPUI_ID', 'style': 'APPUI_ID_STYLE', 'height': 0.45}).set_pos((appui['x'], appui['y']), align='MIDDLE_CENTER')

    # ============== PIEUX =======================
    import math
    enrobage = 0.2
    from Pieu.pieuDispo import pieuDispo
    #print(data['pieux'])
    for pieu in data['pieux']:
        # Appuis
        msp.add_lwpolyline([(pieu['x']-Lcroix/2.0, pieu['y']), (pieu['x']+Lcroix/2.0, pieu['y'])], dxfattribs={'layer': 'PIEU'})
        msp.add_lwpolyline([(pieu['x'], pieu['y']-Lcroix/2.0), (pieu['x'], pieu['y']+Lcroix/2.0)], dxfattribs={'layer': 'PIEU'})
        if pieu['type'] == 'barrette':
            msp.add_circle(center=(pieu['x'], pieu['y']), radius=pieu['DtubeMax']/2.0, dxfattribs={'layer': 'PIEU_DtubeMax'})
            msp.add_lwpolyline([
                (pieu['x'] - pieu['largeur']/2.0, pieu['y'] - pieu['epaisseur']/2.0), 
                (pieu['x'] + pieu['largeur']/2.0, pieu['y'] - pieu['epaisseur']/2.0),
                (pieu['x'] + pieu['largeur']/2.0, pieu['y'] + pieu['epaisseur']/2.0),
                (pieu['x'] - pieu['largeur']/2.0, pieu['y'] + pieu['epaisseur']/2.0), 
                (pieu['x'] - pieu['largeur']/2.0, pieu['y'] - pieu['epaisseur']/2.0)
            ], dxfattribs={'layer': 'PIEU'})
            # ============== HATCH BARRETTE =======================
            hatch = msp.add_hatch(dxfattribs={'layer': hatchPan['cons']}) # by default a solid fill hatch with fill color=7 (white/black)
            with hatch.edit_boundary() as boundary: # edit boundary path (context manager)
                # every boundary path is always a 2D element
                edge_path = boundary.add_edge_path()
                edge_path.add_line((pieu['x'] - pieu['largeur']/2.0, pieu['y'] - pieu['epaisseur']/2.0),(pieu['x'] + pieu['largeur']/2.0, pieu['y'] - pieu['epaisseur']/2.0))
                edge_path.add_line((pieu['x'] + pieu['largeur']/2.0, pieu['y'] - pieu['epaisseur']/2.0),(pieu['x'] + pieu['largeur']/2.0, pieu['y'] + pieu['epaisseur']/2.0)) 
                edge_path.add_line((pieu['x'] + pieu['largeur']/2.0, pieu['y'] + pieu['epaisseur']/2.0),(pieu['x'] - pieu['largeur']/2.0, pieu['y'] + pieu['epaisseur']/2.0))
                edge_path.add_line((pieu['x'] - pieu['largeur']/2.0, pieu['y'] + pieu['epaisseur']/2.0),(pieu['x'] - pieu['largeur']/2.0, pieu['y'] - pieu['epaisseur']/2.0))
            hatch.set_pattern_fill("ANSI31", 256, 0.0, 0.1, 0, 1, 2, definition=None)

            # ============== TEXT PIEUX =======================
            msp.add_text(pieu['nom'], dxfattribs={'layer': 'PIEU_NOM', 'style': 'PIEU_STYLE', 'height': 0.2}).set_pos((pieu['x'], pieu['y']), align='TOP_CENTER')

            msp.add_text(str(pieu['diametre']), dxfattribs={'layer': 'PIEU_DIAMETRE', 'style': 'PIEU_STYLE', 'height': 0.2}).set_pos((pieu['x'], pieu['y']), align='BOTTOM_CENTER')
            msp.add_text(str(pieu['Lf']), dxfattribs={'layer': 'PIEU_LF', 'style': 'PIEU_STYLE', 'height': 0.2}).set_pos((pieu['x'], pieu['y']), align='MIDDLE_LEFT')

        else:
            coors, semelles = pieuDispo(pieu)
            msp.add_lwpolyline(semelles, dxfattribs={'layer': 'SEMELLE'})
            
            for coor in coors:
                msp.add_circle(center=(coor['x'], coor['y']), radius=pieu['diametre']/2.0, dxfattribs={'layer': 'PIEU'})
                msp.add_circle(center=(coor['x'], coor['y']), radius=pieu['DtubeMax']/2.0, dxfattribs={'layer': 'PIEU_DtubeMax'})
                
                # ============== HATCH PIEUX =======================
                hatch = msp.add_hatch(dxfattribs={'layer': hatchPan['cons']}) # by default a solid fill hatch with fill color=7 (white/black)
                with hatch.edit_boundary() as boundary: # edit boundary path (context manager)
                    # every boundary path is always a 2D element
                    edge_path = boundary.add_edge_path()
                    edge_path.add_arc(center=(coor['x'], coor['y']), radius=pieu['diametre']/2.0, start_angle=0., end_angle=360., is_counter_clockwise=0)
                hatch.set_pattern_fill("ANSI31", 256, 0.0, 0.1, 0, 1, 2, definition=None)

                # ============== TEXT PIEUX =======================
                msp.add_text(pieu['nom'], dxfattribs={'layer': 'PIEU_NOM', 'style': 'PIEU_STYLE', 'height': 0.2}).set_pos((coor['x'], coor['y']), align='TOP_CENTER')

                msp.add_text(str(pieu['diametre']), dxfattribs={'layer': 'PIEU_DIAMETRE', 'style': 'PIEU_STYLE', 'height': 0.2}).set_pos((coor['x'], coor['y']), align='BOTTOM_CENTER')
                msp.add_text(str(pieu['Lf']), dxfattribs={'layer': 'PIEU_LF', 'style': 'PIEU_STYLE', 'height': 0.2}).set_pos((coor['x'], coor['y']), align='MIDDLE_LEFT')

    dwg.saveas(filename)
    print("Le fichier dxf " + filename + " a été créé")
