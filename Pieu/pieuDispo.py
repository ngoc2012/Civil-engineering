# -*- coding: utf-8 -*-

def dispoNorme(pieu, enrobage):
    coors = []
    for iX in range(int(pieu['nPieuX'])):
        for iY in range(int(pieu['nPieuY'])):
            Lx = (pieu['nPieuX'] - 1.0)*pieu['distanceX']*pieu['diametre']
            Ly = (pieu['nPieuY'] - 1.0)*pieu['distanceY']*pieu['diametre']
            coors.append({
                'x': pieu['x']-Lx/2.0 + iX*pieu['distanceX']*pieu['diametre'],
                'y': pieu['y']-Ly/2.0 + iY*pieu['distanceY']*pieu['diametre']
                })
    
    polyline = [
        (pieu['x'] - Lx/2.0 - pieu['diametre']/2.0 - enrobage, pieu['y'] - Ly/2.0 - pieu['diametre']/2.0 - enrobage),
        (pieu['x'] + Lx/2.0 + pieu['diametre']/2.0 + enrobage, pieu['y'] - Ly/2.0 - pieu['diametre']/2.0 - enrobage),
        (pieu['x'] + Lx/2.0 + pieu['diametre']/2.0 + enrobage, pieu['y'] + Ly/2.0 + pieu['diametre']/2.0 + enrobage),
        (pieu['x'] - Lx/2.0 - pieu['diametre']/2.0 - enrobage, pieu['y'] + Ly/2.0 + pieu['diametre']/2.0 + enrobage),
        (pieu['x'] - Lx/2.0 - pieu['diametre']/2.0 - enrobage, pieu['y'] - Ly/2.0 - pieu['diametre']/2.0 - enrobage),
    ]
    return coors, polyline

def pieuDispo(pieu):
    enrobage = 0.2
    distanceX = pieu['distanceX']*pieu['diametre']
    distanceY = pieu['distanceY']*pieu['diametre']
    coors = []
    import math
    if (pieu['nPieuX'] == 1) & (pieu['nPieuY'] > 1):
        distance1Y = (pieu['nPieuY'] - 1.0)*distanceY/2.0
        for i in range(int(pieu['nPieuY'])):
            coors.append({'x': pieu['x'], 'y': pieu['y'] - distance1Y + i*distanceX})

        polyline = [
            (pieu['x'] - pieu['diametre']/2.0 - enrobage, pieu['y'] - distance1Y - pieu['diametre']/2.0 - enrobage),
            (pieu['x'] + pieu['diametre']/2.0 + enrobage, pieu['y'] - distance1Y - pieu['diametre']/2.0 - enrobage),
            (pieu['x'] + pieu['diametre']/2.0 + enrobage, pieu['y'] + distance1Y + pieu['diametre']/2.0 + enrobage),
            (pieu['x'] - pieu['diametre']/2.0 - enrobage, pieu['y'] + distance1Y + pieu['diametre']/2.0 + enrobage),
            (pieu['x'] - pieu['diametre']/2.0 - enrobage, pieu['y'] - distance1Y - pieu['diametre']/2.0 - enrobage)
        ]

    elif (pieu['nPieuX'] > 1) & (pieu['nPieuY'] == 1):
        distance1X = (pieu['nPieuX'] - 1.0)*distanceX/2.0
        for i in range(int(pieu['nPieuX'])):
            coors.append({'x': pieu['x'] - distance1X + i*distanceX, 'y': pieu['y']})
        polyline = [
            (pieu['x'] - distance1X - pieu['diametre']/2.0 - enrobage, pieu['y'] - pieu['diametre']/2.0 - enrobage),
            (pieu['x'] + distance1X + pieu['diametre']/2.0 + enrobage, pieu['y'] - pieu['diametre']/2.0 - enrobage),
            (pieu['x'] + distance1X + pieu['diametre']/2.0 + enrobage, pieu['y'] + pieu['diametre']/2.0 + enrobage),
            (pieu['x'] - distance1X - pieu['diametre']/2.0 - enrobage, pieu['y'] + pieu['diametre']/2.0 + enrobage),
            (pieu['x'] - distance1X - pieu['diametre']/2.0 - enrobage, pieu['y'] - pieu['diametre']/2.0 - enrobage)
        ]

    elif (pieu['nPieuX']*pieu['nPieuY'] == 3) & ((pieu['nPieuX'] == 1.5) | (pieu['nPieuY'] == 1.5)):
        if pieu['nPieuY'] == 1.5:
            coors += [
                {'x': pieu['x'] - distanceX/2.0, 'y': pieu['y'] - distanceY/(2.0*pow(3,0.5))},
                {'x': pieu['x'] + distanceX/2.0, 'y': pieu['y'] - distanceY/(2.0*pow(3,0.5))},
                {'x': pieu['x'], 'y': pieu['y'] + distanceY/pow(3,0.5)}
            ]
            
            distance1X = distanceX + 2*(pieu['diametre']/2.0 + enrobage)*pow(3.0,0.5)
            distance1Y = distanceY + 2*(pieu['diametre']/2.0 + enrobage)*pow(3.0,0.5)

            p1 = (pieu['x'] - distance1X/2.0, pieu['y'] - distance1Y/(2.0*pow(3,0.5)))
            p2 = (pieu['x'] + distance1X/2.0, pieu['y'] - distance1Y/(2.0*pow(3,0.5)))
            p3 = (pieu['x'], pieu['y'] + distance1Y/pow(3,0.5))

            polyline = [
                (pieu['x'] - distance1X/2.0, pieu['y'] - distance1Y/(2.0*pow(3,0.5))),
                (pieu['x'] + distance1X/2.0, pieu['y'] - distance1Y/(2.0*pow(3,0.5))),
                (pieu['x'], pieu['y'] + distance1Y/pow(3,0.5)),
                (pieu['x'] - distance1X/2.0, pieu['y'] - distance1Y/(2.0*pow(3,0.5)))
            ]
            
        else:
            coors += [
                {'x': pieu['x'] - distanceX/2.0, 'y': pieu['y'] + distanceY/(2.0*pow(3,0.5))},
                {'x': pieu['x'] + distanceX/2.0, 'y': pieu['y'] + distanceY/(2.0*pow(3,0.5))},
                {'x': pieu['x'], 'y': pieu['y'] - distanceY/pow(3,0.5)}
            ]
            
            distance1X = distanceX + 2*(pieu['diametre']/2.0 + enrobage)*pow(3.0,0.5)
            distance1Y = distanceY + 2*(pieu['diametre']/2.0 + enrobage)*pow(3.0,0.5)

            polyline = [
                (pieu['x'] - distance1X/2.0, pieu['y'] + distance1Y/(2.0*pow(3,0.5))),
                (pieu['x'] + distance1X/2.0, pieu['y'] + distance1Y/(2.0*pow(3,0.5))),
                (pieu['x'], pieu['y'] - distance1Y/pow(3,0.5)),
                (pieu['x'] - distance1X/2.0, pieu['y'] + distance1Y/(2.0*pow(3,0.5)))
            ]

    elif pieu['angleNpieux'] > 0:
        # 5 + 3j + i(3 + 2j) (i >= 0, j >= 0)
        # [5, 8, 11, 13, 14, 17, 18, 20, 23, 25, 26, 28, 29, 32, 33, 38, 39, 41, 43, 46, 48, 50, 53, 59, 60, 61, 67, 68, 72, 74, 77, 83, 85, 86, 
        # 94, 95, 98, 105, 111, 113, 116, 124, 128, 137, 143, 145, 158, 162, 179, 181, 200, 221]
        if (pieu['angleNpieux'] < 30) | (pieu['angleNpieux'] > 60):
            print("Error!!!! angleNpieux ", pieu['angleNpieux'] ," must be between 30 and 60")

        
        n = pieu['nPieuX']*pieu['nPieuY']
        ny = pieu['nPieuY']
        print("n pieux total", n)
        nx = 0
        n0 = 0
        while (n0 < n):
            if (nx % 2 == 0):
                n0 += ny
            else:
                n0 += ny-1
            nx += 1
        print("nx = ", nx, "ny = ", ny, "n0 = ", n0)
        if abs(n0 - n) > 0.01:
            print("Error!!!! pieux dessinés ", n0 ," ne correspondent pas aux pieux disposés", n)
        b = distanceX*math.sin(math.radians(pieu['angleNpieux']))
        h = 2.0*distanceY*math.cos(math.radians(pieu['angleNpieux']))
        polyline = [
            (pieu['x'] - (nx - 1)*b*0.5 - pieu['diametre']/2.0 - enrobage, pieu['y'] - (ny - 1)*h*0.5 - pieu['diametre']/2.0 - enrobage),
            (pieu['x'] + (nx - 1)*b*0.5 + pieu['diametre']/2.0 + enrobage, pieu['y'] - (ny - 1)*h*0.5 - pieu['diametre']/2.0 - enrobage),
            (pieu['x'] + (nx - 1)*b*0.5 + pieu['diametre']/2.0 + enrobage, pieu['y'] + (ny - 1)*h*0.5 + pieu['diametre']/2.0 + enrobage),
            (pieu['x'] - (nx - 1)*b*0.5 - pieu['diametre']/2.0 - enrobage, pieu['y'] + (ny - 1)*h*0.5 + pieu['diametre']/2.0 + enrobage),
            (pieu['x'] - (nx - 1)*b*0.5 - pieu['diametre']/2.0 - enrobage, pieu['y'] - (ny - 1)*h*0.5 - pieu['diametre']/2.0 - enrobage),
        ]

        coors = []
        for i in range(nx):
            if (i % 2 == 0):
                for j in range(ny):
                    coors.append({'x': pieu['x'] - (nx - 1)*b*0.5 + i*b, 'y': pieu['y'] - (ny - 1)*h*0.5 + j*h})
            else:
                for j in range(ny-1):
                    coors.append({'x': pieu['x'] - (nx - 1)*b*0.5 + i*b, 'y': pieu['y'] - (ny - 1)*h*0.5 + j*h + 0.5*h})

    else:
        coors, polyline = dispoNorme(pieu, enrobage)
        
    # ========================== ROTATE + TRANSLATION ==========================
    for c in coors:
        c0 = {}
        angle = math.radians(pieu['rotation'])
        c0['x'] = (c['x'] - pieu['x'])*math.cos(angle) - (c['y'] - pieu['y'])*math.sin(angle)
        c0['y'] = (c['x'] - pieu['x'])*math.sin(angle) + (c['y'] - pieu['y'])*math.cos(angle)
        c0['x'] += pieu['x'] + pieu['translateX']
        c0['y'] += pieu['y'] + pieu['translateY']
        c['x'] = c0['x']
        c['y'] = c0['y']
    
    polyline0 = []
    for c in polyline:
        c0 = {}
        angle = math.radians(pieu['rotation'])
        c0['x'] = (c[0] - pieu['x'])*math.cos(angle) - (c[1] - pieu['y'])*math.sin(angle)
        c0['y'] = (c[0] - pieu['x'])*math.sin(angle) + (c[1] - pieu['y'])*math.cos(angle)
        c0['x'] += pieu['x'] + pieu['translateX']
        c0['y'] += pieu['y'] + pieu['translateY']
        polyline0.append((c0['x'], c0['y']))

    return coors, polyline0

def test():
    # numbers = []
    # for i in range(10):
    #     for j in range(10):
    #         numbers.append(5 + 3*j + i*(3+2*j))
    # # print(list(set(numbers)))
    # print(sorted(list(set(numbers))))

    def getXY(number):
        groupes = []
        for nx in range(int(number/2))[1:]:
            for ny in range(int(number/nx))[1:]:
                if (nx*ny + (nx-1)*(ny-1)) == number:
                    groupes.append([nx, ny])
                    
        print(groupes)

    getXY(17)
