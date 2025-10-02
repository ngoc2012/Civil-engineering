# -*- coding: utf-8 -*-

def dxfLinetype(filename):
    
    """
    ;;  Note: in order to ease migration of this file when upgrading 
    ;;  to a future version of DWG TrueView, it is recommended that you add
    ;;  your customizations to the User Defined Linetypes section at the
    ;;  end of this file.
    ;;
    *BORDER,Border __ __ . __ __ . __ __ . __ __ . __ __ .
    A,.5,-.25,.5,-.25,0,-.25
    *BORDER2,Border (.5x) __.__.__.__.__.__.__.__.__.__.__.
    A,.25,-.125,.25,-.125,0,-.125
    *BORDERX2,Border (2x) ____  ____  .  ____  ____  .  ___
    A,1.0,-.5,1.0,-.5,0,-.5

    elements = [total_pattern_length, elem1, elem2, ...]
    total_pattern_length Sum of all linetype elements (absolute vaues)
    elem if elem > 0 it is a line, if elem < 0 it is gap, if elem == 0.0 it is a dot

    my_line_types = [
        ("DOTTED", "Dotted . . . . . . . . . . . . . . . .", [0.2, 0.0, -0.2]),
        ("DOTTEDX2", "Dotted (2x) . . . . . . . . ", [0.4, 0.0, -0.4]),
        ("DOTTED2", "Dotted (.5) . . . . . . . . . . . . . . . . . . . ", [0.1, 0.0, -0.1]),
        ]
    
    for name, desc, pattern in my_line_types:
        if name not in dwg.linetypes:
            dwg.linetypes.new(name=name, dxfattribs={'description': desc, 'pattern': pattern})
    """
    import re
    
    linetypes = dict()
    with open(filename) as f:
        for line in f:
            # print("====%s=====" % line)
            if line[0] == "*":
                linetype = []
                txt = line[1:].split(',')
                linetype.append(txt[0])
                linetype.append(txt[1][:(len(txt[1])-1)])
                # print(linetype)
            if line[0] == "A":
                if re.fullmatch(r"\s*A(,-?\d*(\.\d+)?)+\s*", line):
                    txt = line[1:(len(line)-1)]
                    liste = [float(i) for i in txt.split(',') if i != '']
                    liste = [sum([abs(i) for i in liste])] + liste
                    # print(liste)
                    linetype.append(liste)
                    # print(linetype)
                    linetypes[linetype[0]] = tuple(linetype)

    return linetypes
    



# dxfLinetype("C:/Users/mnnguyen/Documents/Luclak/Dxf/dwgviewr.lin")