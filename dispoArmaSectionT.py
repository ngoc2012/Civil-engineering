# -*- coding: utf-8 -*-

def dispoArmaSectionT(armaDispo, B, h, ep, enrobage, diaTrans):
    from BA.bar import encombrBar
    for a in armaDispo:
        a['encomb'] = encombrBar(a['HA'])
    import math
    barList = []
    for ii, a in enumerate([i for i in armaDispo if i['Cote'] == 'top']):
        n = math.ceil(B/(1.0/a['n']))
        x0 = enrobage + diaTrans/1000.0 + a['encomb']/2000.0
        y0 = x0
        x1 = B - x0
        xi = 0
        if n > 1:
            xi = (x1 - x0)/(n - 1)
        barList += [{
            **a,
            **{
            'x': x0 + j*xi + ii*a['encomb']/1000.0,
            'y': y0,
            'section': math.pi*a['HA']*a['HA']/4.0/1000000.0,
        }} for j in range(n)]
    
    for ii, a in enumerate([i for i in armaDispo if i['Cote'] == 'bottom']):
        n = math.ceil(B/(1.0/a['n']))
        x0 = enrobage + diaTrans/1000.0 + a['encomb']/2000.0
        y0 = ep - x0
        x1 = B - x0
        xi = 0
        if n > 1:
            xi = (x1 - x0)/(n - 1)
        barList += [{
            **a,
            **{
            'x': x0 + j*xi + ii*a['HA']/1000.0,
            'y': y0,
            'section': math.pi*a['HA']*a['HA']/4.0/1000000.0,
        }} for j in range(n)]
    
    for ii, a in enumerate([i for i in armaDispo if i['Cote'] == 'semelle']):
        n = math.ceil(B/(1.0/a['n']))
        enr = enrobage + diaTrans/1000.0 + a['encomb']/2000.0
        x0 = B/2 - ep/2 + enr
        x1 = B/2 + ep/2 - enr
        y0 = ep + enr
        y1 = ep + h - enr
        yi = 0
        if n > 1:
            yi = (y1 - y0)/(n - 1)

        barList += [{
            **a,
            **{
            'x': x0,
            'y': y0 + j*yi + ii*a['encomb']/1000.0,
            'section': math.pi*a['HA']*a['HA']/4.0/1000000.0,
        }} for j in range(n)]

        barList += [{
            **a,
            **{
            'x': x1,
            'y': y0 + j*yi + ii*a['HA']/1000.0,
            'section': math.pi*a['HA']*a['HA']/4.0/1000000.0,
        }} for j in range(n)]
    
    for i, b in enumerate(barList):
        b['id'] = i+1
        b['fa'] = {etat: 0.0 for etat in ['FOND', 'CARA', 'ACC', 'QP']}
        b['effectif'] = 1.0
    return barList