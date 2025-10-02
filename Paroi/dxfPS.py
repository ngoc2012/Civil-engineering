# -*- coding: utf-8 -*-

def dxfPS(data, filename):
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

    # ============== LAYER =======================
    dwg.layers.new(name='AXES', dxfattribs={'linetype': 'CENTER', 'color': 1})
    dwg.layers.new(name='PIEU', dxfattribs={'color': 5})
    dwg.layers.new(name='PIEU_HATCH_PRIMAIRE', dxfattribs={'color': 111})
    dwg.layers.new(name='PIEU_HATCH_DISPOSITIF', dxfattribs={'color': 30})
    dwg.layers.new(name='PIEU_TEXT', dxfattribs={'color': 7})
    dwg.layers.new(name='PIEU_DIM', dxfattribs={'color': 7})

    # ============== TEXT STYLES =======================
    dwg.styles.new('PIEU_TEXT_STYLE', dxfattribs={'font': 'arial.ttf', 'width': 0.8}) # Arial, default width factor of 0.8

   
    # ============== PANNEAUX =======================
    for pan in data['panneaux']:
        polyline = []
        for i in range(4):
            polyline.append((pan['poly'][2*i], pan['poly'][2*i+1]))
        polyline.append((pan['poly'][0], pan['poly'][1]))
        msp.add_lwpolyline(polyline, dxfattribs={'layer': 'PANNEAU'})
    
        # ============== HATCH PANNEAUX =======================
        hatch = msp.add_hatch(dxfattribs={'layer': 'PANNEAU_HATCH_CONSECUTIF'}) # by default a solid fill hatch with fill color=7 (white/black)
        with hatch.edit_boundary() as boundary: # edit boundary path (context manager)
            # every boundary path is always a 2D element
            # vertex format for the polyline path is: (x, y[, bulge])
            # there are no bulge values in this example
            boundary.add_polyline_path(polyline, is_closed=1)
        # color – AutoCAD Color Index (ACI), ( 0 = BYBLOCK; 256 =BYLAYER)
        # set_pattern_fill(name: str, color: int = 7, angle: float = 0.0, scale: float = 1.0, double: int = 0, style: int = 1, pattern_type: int = 1, definition=None) → None
        hatch.set_pattern_fill("ANSI31", 256, 0.0, 0.1, 0, 1, 2, definition=None)

        # ============== TEXT PANNEAUX =======================
        msp.add_text(pan['label'], dxfattribs={'style': 'PANNEAU_TEXT_STYLE', 'height': 0.35}).set_pos((pan['x'], pan['y']), align='MIDDLE_CENTER')


    dwg.saveas(filename)
    print("Le fichier dxf " + filename + " a été créé")