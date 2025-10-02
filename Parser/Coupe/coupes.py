# -*- coding: utf-8 -*-

def coupes(projetParam, coupeName):
    data = dict()
    coupeParam = projetParam['coupes'][coupeName]
    coupeParam['nom'] = coupeName

    from Parser.Coupe.Krea.coupeKREAdict import coupeKREAdict
    data = coupeKREAdict(coupeParam)
    # print(coupeParam)
    # print(data['CARA'])
    # next
