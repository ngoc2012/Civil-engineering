# -*- coding: utf-8 -*-

def dxfSection(section, filename, textOn = False, displayOn = False):
    # print("Créer le fichier dxf " + filename + " : ").decode('utf-8')
    from Core.Display.displayCLI import displayCLI
    if displayOn:
        displayCLI(section.dispo, [{
            'intro':    'Disposition des armatures :',
            'type':     'table',
            # 1: parentAttr.attr[i], 2: parentAttr[i].attr
            'list': [
                {'attr': 'barList.start.x', 'level': 3, 'round': 2, 'width': 10, 'scale': 100, 'unite': True, 'legend': True},
                {'attr': 'barList.start.y', 'level': 3, 'round': 2, 'width': 10, 'scale': 100, 'unite': True, 'legend': True},
                {'attr': 'barList.start.z', 'level': 3, 'round': 2, 'width': 10, 'scale': 1, 'unite': True, 'legend': True},
                {'attr': 'barList.end.z', 'level': 3, 'round': 2, 'width': 10, 'scale': 1, 'unite': True, 'legend': True},
                # {'attr': 'barList.section', 'level': 2, 'round': 2, 'width': 10, 'scale': 1.0, 'unite': True, 'legend': True},
                {'attr': 'barList.diametre', 'level': 2, 'round': 2, 'width': 10, 'scale': 1, 'unite': True, 'legend': True},
                {'attr': 'barList.encombrant', 'level': 2, 'round': 2, 'width': 10, 'scale': 1, 'unite': True, 'legend': True},
                ],
        },])
    import ezdxf
    dwg = ezdxf.new('AC1015')  # hatch requires the DXF R2000 (AC1015) format or later
    msp = dwg.modelspace()  # adding entities to the model space
    dwg = ezdxf.new('AC1015')  # hatch requires the DXF R2000 (AC1015) format or later
    msp = dwg.modelspace()  # adding entities to the model space
    # Dessiner les armatures
    for i in range(0, len(section.dispo.barList)):
        # print(section.dispo.barList[i])
        # use set_pos() for proper TEXT alignment - the relations between halign, valign, insert and align_point are tricky.
        # msp.add_text(str(i+1), dxfattribs={'style': 'custom', 'height': 0.35}).set_pos((section.dispo.barList[i].start.x, section.dispo.barList[i].start.y), align='MIDDLE_RIGHT')
        
        if textOn:
            msp.add_text(str(i+1), dxfattribs={'height': 0.01}).set_pos((section.dispo.barList[i].start.x, section.dispo.barList[i].start.y), align='MIDDLE_CENTER')
        # using text styles
        # dwg.styles.new('custom', dxfattribs={'width': 0.8})  # Arial, default width factor of 0.8
        # msp.add_text("Text Style Example: Times New Roman", dxfattribs={'style': 'custom', 'height': 0.35}).set_pos((2, 6), align='LEFT')
        # print(section.dispo.barList[i].start.x, section.dispo.barList[i].start.y, section.dispo.barList[i].encombrant)
        msp.add_circle((section.dispo.barList[i].start.x, section.dispo.barList[i].start.y), section.dispo.barList[i].encombrant/2000.0)
        # msp.add_circle((section.dispo.barList[i].start.x, section.dispo.barList[i].start.y), 0.01)
        """
        hatch = msp.add_hatch(color=7)  # by default a solid fill hatch with fill color=7 (white/black)
        with hatch.edit_boundary() as boundary:  # edit boundary path (context manager)
            # every boundary path is always a 2D element
            edge_path = boundary.add_edge_path()
            # each edge path can contain line arc, ellipse and spline elements
            # important: major axis >= minor axis (ratio <= 1.)
            # minor axis length = major axis length * ratio
            edge_path.add_ellipse((section.dispo.barList[i].start.x, section.dispo.barList[i].start.y), major_axis=(0, section.dispo.barList[i].encombrant/2000), ratio=1.0)
            # edge_path.add_ellipse((section.dispo.barList[i].start.x, section.dispo.barList[i].start.y), major_axis=(0, 0.01), ratio=1.0)
        """
        
    # Dessiner les mailles béton
    # for i in range(0,len(section.dispo.sbi)):
    #     msp.add_circle((section.dispo.Xb[i], section.dispo.Yb[i]), diametre(section.dispo.sbi[i])/2)
    # Dessiner les edges
    points = []
    for i in range(0,len(section.edges[0])):
        points.append((section.edges[0][i], section.edges[1][i]))
    # print(points)
    msp.add_lwpolyline(points)
    dwg.saveas(filename)
    print("Le fichier dxf " + filename + " a été créé")